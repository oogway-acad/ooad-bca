// node render.js <svgdir> <outdir>: every <svgdir>/*.svg -> <outdir>/*.png at 4x, using mermaid-cli's puppeteer
const fs = require("fs"), path = require("path"), { execSync } = require("child_process");
const root = execSync("npm root -g").toString().trim();
const puppeteer = require(path.join(root, "@mermaid-js/mermaid-cli/node_modules/puppeteer"));
(async () => {
  const [svgdir, outdir] = process.argv.slice(2);
  const browser = await puppeteer.launch({ headless: "new", args: ["--no-sandbox"] });
  const page = await browser.newPage();
  await page.setViewport({ width: 400, height: 300, deviceScaleFactor: 4 });
  for (const f of fs.readdirSync(svgdir).filter(f => f.endsWith(".svg"))) {
    await page.setContent(`<html><body style="margin:0">${fs.readFileSync(path.join(svgdir, f), "utf8")}</body></html>`);
    const el = await page.$("svg");
    await el.screenshot({ path: path.join(outdir, f.replace(/\.svg$/, ".png")) });
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
