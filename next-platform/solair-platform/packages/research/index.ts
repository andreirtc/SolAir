import { z } from 'zod';

export const batteryReferenceSchema=z.object({
  profile:z.enum(['prototype_48v_10ah','bemac_55v_80ah']),
  capacity_ah:z.number().finite().positive().max(1000),
  capacity_basis:z.enum(['nameplate','measured']),
  initial_soc_pct:z.number().finite().min(0).max(100),
  reference_basis:z.enum(['verified_reference','assumed_reference']),
  reference_at:z.iso.datetime(), reserve_pct:z.number().finite().min(0).max(99),
  charge_efficiency:z.number().finite().positive().max(1),
  evidence:z.string().trim().min(1).max(2000),
}).strict().superRefine((b,c)=>{
  if(b.initial_soc_pct<b.reserve_pct)c.addIssue({code:'custom',message:'Initial SOC is below the selected reserve'});
});
export type BatteryReference=z.infer<typeof batteryReferenceSchema>;
export type BatterySample={id:string;at:string;received_at:string;boot_id:string;sequence:number;
  current_a:number|null;voltage_v:number|null;current_valid:boolean;voltage_valid:boolean;historical:boolean};
export type BatteryEstimate=ReturnType<typeof estimateBattery>;
const finite=(x:unknown):x is number=>typeof x==='number'&&Number.isFinite(x);
export function estimateBattery(reference:BatteryReference|null,samples:BatterySample[],nowMs=Date.now()) {
  const warningThreshold=reference?Math.min(95,Math.max(25,reference.reserve_pct+10)):25;
  const criticalThreshold=reference?Math.min(warningThreshold,Math.max(15,reference.reserve_pct+5)):15;
  const base={method:'coulomb-counting-v1',quality:'unavailable',model_validated:false,
    soc_pct:null as number|null,tte_minutes:null as number|null,remaining_ah:null as number|null,
    mean_net_current_a:null as number|null,as_of:null as string|null,reference,
    reason:'Set a documented SOC reference and capacity; voltage alone is not SOC.',tte_reason:'SOC unavailable',
    covered_seconds:0,warning:'Engineering estimate, not validated depletion forecasting. Capacity, reference SOC and efficiency are stated inputs.',
    charging:{status:'unavailable' as 'charging'|'discharging'|'idle'|'unavailable',indicator_label:'Unavailable',
      charging_minutes:null as number|null,active_streak_minutes:null as number|null,
      latest_current_a:null as number|null,latest_voltage_v:null as number|null,latest_net_power_w:null as number|null,
      basis:'Validated signed net battery current is required; voltage alone does not establish charging status.'},
    battery_alert:{level:'unavailable' as 'normal'|'warning'|'critical'|'unavailable',triggered:false,
      warning_threshold_pct:warningThreshold,critical_threshold_pct:criticalThreshold,
      message:'Low-battery alerts require a continuous calibrated SOC estimate; stock voltage bars are excluded.'}};
  if(!reference)return base;
  const anchor=Date.parse(reference.reference_at);
  if(!Number.isFinite(anchor)||anchor>nowMs)return {...base,reason:'SOC reference time is invalid or in the future'};
  const ordered=samples.filter(s=>!s.historical).sort((a,b)=>Date.parse(a.at)-Date.parse(b.at));
  const last=ordered.at(-1);
  if(!last||Date.parse(last.at)<anchor)return {...base,reason:'No battery-current samples cover the SOC reference'};
  if(nowMs-Date.parse(last.at)>30000||nowMs-Date.parse(last.received_at)>30000||Date.parse(last.at)>nowMs+1000)
    return {...base,reason:'Battery samples are stale or have inconsistent clocks'};
  const valid=(s:BatterySample)=>s.current_valid&&finite(s.current_a)&&Number.isFinite(Date.parse(s.at));
  if(!valid(last))return {...base,reason:'Validated net battery current is required; uncalibrated ACS is excluded'};
  let ah=reference.capacity_ah*reference.initial_soc_pct/100,covered=0,cursor=anchor,chargingSeconds=0,activeChargeStreakSeconds=0;
  const recent:{seconds:number;amps:number}[]=[];
  const end=Date.parse(last.at);
  for(let i=1;i<ordered.length;i++){
    const p=ordered[i-1],q=ordered[i],a=Date.parse(p.at),b=Date.parse(q.at);
    if(b<=anchor)continue;
    if(a>end)break;
    if(!valid(p)||!valid(q)||p.boot_id!==q.boot_id||q.sequence<=p.sequence||b-a<=0||b-a>10000||a>cursor)
      return {...base,reason:'Missing, invalid, restarted or non-monotonic current history; establish a new SOC reference'};
    const start=Math.max(a,anchor),dt=(b-start)/1000;
    const ia=p.current_a!+(q.current_a!-p.current_a!)*(start-a)/(b-a),ib=q.current_a!;
    // Integrate positive and negative portions separately if the sign changes.
    const parts=ia*ib<0?(()=>{const fraction=Math.abs(ia)/(Math.abs(ia)+Math.abs(ib));return [[ia,0,dt*fraction],[0,ib,dt*(1-fraction)]];})():[[ia,ib,dt]];
    for(const [x,y,seconds] of parts){
      const segMean=(x+y)/2;
      ah+=segMean*seconds/3600*(segMean>0?reference.charge_efficiency:1);
      if(segMean>0.05){chargingSeconds+=seconds;activeChargeStreakSeconds+=seconds;}
      else activeChargeStreakSeconds=0;
    }
    const recentStart=Math.max(start,end-60000);
    if(b>recentStart){const ra=p.current_a!+(q.current_a!-p.current_a!)*(recentStart-a)/(b-a);recent.push({seconds:(b-recentStart)/1000,amps:(ra+ib)/2});}
    covered+=dt;cursor=b;
  }
  if(cursor!==end)return {...base,reason:'No continuous current history from the SOC reference'};
  if(ah<0||ah>reference.capacity_ah)return {...base,reason:'Integrated charge is outside the declared capacity; review the reference/capacity and re-anchor'};
  const seconds=recent.reduce((n,r)=>n+r.seconds,0);
  const mean=seconds?recent.reduce((n,r)=>n+r.amps*r.seconds,0)/seconds:null;
  const soc=100*ah/reference.capacity_ah;
  const remaining=Math.max(0,ah-reference.capacity_ah*reference.reserve_pct/100);
  const tte=seconds>=10&&mean!==null&&mean<0?remaining/(-mean)*60:null;
  const refCurrent=mean!==null?mean:last.current_a!;
  const chargeStatus:'charging'|'discharging'|'idle'=refCurrent>0.05?'charging':refCurrent<-0.05?'discharging':'idle';
  const indicatorLabel=chargeStatus==='charging'?'Charging':chargeStatus==='discharging'?'Discharging':'Idle / Standby';
  const latestV=last.voltage_valid&&finite(last.voltage_v)?last.voltage_v:null;
  const latestW=latestV!==null?last.current_a!*latestV:null;
  const alertLevel:'critical'|'warning'|'normal'=soc<=criticalThreshold?'critical':soc<=warningThreshold?'warning':'normal';
  const tteNote=tte!==null?`, ~${Math.round(tte)} min TTE`:'';
  const alertMessage=alertLevel==='critical'
    ?`Critical battery level (${soc.toFixed(1)}% estimated SOC${tteNote}) — recharge immediately; do not rely solely on stock dashboard bars.`
    :alertLevel==='warning'
      ?`Low battery warning (${soc.toFixed(1)}% estimated SOC${tteNote}) — plan charging soon.`
      :`Battery level above configured warning threshold (${warningThreshold}%).`;
  return {...base,quality:'estimated',soc_pct:soc,remaining_ah:ah,mean_net_current_a:mean,
    tte_minutes:tte,as_of:last.at,covered_seconds:covered,
    reason:reference.reference_basis==='assumed_reference'?'Estimate uses an explicitly assumed initial SOC':'Estimate uses the recorded SOC reference',
    tte_reason:tte!==null?'At the recent mean net discharge current, to the configured SOC reserve':seconds<10?'Need at least 10 seconds of recent validated current':'Charging or no net discharge; TTE is not defined',
    charging:{status:chargeStatus,indicator_label:indicatorLabel,charging_minutes:chargingSeconds/60,
      active_streak_minutes:chargeStatus==='charging'?activeChargeStreakSeconds/60:0,
      latest_current_a:last.current_a!,latest_voltage_v:latestV,latest_net_power_w:latestW,
      basis:'Signed net battery current from continuous calibrated history; positive charges, negative discharges.'},
    battery_alert:{level:alertLevel,triggered:alertLevel==='critical'||alertLevel==='warning',
      warning_threshold_pct:warningThreshold,critical_threshold_pct:criticalThreshold,message:alertMessage}};
}

