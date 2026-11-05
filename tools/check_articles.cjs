// Сверка статей с калькуляторами: открывает каждую ссылку «Посчитать» из статей в браузере
// и сравнивает итог калькулятора с числом, которое напечатано в статье.
//
//   BUILD_NOW=2027-02-08T09:00+03:00 CHECKS_OUT=/tmp/checks.json python3 tools/build.py
//   NODE_PATH=…/node_modules node tools/check_articles.cjs /tmp/checks.json
//
// Нужен Playwright (как для tools/og/render.cjs). Страницы открываются с диска, сеть не нужна.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const checks = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const norm = (s) => String(s).replace(/[\s ]+/g, " ").trim();
const number = (s) => parseFloat(norm(s).replace(/ (?=\d)/g, "").replace(",", ".").match(/-?\d+(\.\d+)?/)[0]);

(async () => {
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  const page = await browser.newPage();
  await page.route(/^https?:\/\//, (r) => r.abort());
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  let bad = 0;
  const seen = new Set();
  for (const c of checks) {
    if (seen.has(c.url)) continue;
    seen.add(c.url);
    await page.goto("file://" + path.join(ROOT, c.url.split("?")[0]) + "?" + c.url.split("?")[1]);
    const res = await page.evaluate(() => ({
      big: (document.querySelector(".res-big") || {}).textContent || "",
      error: (document.querySelector(".res-error") || {}).textContent || "",
      rows: [...document.querySelectorAll(".res-rows li")].map((li) => [li.children[0].textContent, li.children[1].textContent]),
    }));
    const problems = [];
    if (res.error) problems.push("калькулятор: " + res.error);
    else if (number(res.big) !== c.big) problems.push(`итог ${norm(res.big)}, в статье ${c.big}`);
    for (const [label, value] of c.rows) {
      const row = res.rows.find((r) => r[0].startsWith(label));
      if (!row || !norm(row[1]).includes(norm(value))) problems.push(`«${label}»: ${row ? norm(row[1]) : "нет строки"}, в статье ${value}`);
    }
    if (problems.length) {
      bad++;
      console.log("РАСХОЖДЕНИЕ " + c.url + "\n  " + problems.join("\n  "));
    }
  }
  console.log(`ссылок проверено: ${seen.size}, расхождений: ${bad}, ошибок JS: ${errors.length ? JSON.stringify(errors) : "нет"}`);
  await browser.close();
  process.exitCode = bad || errors.length ? 1 : 0;
})();
