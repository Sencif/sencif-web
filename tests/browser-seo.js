async (page) => {
  const browser = page.context().browser();
  const origin = "http://127.0.0.1:8768";
  const pairs = [
    ["", "es/"],
    ["how-it-works.html", "es/como-funciona.html"],
    ["structure.html", "es/estructura.html"],
    ["skills.html", "es/skills.html"],
    ["installation.html", "es/instalacion.html"],
    ["examples.html", "es/ejemplos.html"],
    ["comparison.html", "es/comparacion.html"]
  ];
  const rows = [];
  const errors = [];
  const ensure = (condition, message) => { if (!condition) throw new Error(message); };
  for (const prefix of ["/", "/sencif-web/"]) {
    for (const javaScriptEnabled of [true, false]) {
      for (const width of [390, 1440]) {
        const context = await browser.newContext({ javaScriptEnabled, viewport: { width, height: 900 } });
        const tab = await context.newPage();
        tab.on("pageerror", error => errors.push(error.message));
        tab.on("console", message => { if (message.type() === "error") errors.push(message.text()); });
        tab.on("response", response => {
          if (response.url().startsWith(origin) && response.status() >= 400)
            errors.push(response.status() + " " + response.url());
        });
        tab.on("requestfailed", request => {
          if (request.url() !== "https://api.github.com/repos/Sencif/Sencif")
            errors.push(request.url() + " " + request.failure()?.errorText);
        });
        const base = origin + prefix;
        const navigate = async (home, target) => {
          const response = await tab.goto(home);
          ensure(response.status() === 200, "Home HTTP " + response.status());
          if (!target) return;
          const menu = width < 1000 ? ".mobile-menu-panel" : ".desktop-nav";
          if (width < 1000) {
            await tab.locator(".mobile-menu summary").focus();
            await tab.keyboard.press("Space");
            ensure(await tab.locator(".mobile-menu").getAttribute("open") !== null, "Keyboard menu failed");
          }
          await tab.locator(menu + ' a[href="' + target + '"]').click();
          await tab.waitForLoadState("load");
        };
        const inspect = async (route, language) => {
          ensure(new URL(tab.url()).pathname === prefix + route, "Wrong navigation " + tab.url());
          const result = await tab.evaluate(() => ({
            lang: document.documentElement.lang,
            title: document.title,
            description: document.querySelector('meta[name="description"]')?.content,
            canonical: document.querySelector('link[rel="canonical"]')?.href,
            mainText: document.querySelector("main")?.innerText.length,
            h1: document.querySelectorAll("h1").length,
            overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1,
            brokenImages: [...document.images].filter(image => !image.complete || !image.naturalWidth).length
          }));
          ensure(result.lang === language && result.h1 === 1 && result.mainText > 400, "Essential HTML missing " + route);
          ensure(result.title && result.description, "Metadata missing " + route);
          ensure(result.canonical === "https://sencif.github.io/sencif-web/" + route, "Canonical changed " + route);
          ensure(!result.overflow && !result.brokenImages, "Layout/resources failed " + route);
          rows.push({ prefix, javaScriptEnabled, width, route, language });
        };
        try {
          for (const [en, es] of pairs) {
            await navigate(base, en);
            await inspect(en, "en");
            await tab.goto(base + en + "#main");
            await tab.locator("[data-language-link]:visible").first().click();
            await tab.waitForLoadState("load");
            ensure(new URL(tab.url()).pathname === prefix + es, "EN to ES failed");
            ensure(!javaScriptEnabled || new URL(tab.url()).hash === "#main", "Fragment lost EN to ES");
            await inspect(es, "es");
            if (prefix === "/sencif-web/" && !javaScriptEnabled && en === "") {
              await tab.screenshot({ path: ".playwright-cli/seo-home-es-" + width + ".png", fullPage: true });
            }
            await tab.goto(base + es + "#main");
            await tab.locator("[data-language-link]:visible").first().click();
            await tab.waitForLoadState("load");
            ensure(new URL(tab.url()).pathname === prefix + en, "ES to EN failed");
            ensure(!javaScriptEnabled || new URL(tab.url()).hash === "#main", "Fragment lost ES to EN");
            await navigate(base + "es/", es.slice(3));
            ensure(new URL(tab.url()).pathname === prefix + es, "Spanish navigation failed");
          }
          const sitemap = await context.request.get(base + "sitemap.xml");
          ensure(sitemap.status() === 200 && (await sitemap.text()).includes("<urlset"), "Sitemap HTTP failed");
        } finally {
          await context.close();
        }
      }
    }
  }
  ensure(errors.length === 0, errors.join("\n"));
  return { browser: browser.version(), pageScenarios: rows.length, rows, errors };
}
