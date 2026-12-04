/* Renders the Mermaid diagrams of projects/*/README.md to tools/content/diagrams/*.svg with theme colours.
   Run it only after you changed a diagram:
   npm install playwright-core mermaid   then   node tools/render_diagrams.mjs   then   python tools/build.py */
import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.resolve(here, '..');
const font = fs.readFileSync(path.join(root, 'assets/fonts/instrument-sans-latin-wght-normal.woff2')).toString('base64');
const mermaid = fs.readFileSync(createRequire(import.meta.url).resolve('mermaid/dist/mermaid.min.js'), 'utf8');
const out = path.join(root, 'tools/content/diagrams');
fs.mkdirSync(out, { recursive: true });
const browser = await chromium.launch({ channel: 'msedge' });
const page = await browser.newPage();
await page.setContent(`<style>@font-face{font-family:"Instrument Sans";src:url(data:font/woff2;base64,${font});font-weight:400 700}body{font-family:"Instrument Sans"}</style><p>Warm up <b>font</b></p><div id="x"></div>`);
await page.addScriptTag({ content: mermaid });
await page.evaluate(() => document.fonts.ready);
// placeholder colours that are replaced by CSS variables afterwards
const C = { '#a1b2c1': 'var(--surface)', '#a1b2c2': 'var(--line-strong)', '#a1b2c3': 'var(--ink)', '#a1b2c4': 'var(--ink-2)', '#a1b2c5': 'var(--sunken)', '#a1b2c6': 'var(--teal)' };
const k = Object.keys(C);
let n = 0;
for (const dir of fs.readdirSync(path.join(root, 'projects')).sort()) {
  const md = fs.readFileSync(path.join(root, 'projects', dir, 'README.md'), 'utf8');
  const blocks = [...md.matchAll(/```mermaid\n([\s\S]*?)```/g)].map(m => m[1]);
  for (const [i, code] of blocks.entries()) {
    let svg = await page.evaluate(async ([code, k, id]) => {
      mermaid.initialize({ startOnLoad: false, theme: 'base', htmlLabels: false, fontFamily: '"Instrument Sans"', flowchart: { htmlLabels: false, curve: 'basis', padding: 10, nodeSpacing: 26, rankSpacing: 30, wrappingWidth: 118 }, sequence: { useMaxWidth: true },
        themeVariables: { fontFamily: '"Instrument Sans"', fontSize: '14px', background: k[0], primaryColor: k[0], primaryBorderColor: k[1], primaryTextColor: k[2], secondaryColor: k[4], tertiaryColor: k[4], lineColor: k[3], textColor: k[2], mainBkg: k[0], nodeBorder: k[1], clusterBkg: k[4], clusterBorder: k[1], edgeLabelBackground: k[4], titleColor: k[2],
          actorBkg: k[0], actorBorder: k[1], actorTextColor: k[2], actorLineColor: k[1], signalColor: k[3], signalTextColor: k[2], labelBoxBkgColor: k[0], noteBkgColor: k[4], noteTextColor: k[2], noteBorderColor: k[1], activationBkgColor: k[4], activationBorderColor: k[1] } });
      const { svg } = await mermaid.render(id, code);
      return svg;
    }, [code, k, `dg${dir.slice(0, 2)}${i}`]);
    for (const [hex, v] of Object.entries(C)) svg = svg.replaceAll(hex, v).replaceAll(hex.toUpperCase(), v);
    const rgb = h => `rgb(${parseInt(h.slice(1, 3), 16)}, ${parseInt(h.slice(3, 5), 16)}, ${parseInt(h.slice(5, 7), 16)})`;
    for (const [hex, v] of Object.entries(C)) svg = svg.replaceAll(rgb(hex), v);
    svg = svg.replace(/ style="max-width: [\d.]+px;[^"]*"/, '').replace(/ aria-roledescription="[^"]*"/, '');
    svg = svg.replace(/filter:\s*drop-shadow\([^;]*?\)\)?;?/g, '').replace(/ filter="url\([^"]*\)"/g, '').replace(/rgba\(161, 178, 197, 0.5\)/g, 'var(--sunken)');
    const vw = parseFloat(/viewBox="[-\d.]+ [-\d.]+ ([\d.]+)/.exec(svg)[1]);
    svg = svg.replace('<svg ', `<svg style="max-width:${Math.round(vw)}px;min-width:${Math.round(Math.min(vw, Math.max(vw * 0.78, 480)))}px" `);
    fs.writeFileSync(path.join(out, `${dir.slice(0, 2)}-${i + 1}.svg`), svg);
    n++;
  }
}
console.log(n, 'diagrams');
await browser.close();
