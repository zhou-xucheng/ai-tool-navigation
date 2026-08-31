const { chromium } = require('playwright');

async function main() {
  const [browserPath, url, output, widthText, heightText] = process.argv.slice(2);
  const width = Number(widthText);
  const height = Number(heightText);
  if (!browserPath || !url || !output || !Number.isInteger(width) || !Number.isInteger(height)) {
    throw new Error('usage: capture_page.cjs BROWSER URL OUTPUT WIDTH HEIGHT');
  }

  const browser = await chromium.launch({ headless: true, executablePath: browserPath });
  try {
    const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
    const consoleErrors = [];
    page.on('console', (message) => {
      if (message.type() === 'error') consoleErrors.push(message.text());
    });
    page.on('pageerror', (error) => consoleErrors.push(error.message));
    const response = await page.goto(url, { waitUntil: 'networkidle' });
    const layout = await page.evaluate(() => {
      const actionHeights = [...document.querySelectorAll('.actions > *')]
        .map((element) => element.getBoundingClientRect().height);
      return {
        inner_width: window.innerWidth,
        document_client_width: document.documentElement.clientWidth,
        document_scroll_width: document.documentElement.scrollWidth,
        body_scroll_width: document.body.scrollWidth,
        minimum_action_height: actionHeights.length ? Math.min(...actionHeights) : 0,
        visible_tool_count: document.querySelectorAll('.tool').length,
        result_text: document.querySelector('#count')?.textContent || '',
      };
    });
    layout.http_status = response?.status() || 0;
    layout.console_error_count = consoleErrors.length;
    await page.screenshot({ path: output, type: 'png' });
    process.stdout.write(`${JSON.stringify(layout)}\n`);
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  process.stderr.write(`${error.stack || error}\n`);
  process.exitCode = 1;
});
