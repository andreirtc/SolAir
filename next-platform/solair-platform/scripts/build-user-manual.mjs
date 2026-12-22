import { chromium } from "playwright";
import { readFileSync, mkdirSync, copyFileSync, existsSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const data = JSON.parse(readFileSync(resolve(ROOT, "src/content/solair-user-manual.json"), "utf8"));
const logoPath = resolve(ROOT, "public/solair-logo-transparent.png");
const logoDataUri = existsSync(logoPath)
  ? `data:image/png;base64,${readFileSync(logoPath).toString("base64")}`
  : "";

const esc = (s) =>
  String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");

const totalPages = data.sections.length + 1;

const tocHtml = data.sections
  .map(
    (s, i) =>
      `<a class="toc-item" href="#chapter-${esc(s.id)}"><span>${String(i + 1).padStart(2, "0")}</span>${esc(s.title)}</a>`
  )
  .join("");

const chaptersHtml = data.sections
  .map((s, idx) => {
    const stepsHtml = s.steps
      .map(
        (st, j) => `
      <div class="step">
        <div class="step-num">${String(j + 1).padStart(2, "0")}</div>
        <div class="step-body">
          <h3>${esc(st.title)}</h3>
          <p>${esc(st.text)}</p>
        </div>
      </div>`
      )
      .join("");
    const notesHtml = s.notes
      .map(
        (n) => `
      <div class="note-box">
        <strong>${esc(n.title)}</strong>
        <p>${esc(n.text)}</p>
      </div>`
      )
      .join("");
    return `
    <section class="page" id="chapter-${esc(s.id)}">
      <div class="page-top"><span>SOLTRIKE | USER MANUAL</span><span>VERSION ${esc(data.version)}</span></div>
      <div class="page-body">
        <div class="eyebrow">${String(idx + 1).padStart(2, "0")}</div>
        <h2>${esc(s.title)}</h2>
        <p class="summary">${esc(s.summary)}</p>
        <div class="steps">${stepsHtml}</div>
        <div class="notes">${notesHtml}</div>
      </div>
      <div class="page-foot"><span>Driver guide | ${esc(data.updated)}</span><span>${idx + 2} / ${totalPages}</span></div>
    </section>`;
  })
  .join("");

const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>${esc(data.title)}</title>
<style>
  @page { size: A4; margin: 0; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: "DejaVu Sans", Arial, Helvetica, sans-serif; color: #202B3A; background: #fff; }
  .page {
    width: 210mm; height: 297mm; padding: 0; position: relative;
    display: flex; flex-direction: column; page-break-after: always; overflow: hidden;
    border-top: 7px solid #1959B5;
  }
  .page:last-child { page-break-after: auto; }
  .page-top {
    display: flex; justify-content: space-between; align-items: center;
    padding: 8mm 15mm 0 15mm; font-size: 8pt; color: #536170; letter-spacing: 0.04em;
  }
  .page-body { flex: 1; padding: 10mm 15mm 8mm 15mm; }
  .page-foot {
    display: flex; justify-content: space-between; align-items: center;
    margin: 0 15mm 9mm 15mm; padding-top: 3mm; border-top: 1px solid #DCE0E4;
    font-size: 8pt; color: #536170;
  }
  .logo { width: 46mm; height: auto; margin-bottom: 10mm; display: block; }
  .eyebrow { font-size: 9.5pt; font-weight: 700; color: #1959B5; letter-spacing: 0.08em; margin-bottom: 4mm; text-transform: uppercase; }
  h1 { font-size: 32pt; line-height: 1.15; color: #202B3A; margin-bottom: 5mm; }
  .subtitle { font-size: 13pt; line-height: 1.45; color: #536170; margin-bottom: 6mm; }
  .intro { font-size: 10pt; line-height: 1.55; color: #202B3A; margin-bottom: 8mm; }
  .toc-head { font-size: 10.5pt; font-weight: 700; color: #202B3A; margin-bottom: 3.5mm; }
  .toc { display: flex; flex-direction: column; gap: 2.8mm; margin-bottom: 8mm; }
  .toc-item { font-size: 10.5pt; color: #1959B5; text-decoration: none; display: flex; gap: 4mm; }
  .toc-item span { font-weight: 700; width: 7mm; }
  .quick-note { font-size: 9pt; line-height: 1.48; color: #536170; background: #EAF0FB; padding: 4mm 5mm; border-radius: 2mm; }
  h2 { font-size: 21pt; line-height: 1.2; color: #202B3A; margin-bottom: 3.5mm; }
  .summary { font-size: 10.5pt; line-height: 1.45; color: #536170; margin-bottom: 6.5mm; }
  .steps { display: flex; flex-direction: column; gap: 4mm; margin-bottom: 6mm; }
  .step { display: flex; gap: 4mm; align-items: flex-start; }
  .step-num { width: 8mm; font-size: 10.5pt; font-weight: 700; color: #1959B5; flex-shrink: 0; padding-top: 0.3mm; }
  .step-body h3 { font-size: 10.2pt; font-weight: 700; color: #202B3A; margin-bottom: 1mm; }
  .step-body p { font-size: 9.6pt; line-height: 1.45; color: #202B3A; }
  .notes { display: flex; flex-direction: column; gap: 3mm; }
  .note-box { background: #EAF0FB; padding: 3.5mm 4.5mm; border-radius: 2mm; }
  .note-box strong { display: block; font-size: 9pt; color: #202B3A; margin-bottom: 1mm; }
  .note-box p { font-size: 8.8pt; line-height: 1.4; color: #536170; }
</style>
</head>
<body>
  <section class="page">
    <div class="page-top"><span>SOLTRIKE | USER MANUAL</span><span>VERSION ${esc(data.version)}</span></div>
    <div class="page-body">
      ${logoDataUri ? `<img class="logo" src="${logoDataUri}" alt="SOLTRIKE logo" />` : ""}
      <div class="eyebrow">YOUR EVERYDAY COMPANION</div>
      <h1>SOLTRIKE<br/>User manual</h1>
      <p class="subtitle">${esc(data.subtitle)}</p>
      <p class="intro">${esc(data.introduction)}</p>
      <div class="toc-head">Inside this guide</div>
      <div class="toc">${tocHtml}</div>
      <div class="quick-note"><strong>Thesis Title (Manila BEMAC 68VM):</strong> SOLTRIKE: Solar Energy Harvesting with Predictive Battery Analytics and Edge-Computed Anti-Tamper IoT Monitoring for Manila Commuter E-Trikes.</div>
    </div>
    <div class="page-foot"><span>Driver guide | ${esc(data.updated)}</span><span>1 / ${totalPages}</span></div>
  </section>
  ${chaptersHtml}
</body>
</html>`;

const outPdf = resolve(ROOT, "output/pdf/SOLAIR-user-manual.pdf");
const pubPdf = resolve(ROOT, "public/downloads/SOLAIR-user-manual.pdf");
mkdirSync(dirname(outPdf), { recursive: true });
mkdirSync(dirname(pubPdf), { recursive: true });

const browser = await chromium.launch({ headless: true });
try {
  const page = await browser.newPage();
  await page.setContent(html, { waitUntil: "load" });
  await page.pdf({
    path: outPdf,
    format: "A4",
    printBackground: true,
    margin: { top: "0", right: "0", bottom: "0", left: "0" },
  });
} finally {
  await browser.close();
}
copyFileSync(outPdf, pubPdf);
console.log(`Generated ${totalPages}-page SOLTRIKE user manual PDF -> ${pubPdf}`);
