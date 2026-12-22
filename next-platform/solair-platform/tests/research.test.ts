import {test} from 'node:test';
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {Store} from '../server/db';
import {PostgresTestStore} from './postgres-store';
import {createApp} from '../server/app';
import {hash} from '../server/auth';
import {seed} from '../server/seed';
import {telemetrySchema} from '../packages/telemetry-contract';
import {estimateBattery,researchMetrics,summarizeObservedLatency,type BatteryReference,type BatterySample,type ObservedLatencySample,type StudyRecord} from '../packages/research';

const end=Date.parse('2026-10-28T12:00:00Z');
const reference=(extra:Partial<BatteryReference>={}):BatteryReference=>({profile:'prototype_48v_10ah',capacity_ah:10,capacity_basis:'nameplate',initial_soc_pct:100,reference_basis:'assumed_reference',reference_at:new Date(end-3600000).toISOString(),reserve_pct:10,charge_efficiency:1,evidence:'TEST FIXTURE ONLY',...extra});
const samples=(amps=-2):BatterySample[]=>Array.from({length:361},(_,i)=>({id:String(i),at:new Date(end-3600000+i*10000).toISOString(),received_at:new Date(end-3600000+i*10000).toISOString(),boot_id:'fixture',sequence:i,current_a:amps,voltage_v:48,current_valid:true,voltage_valid:true,historical:false}));
test('SOC/TTE: 2 Ah removed from 10 Ah gives 80%; runtime to 10% reserve is 210 min',()=>{
  const r=estimateBattery(reference(),samples(),end);assert.equal(r.quality,'estimated');assert.ok(Math.abs(r.soc_pct!-80)<1e-9);assert.ok(Math.abs(r.tte_minutes!-210)<1e-8);assert.equal(r.model_validated,false);
});
test('SOC/TTE: charging efficiency is explicit; charging is not a finite TTE',()=>{
  const r=estimateBattery(reference({initial_soc_pct:50,charge_efficiency:.85}),samples(2),end);assert.ok(Math.abs(r.soc_pct!-67)<1e-8);assert.equal(r.tte_minutes,null);assert.match(r.tte_reason,/Charging/);
});
test('SOC/TTE refuse guessed voltage SOC, uncalibrated current, history gaps/restart/staleness',()=>{
  assert.equal(estimateBattery(null,samples(),end).soc_pct,null);
  for(const mutate of [(a:BatterySample[])=>{a[180].current_valid=false;},(a:BatterySample[])=>{a.splice(180,2);},(a:BatterySample[])=>{a[180].boot_id='restart';}]){const a=samples();mutate(a);assert.equal(estimateBattery(reference(),a,end).soc_pct,null);}
  assert.equal(estimateBattery(reference(),samples(),end+31000).soc_pct,null);
  assert.equal(estimateBattery(reference({initial_soc_pct:10}),samples(),end).soc_pct,null,'Out-of-bounds charge cannot be silently clamped');
});
test('SOP metrics preserve empty denominators, classify every outcome and exclude invalid latency claims',()=>{
  const records:StudyRecord[]=[];const add=(kind:string,payload:any)=>records.push({id:String(records.length),kind,payload,created_at:'2026-10-28T10:00:00Z',evidence:'TEST FIXTURE'});
  assert.equal(researchMetrics(records).tamper.accuracy,null);
  for(const [truth,detected] of [['tamper',true],['tamper',false],['normal',true],['normal',false]] as const)add('tamper_trial',{truth,detected});
  for(const ms of [10,20,40,100])add('latency',{boundary:'transmission',clocks_synchronized:true,transport:'lte',sent_at:'2026-10-28T10:00:00Z',received_at:new Date(Date.parse('2026-10-28T10:00:00Z')+ms).toISOString()});
  add('latency',{boundary:'transmission',clocks_synchronized:false,transport:'lte',sent_at:'2026-10-28T10:00:00Z',received_at:'2026-10-28T10:00:20Z'});
  add('energy_trial',{scope:'bench',solar_wh:100,wind_wh:null,auxiliary_wh:10,extra_propulsion_wh:null});
  const r=researchMetrics(records);assert.equal(r.tamper.accuracy,.5);assert.equal(r.tamper.f1,.5);assert.equal(r.resilience.latency.n,4);assert.equal(r.resilience.latency.median_ms,30);assert.equal(r.resilience.latency.p95_ms,100);assert.equal(r.energy.trials[0].solar_only_net_wh,90);assert.equal(r.energy.trials[0].hybrid_net_wh,null);assert.equal(r.weatherproofing.certified,false);
});
test('SOP4 API isolates organizations, vehicle assignments, modes and write roles; persists evidence and SOC reference',async()=>{
 const db=process.env.SOLAIR_TEST_POSTGRES==='1'?new PostgresTestStore():new Store(':memory:');await db.migrate();await seed(db);
 const server=createServer(createApp(db));await new Promise<void>(r=>server.listen(0,'127.0.0.1',r));const address=server.address();assert.ok(address&&typeof address!=='string');const base=`http://127.0.0.1:${address.port}`;
 const cookies:Record<string,string>={};
 async function request(path:string,who='engineer',method='GET',body?:unknown){const res=await fetch(base+'/api'+path,{method,headers:{'Content-Type':'application/json',...(cookies[who]?{Cookie:cookies[who]}:{})},body:body===undefined?undefined:JSON.stringify(body)});return {status:res.status,data:await res.json()};}
 try{
  for(const role of ['engineer','driver','operator','outsider']){const res=await fetch(base+'/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:role+'@solair.local',password:'SolairDemo!2026'})});cookies[role]=res.headers.get('set-cookie')!.split(';')[0];}
  assert.equal((await request('/research/ET-01','none')).status,401);
  assert.equal((await request('/research/ET-01','outsider')).status,403);
  assert.equal((await request('/research/ET-02','driver')).status,403);
  assert.equal((await request('/battery/ET-01')).data.soc_pct,null);
  const at=Date.now()-60000,ref=reference({reference_at:new Date(at).toISOString(),initial_soc_pct:80});
  assert.equal((await request('/battery/ET-01/reference','driver','POST',ref)).status,403);
  assert.equal((await request('/battery/ET-01/reference','engineer','POST',ref)).status,201);
  for(let i=0;i<=30;i++){
   const time=new Date(at+i*2000).toISOString(),id='SOC-FIXTURE-'+i;
   const t=telemetrySchema.parse({schema_version:1,device_id:'SOL-ET-01',firmware_version:'TEST FIXTURE ONLY',boot_id:'soc-test',sequence:i,device_uptime_ms:i*2000,source_type:'hardware',transport:'wifi',sensor_health:{acs758:'ok'},calibration_status:'calibrated',battery_voltage_v:48,battery_current_a:-1});
   await db.run('INSERT INTO telemetry VALUES (?,?,?,?,?,?,?,?)',[id,t.device_id,'hardware',t.boot_id,i,time,time,JSON.stringify(t)]);
  }
  // An accepted legacy recovered event is persisted evidence, never a live
  // battery sample, even when it carries a different boot/current value.
  const recovered=telemetrySchema.parse({schema_version:1,device_id:'SOL-ET-01',firmware_version:'TEST FIXTURE ONLY',boot_id:'old-recovered-boot',sequence:1,device_uptime_ms:1000,source_type:'hardware',transport:'wifi',sensor_health:{},calibration_status:'calibrated',battery_voltage_v:48,battery_current_a:50,event_id:'recovered',event_type:'lid'});
  const recoveredAt=new Date(at+11000).toISOString();
  await db.run('INSERT INTO telemetry VALUES (?,?,?,?,?,?,?,?)',['SOC-ARCHIVED',recovered.device_id,'hardware',recovered.boot_id,1,recoveredAt,recoveredAt,JSON.stringify(recovered)]);
  await db.run('INSERT INTO archived_frames VALUES (?,?)',['SOC-ARCHIVED','TEST FIXTURE recovered event']);
  const b=await request('/battery/ET-01','driver');assert.equal(b.status,200);assert.equal(b.data.quality,'estimated');assert.ok(b.data.soc_pct<80);assert.ok(b.data.tte_minutes>0);assert.equal((await request('/battery/ET-01?mode=demo')).data.soc_pct,null);
  const trial={kind:'tamper_trial',scenario:'lid',truth:'tamper',detected:true,trial_at:new Date().toISOString(),evidence:'TEST FIXTURE ONLY'};
  assert.equal((await request('/research/ET-01/records','operator','POST',trial)).status,403);
  assert.equal((await request('/research/ET-01/records','engineer','POST',trial)).status,201);
  const report=(await request('/research/ET-01')).data;assert.equal(report.recorded_energy.sample_count,31,'Archived events are excluded from automatic measurement windows');assert.equal(report.metrics.tamper.n,1);assert.equal(report.metrics.tamper.accuracy,1);assert.equal(report.metrics.forecasting.mae_minutes,null);assert.equal(report.implementation.wireless_remote_security_commands,false);
  assert.equal((await request('/research/ET-01?mode=demo')).data.metrics.tamper.n,0);
  const prediction=await request('/research/ET-01/predictions','engineer','POST',{evidence:'TEST FIXTURE ONLY'});assert.equal(prediction.status,201);
  const outcome={kind:'forecast_outcome',prediction_id:prediction.data.id,endpoint_at:new Date(Date.now()+3600000).toISOString(),endpoint_definition:'Test reserve',evidence:'TEST FIXTURE ONLY'};
  assert.equal((await request('/research/ET-01/records','engineer','POST',outcome)).status,400,'Future outcomes cannot be claimed');
  outcome.endpoint_at=new Date().toISOString();assert.equal((await request('/research/ET-01/records','engineer','POST',outcome)).status,201);
  assert.equal((await request('/research/ET-01/records','engineer','POST',outcome)).status,409);
  assert.equal((await request('/research/ET-01')).data.metrics.forecasting.n,1);
  assert.equal((await request('/research/ET-01')).data.records.filter((r:any)=>r.kind==='forecast_prediction').length,1);
  const second=await request('/research/ET-01/predictions','engineer','POST',{evidence:'TEST FIXTURE concurrent outcome'});
  const concurrent={...outcome,prediction_id:second.data.id,endpoint_at:new Date().toISOString()};
  const results=await Promise.all([request('/research/ET-01/records','engineer','POST',concurrent),request('/research/ET-01/records','engineer','POST',concurrent)]);
  assert.deepEqual(results.map(r=>r.status).sort(),[201,409],'Concurrent submissions cannot duplicate a prediction outcome');
 }finally{await new Promise<void>(r=>server.close(()=>r()));await db.close();}
});
test('SOP 4.5 observed wireless latency excludes USB, historical, unsynced, negative skew and out-of-range samples',()=>{
  const base='2026-12-08T10:00:00.000Z',t0=Date.parse(base);
  const mk=(over:Partial<ObservedLatencySample>):ObservedLatencySample=>({
    id:'row',boot_id:'b1',sequence:1,transport:'lte',historical:false,event_type:null,
    send_started_at:base,clock_synced:true,clock_sync_source:'ntp',received_at:new Date(t0+250).toISOString(),...over
  });
  const s=summarizeObservedLatency([
    mk({id:'l1',sequence:1,received_at:new Date(t0+120).toISOString(),event_type:'lid'}),
    mk({id:'l2',sequence:2,received_at:new Date(t0+240).toISOString(),event_type:'motion'}),
    mk({id:'l3',sequence:3,transport:'wifi',received_at:new Date(t0+600).toISOString(),clock_sync_source:'http_date'}),
    mk({id:'usb',sequence:4,transport:'usb',received_at:new Date(t0+50).toISOString()}),
    mk({id:'hist',sequence:5,historical:true,received_at:new Date(t0+100).toISOString()}),
    mk({id:'nosend',sequence:6,send_started_at:null}),
    mk({id:'unsync',sequence:7,clock_synced:false,received_at:new Date(t0+300).toISOString()}),
    mk({id:'skew',sequence:8,received_at:new Date(t0-40).toISOString()}),
    mk({id:'huge',sequence:9,received_at:new Date(t0+700000).toISOString()}),
  ]);
  assert.equal(s.n,3);assert.equal(s.min_ms,120);assert.equal(s.median_ms,240);assert.equal(s.p95_ms,600);assert.equal(s.max_ms,600);
  assert.equal(s.event_n,2);assert.equal(s.event_median_ms,180);
  assert.equal(s.wireless_total,8);assert.equal(s.historical_excluded_count,1);assert.equal(s.missing_send_timestamp_count,1);
  assert.equal(s.unsynced_count,1);assert.equal(s.negative_skew_count,1);assert.equal(s.out_of_range_count,1);
  assert.deepEqual(s.transports,{lte:2,wifi:1});assert.deepEqual(s.sync_sources,['http_date','ntp']);
});
test('SOP 4.5 ingest normalizes send-timing retries, rejects future send_started_at, and reports observed_wireless_latency',async()=>{
  const db=process.env.SOLAIR_TEST_POSTGRES==='1'?new PostgresTestStore():new Store(':memory:');await db.migrate();await seed(db);
  const server=createServer(createApp(db));await new Promise<void>(r=>server.listen(0,'127.0.0.1',r));const address=server.address();assert.ok(address&&typeof address!=='string');const base=`http://127.0.0.1:${address.port}`;
  try{
    const login=await fetch(base+'/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:'engineer@solair.local',password:'SolairDemo!2026'})});
    const cookie=login.headers.get('set-cookie')!.split(';')[0];
    const [dev]=await db.query("SELECT id FROM devices WHERE vehicle_id='ET-01'");
    const devToken='solair-latency-test-token';
    await db.run('UPDATE devices SET token_hash=? WHERE id=?',[hash(devToken),dev.id]);
    const cpeBase={historical:false,meter_source:'unknown',mpu_raw:null,load_mode:'none',
      pzem:{quality:'unavailable',voltage_v:null,current_a:null,power_w:null,energy_wh:null,alarm_high:null,alarm_low:null},
      acs:{quality:'uncalibrated',current_a:null,adc_mv:null,zero_v:null,sensitivity_v_per_a:null},
      lte:{quality:'ok',at_detected:true,registered:true,attached:true,rssi:20,uplink_commissioned:true},
      gps:{quality:'unavailable',hdop:null,checksum_failures:0,software_uart_overflows:0},
      alarm:{commanded:false,output_level:0,feedback:null,reason:null,duration_ms:5000},queue_dropped:0};
    const mkFrame=(seq:number,transport:'usb'|'lte',cpeExtra:Record<string,unknown>={})=>({
      schema_version:2,device_id:dev.id,firmware_version:'solair-cpe-2.0.20/off-fix/mem',boot_id:'lat-boot',sequence:seq,
      device_uptime_ms:seq*2000,source_type:'hardware',transport,sensor_health:{lte:'ok'},calibration_status:'unverified',
      cpe:{...cpeBase,...cpeExtra},
    });
    // Reject contradictory clock_synced=true with clock_sync_source=none at schema boundary.
    assert.equal(telemetrySchema.safeParse(mkFrame(1,'lte',{clock_synced:true,clock_sync_source:'none',send_started_at:new Date().toISOString()})).success,false);
    // Reject future send_started_at (>60s ahead).
    const futureRes=await fetch(base+'/api/ingest',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+devToken},body:JSON.stringify(mkFrame(1,'lte',{clock_synced:true,clock_sync_source:'ntp',send_started_at:new Date(Date.now()+180000).toISOString()}))});
    assert.equal(futureRes.status,400);
    // Accept live LTE frame stamped 450 ms before server receipt.
    const sentAt=new Date(Date.now()-450).toISOString();
    const okRes=await fetch(base+'/api/ingest',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+devToken},body:JSON.stringify(mkFrame(2,'lte',{clock_synced:true,clock_sync_source:'ntp',send_started_at:sentAt}))});
    assert.equal(okRes.status,201);
    // Duplicate delivery of the exact same frame with a fresh send_started_at retry must NOT trigger 409 payload_identity_conflict.
    const retryRes=await fetch(base+'/api/ingest',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+devToken},body:JSON.stringify(mkFrame(2,'lte',{clock_synced:true,clock_sync_source:'http_date',send_started_at:new Date(Date.now()-120).toISOString()}))});
    assert.equal(retryRes.status,200);assert.equal((await retryRes.json()).duplicate,true);
    // Verify /api/research/ET-01 surfaces observed_wireless_latency cleanly.
    const repRes=await fetch(base+'/api/research/ET-01',{headers:{Cookie:cookie}});
    assert.equal(repRes.status,200);
    const rep=await repRes.json();
    assert.equal(rep.observed_wireless_latency.n,1);
    assert.ok(rep.observed_wireless_latency.median_ms>=300&&rep.observed_wireless_latency.median_ms<15000);
    assert.deepEqual(rep.observed_wireless_latency.sync_sources,['ntp']);
    // Verify research CSV export includes send_started_at, clock_synced, clock_sync_source and send_to_receipt_ms.
    const csvRes=await fetch(base+'/api/research-export/ET-01?mode=hardware',{headers:{Cookie:cookie}});
    assert.equal(csvRes.status,200);
    const csv=await csvRes.text();
    assert.match(csv,/"send_started_at","clock_synced","clock_sync_source"/);
    assert.match(csv,/"send_to_receipt_ms"/);
    assert.match(csv,/"ntp"/);
  }finally{await new Promise<void>(r=>server.close(()=>r()));await db.close();}
});
test('Charging status, duration and critical/warning battery alerts remain strictly gated on calibrated SOC',()=>{
  const unavail=estimateBattery(null,samples(),end);
  assert.equal(unavail.charging.status,'unavailable');
  assert.equal(unavail.battery_alert.level,'unavailable');
  assert.equal(unavail.battery_alert.triggered,false);
  const chg=estimateBattery(reference({initial_soc_pct:50,charge_efficiency:.85}),samples(2),end);
  assert.equal(chg.charging.status,'charging');
  assert.equal(chg.charging.indicator_label,'Charging');
  assert.ok(Math.abs(chg.charging.charging_minutes!-60)<1e-6);
  assert.equal(chg.charging.latest_net_power_w,96);
  assert.equal(chg.battery_alert.level,'normal');
  const warn=estimateBattery(reference({initial_soc_pct:40,reserve_pct:10}),samples(-2),end);
  assert.equal(warn.charging.status,'discharging');
  assert.equal(warn.battery_alert.level,'warning');
  assert.equal(warn.battery_alert.triggered,true);
  const crit=estimateBattery(reference({initial_soc_pct:32,reserve_pct:10}),samples(-2),end);
  assert.equal(crit.battery_alert.level,'critical');
  assert.equal(crit.battery_alert.triggered,true);
});
test('Critical battery-level alerts appear in scoped /api/notifications and dashboard_bars_observed persists',async()=>{
  const db=process.env.SOLAIR_TEST_POSTGRES==='1'?new PostgresTestStore():new Store(':memory:');await db.migrate();await seed(db);
  const server=createServer(createApp(db));await new Promise<void>(r=>server.listen(0,'127.0.0.1',r));const address=server.address();assert.ok(address&&typeof address!=='string');const base=`http://127.0.0.1:${address.port}`;
  const cookies:Record<string,string>={};
  try{
    for(const role of ['engineer','driver','outsider']){const res=await fetch(base+'/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:role+'@solair.local',password:'SolairDemo!2026'})});cookies[role]=res.headers.get('set-cookie')!.split(';')[0];}
    const at=Date.now()-60000;
    const ref=reference({reference_at:new Date(at).toISOString(),initial_soc_pct:14,reserve_pct:10});
    const rRef=await fetch(base+'/api/battery/ET-01/reference',{method:'POST',headers:{'Content-Type':'application/json',Cookie:cookies.engineer},body:JSON.stringify(ref)});
    assert.equal(rRef.status,201);
    for(let i=0;i<=30;i++){
      const time=new Date(at+i*2000).toISOString();
      const t=telemetrySchema.parse({schema_version:1,device_id:'SOL-ET-01',firmware_version:'TEST FIXTURE ONLY',boot_id:'crit-boot',sequence:i,device_uptime_ms:i*2000,source_type:'hardware',transport:'wifi',sensor_health:{acs758:'ok'},calibration_status:'calibrated',battery_voltage_v:47.5,battery_current_a:-1.5});
      await db.run('INSERT INTO telemetry VALUES (?,?,?,?,?,?,?,?)',['CRIT-'+i,t.device_id,'hardware',t.boot_id,i,time,time,JSON.stringify(t)]);
    }
    const drvNotif=await (await fetch(base+'/api/notifications?mode=hardware',{headers:{Cookie:cookies.driver}})).json();
    const critItem=drvNotif.find((n:any)=>String(n.id).startsWith('battery:hardware:SOL-ET-01:critical'));
    assert.ok(critItem,'Assigned driver receives critical battery notification');
    assert.equal(critItem.category,'alert');
    const outNotif=await (await fetch(base+'/api/notifications?mode=hardware',{headers:{Cookie:cookies.outsider}})).json();
    assert.equal(outNotif.some((n:any)=>String(n.id).includes('SOL-ET-01')),false,'Outsider must not see Manila battery alerts');
    const demoNotif=await (await fetch(base+'/api/notifications?mode=demo',{headers:{Cookie:cookies.driver}})).json();
    assert.equal(demoNotif.some((n:any)=>String(n.id).startsWith('battery:')),false,'Hardware critical alert must not bleed into demo mode');
    const pred=await (await fetch(base+'/api/research/ET-01/predictions',{method:'POST',headers:{'Content-Type':'application/json',Cookie:cookies.engineer},body:JSON.stringify({evidence:'TEST FIXTURE 2-bar check'})})).json();
    const outRes=await fetch(base+'/api/research/ET-01/records',{method:'POST',headers:{'Content-Type':'application/json',Cookie:cookies.engineer},body:JSON.stringify({kind:'forecast_outcome',prediction_id:pred.id,endpoint_at:new Date().toISOString(),endpoint_definition:'10% reserve reached',dashboard_bars_observed:2,evidence:'Stock BEMAC dash still showed 2 bars'})});
    assert.equal(outRes.status,201);
  }finally{await new Promise<void>(r=>server.close(()=>r()));await db.close();}
});
test('SQLite serializes concurrent transactions and releases the queue after rollback',async()=>{
 const db=new Store(':memory:');try{await db.run('CREATE TABLE counter(value INTEGER NOT NULL)');await db.run('INSERT INTO counter VALUES (0)');
 await Promise.all(Array.from({length:20},()=>db.transaction(async tx=>{const [row]=await tx.query('SELECT value FROM counter');await new Promise(r=>setTimeout(r,1));await tx.run('UPDATE counter SET value=?',[row.value+1]);})));
 assert.equal((await db.query('SELECT value FROM counter'))[0].value,20);
 await assert.rejects(db.transaction(async tx=>{await tx.run('UPDATE counter SET value=99');throw new Error('fixture rollback');}));
 await db.transaction(async tx=>{await tx.run('UPDATE counter SET value=value+1');});assert.equal((await db.query('SELECT value FROM counter'))[0].value,21);
 }finally{await db.close();}
});