const text=z.string().trim().min(1).max(2000),date=z.iso.datetime(),nonnegative=z.number().finite().nonnegative();
export const researchRecordSchema=z.discriminatedUnion('kind',[
  z.object({kind:z.literal('weatherproofing'),protocol:text,result:z.enum(['PASS','FAIL','BLOCKED','NOT TESTED']),observations:text,evidence:text}).strict(),
  z.object({kind:z.literal('tamper_trial'),scenario:z.enum(['lid','mount','motion','other']),truth:z.enum(['tamper','normal']),detected:z.boolean(),trial_at:date,evidence:text}).strict(),
  z.object({kind:z.literal('energy_trial'),scope:z.enum(['bench','on_vehicle']),start_at:date,end_at:date,solar_wh:nonnegative.nullable(),wind_wh:nonnegative.nullable(),auxiliary_wh:nonnegative.nullable(),extra_propulsion_wh:nonnegative.nullable(),conditions:text,evidence:text}).strict(),
  z.object({kind:z.literal('latency'),boundary:z.enum(['transmission','end_to_end_age']),sent_at:date,received_at:date,clocks_synchronized:z.boolean(),clock_resolution_ms:z.number().finite().positive(),transport:z.enum(['lte','wifi','usb']),evidence:text}).strict(),
  z.object({kind:z.literal('autonomy'),start_at:date,end_at:date,power_source:z.enum(['battery_only','solar_assisted','external']),endpoint:z.enum(['stopped','depleted','interrupted']),continuous:z.boolean(),evidence:text}).strict(),
  z.object({kind:z.literal('forecast_outcome'),prediction_id:z.uuid(),endpoint_at:date,endpoint_definition:text,dashboard_bars_observed:z.number().int().min(0).max(10).nullable().optional(),evidence:text}).strict(),
]);
export type StudyRecord={id:string;kind:string;created_at:string;payload:any;evidence:string};
export type ObservedLatencySample={
  id:string;boot_id:string;sequence:number;transport:string;historical:boolean;
  event_type:string|null;send_started_at:string|null;clock_synced:boolean;
  clock_sync_source:string|null;received_at:string;
};
const MAX_OBSERVED_LATENCY_MS=600000;
const latencyStats=(values:number[])=>{
  const sorted=[...values].sort((a,b)=>a-b);
  const n=sorted.length;
  return {
    n,
    min_ms:n?sorted[0]:null,
    mean_ms:n?sorted.reduce((a,b)=>a+b,0)/n:null,
    median_ms:n?(sorted[Math.floor((n-1)/2)]+sorted[Math.ceil((n-1)/2)])/2:null,
    p95_ms:n?sorted[Math.ceil(.95*n)-1]:null,
    max_ms:n?sorted[n-1]:null,
  };
};
export function summarizeObservedLatency(samples:ObservedLatencySample[]){
  let wireless_total=0,historical_excluded_count=0,missing_send_timestamp_count=0,unsynced_count=0,negative_skew_count=0,out_of_range_count=0;
  const allMs:number[]=[],eventMs:number[]=[];
  const transports:Record<'lte'|'wifi',number>={lte:0,wifi:0};
  const syncSources=new Set<string>();
  const recent:{id:string;boot_id:string;sequence:number;transport:'lte'|'wifi';event_type:string|null;send_started_at:string;received_at:string;latency_ms:number;clock_sync_source:string|null}[]=[];
  for(const s of samples){
    if(s.transport!=='lte'&&s.transport!=='wifi')continue;
    wireless_total++;
    if(s.historical){historical_excluded_count++;continue;}
    if(!s.send_started_at){missing_send_timestamp_count++;continue;}
    if(!s.clock_synced){unsynced_count++;continue;}
    const sent=Date.parse(s.send_started_at),recv=Date.parse(s.received_at);
    if(!Number.isFinite(sent)||!Number.isFinite(recv))continue;
    const ms=recv-sent;
    if(ms<0){negative_skew_count++;continue;}
    if(ms>MAX_OBSERVED_LATENCY_MS){out_of_range_count++;continue;}
    allMs.push(ms);
    if(s.event_type)eventMs.push(ms);
    transports[s.transport]++;
    if(s.clock_sync_source)syncSources.add(s.clock_sync_source);
    recent.push({id:s.id,boot_id:s.boot_id,sequence:s.sequence,transport:s.transport,event_type:s.event_type,send_started_at:s.send_started_at,received_at:s.received_at,latency_ms:ms,clock_sync_source:s.clock_sync_source});
  }
  const overall=latencyStats(allMs),events=latencyStats(eventMs);
  return {
    sop:'4.5',
    source:'observed_clock_synced_wireless_telemetry',
    ...overall,
    event_n:events.n,
    event_median_ms:events.median_ms,
    event_p95_ms:events.p95_ms,
    wireless_total,
    historical_excluded_count,
    missing_send_timestamp_count,
    unsynced_count,
    negative_skew_count,
    out_of_range_count,
    transports,
    sync_sources:[...syncSources].sort(),
    recent:recent.slice(-20),
    warning:'Computed strictly from live wireless frames stamped with cpe.send_started_at and cpe.clock_synced=true. Negative clock skew and unsynced/historical frames are excluded, never clamped. Resolution depends on sync source (sub-second for NTP; ~1000 ms for HTTP Date/CCLK).',
  };
}
const ratio=(a:number,b:number)=>b?a/b:null;
export function researchMetrics(records:StudyRecord[]){
  const trials=records.filter(r=>r.kind==='tamper_trial');let tp=0,tn=0,fp=0,fn=0;
  for(const {payload:p} of trials){if(p.truth==='tamper'){if(p.detected)tp++;else fn++;}else if(p.detected)fp++;else tn++;}
  const weather=records.filter(r=>r.kind==='weatherproofing'),completed=weather.filter(r=>['PASS','FAIL'].includes(r.payload.result));
  const latency=records.filter(r=>r.kind==='latency'&&r.payload.boundary==='transmission'&&r.payload.clocks_synchronized&&r.payload.transport!=='usb')
    .map(r=>Date.parse(r.payload.received_at)-Date.parse(r.payload.sent_at)).filter(x=>finite(x)&&x>=0).sort((a,b)=>a-b);
  const predictions=new Map(records.filter(r=>r.kind==='forecast_prediction').map(r=>[r.id,r]));
  const errors:number[]=[];
  for(const r of records.filter(r=>r.kind==='forecast_outcome')){const p=predictions.get(r.payload.prediction_id);if(!p)continue;
    const actual=(Date.parse(r.payload.endpoint_at)-Date.parse(p.created_at))/60000;
    if(actual>=0&&finite(p.payload.tte_minutes))errors.push(p.payload.tte_minutes-actual);
  }
  const energy=records.filter(r=>r.kind==='energy_trial').map(r=>{const p=r.payload,solarOnly=p.solar_wh===null||p.auxiliary_wh===null?null:p.solar_wh-p.auxiliary_wh;
    const hybrid=p.solar_wh===null||p.wind_wh===null||p.auxiliary_wh===null?null:p.solar_wh+p.wind_wh-p.auxiliary_wh;
    return {id:r.id,scope:p.scope,source:'entered_trial_evidence',solar_only_net_wh:solarOnly,hybrid_net_wh:hybrid,
      vehicle_net_benefit_wh:p.scope==='on_vehicle'&&hybrid!==null&&p.extra_propulsion_wh!==null?hybrid-p.extra_propulsion_wh:null};});
  const autonomy=records.filter(r=>r.kind==='autonomy').map(r=>({id:r.id,duration_minutes:(Date.parse(r.payload.end_at)-Date.parse(r.payload.start_at))/60000,
    qualifies_battery_only:r.payload.power_source==='battery_only'&&r.payload.continuous,
    interpretation:r.payload.power_source!=='battery_only'?'Not battery-only autonomy':!r.payload.continuous?'Interrupted interval':r.payload.endpoint==='depleted'?'Observed defined endpoint':'Observed duration only; not maximum runtime'}));
  return {
    weatherproofing:{sop:'4.1',recorded:weather.length,completed:completed.length,pass_fraction:ratio(completed.filter(r=>r.payload.result==='PASS').length,completed.length),certified:false},
    energy:{sop:'4.2',trials:energy,warning:'Manual trial evidence; bench and on-vehicle boundaries remain separate. Unmeasured wind is not zero.'},
    tamper:{sop:'4.3',n:trials.length,tp,tn,fp,fn,accuracy:ratio(tp+tn,trials.length),precision:ratio(tp,tp+fp),recall:ratio(tp,tp+fn),specificity:ratio(tn,tn+fp),f1:ratio(2*tp,2*tp+fp+fn)},
    forecasting:{sop:'4.4',n:errors.length,mae_minutes:errors.length?errors.reduce((a,b)=>a+Math.abs(b),0)/errors.length:null,rmse_minutes:errors.length?Math.sqrt(errors.reduce((a,b)=>a+b*b,0)/errors.length):null,model_validated:false},
    resilience:{sop:'4.5',latency:{n:latency.length,mean_ms:latency.length?latency.reduce((a,b)=>a+b,0)/latency.length:null,median_ms:latency.length?(latency[Math.floor((latency.length-1)/2)]+latency[Math.ceil((latency.length-1)/2)])/2:null,p95_ms:latency.length?latency[Math.ceil(.95*latency.length)-1]:null,max_ms:latency.at(-1)??null,source:'entered_clock-qualified_wireless_pairs'},autonomy},
  };
}
