const { chromium } = require("playwright");

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  await page.goto("http://localhost:3000", { waitUntil: "networkidle" });
  await page.screenshot({
    path: "C:\\Users\\Hype AMD\\Downloads\\tgs_cloud_awan\\report-assets\\aplikasi.png",
    fullPage: true,
  });
  await page.goto("http://localhost:3000/health", { waitUntil: "networkidle" });
  await page.screenshot({
    path: "C:\\Users\\Hype AMD\\Downloads\\tgs_cloud_awan\\report-assets\\health.png",
    fullPage: true,
  });
  await browser.close();
})();
