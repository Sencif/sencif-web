async (page) => {
  const browser = page.context().browser();
  const origin = "http://127.0.0.1:8768";
  const checks = [];
  const ensure = (condition, message) => { if (!condition) throw new Error(message); };
  const contexts = [];
  const errors = [];
  const inspectErrors = tab => {
    tab.on("pageerror", error => errors.push(error.message));
    tab.on("response", response => {
      if (response.url().startsWith(origin) && response.status() >= 400) errors.push(response.url());
    });
  };
  try {
    for (const [lang, route] of [["en", "comparison.html"], ["es", "es/comparacion.html"]]) {
      const context = await browser.newContext({ viewport: { width: 1440, height: 1000 } });
      contexts.push(context);
      // Deterministic optional counter; the comparison itself performs no remote requests.
      await context.route("https://api.github.com/repos/Sencif/Sencif", route => route.fulfill({ json: { stargazers_count: 7 } }));
      const tab = await context.newPage();
      inspectErrors(tab);
      await tab.goto(origin + "/sencif-web/" + route);
      const form = tab.locator("[data-comparison-filters]");
      const visibleRows = () => tab.locator("[data-criterion]:visible").count();
      const setFrameworks = async ids => {
        for (const input of await form.locator('[name="frameworks"]').all()) {
          await input.setChecked(ids.includes(await input.inputValue()));
        }
      };
      ensure(await form.isVisible(), "Filters not progressively enabled");
      ensure(await form.locator('[name="frameworks"]:checked').count() === 7, "Initial frameworks");
      ensure(await form.locator('[name="categories"]:checked').count() === 7, "Initial categories");
      ensure(await visibleRows() === 53 && !await form.locator('[name="differences"]').isChecked(), "Initial rows/differences");
      ensure(await tab.locator("[data-result]").count() === 371, "Cell inventory");
      ensure(await tab.locator('a[aria-current="page"][href$="' + (lang === "es" ? "comparacion.html" : "comparison.html") + '"]').count() === 2, "Current-page navigation");
      checks.push(lang + ": initial 7 frameworks, 7 categories, 53 rows, 371 cells");

      await setFrameworks([]);
      ensure(await visibleRows() === 0 && await form.locator('[name="differences"]').isDisabled(), "Zero-framework state");
      ensure(await tab.locator("[data-comparison-status]").innerText() === await tab.locator("[data-comparison-status]").getAttribute("data-zero"), "Localized empty message");
      await setFrameworks(["sencif"]);
      ensure(await visibleRows() === 53 && await form.locator('[name="differences"]').isDisabled(), "Single-framework state");
      ensure(await tab.locator('thead [data-framework]:visible').count() === 1 && await tab.locator("[data-comparison-one]").isVisible(), "Single column/hint");
      checks.push(lang + ": zero and single framework");

      await setFrameworks(["spec-kit", "template"]);
      await form.locator('[name="differences"]').check();
      ensure(!await tab.locator('[data-criterion="focus"]').isVisible(), "Same result with different explanatory text must be hidden");
      ensure(await tab.locator('[data-criterion="unit"]').isVisible(), "Different descriptive units must be shown");
      ensure(!await tab.locator('[data-criterion="license"]').isVisible(), "Same MIT result must be hidden");
      ensure(!await tab.locator('[data-criterion="components"]').isVisible(), "Same insufficient-evidence result must be hidden");
      await setFrameworks(["sencif", "aiup"]);
      ensure(await tab.locator('[data-criterion="license"]').isVisible(), "MIT vs Apache must differ");
      ensure(await tab.locator('[data-criterion="components"]').isVisible(), "Documented vs insufficient evidence must differ");
      ensure(!await tab.locator('[data-criterion="incremental"]').isVisible(), "Same documented result must be hidden");
      await setFrameworks(["sencif"]);
      ensure(!await form.locator('[name="differences"]').isChecked(), "Disabled differences must be cleared");
      checks.push(lang + ": differences use result codes, including descriptors, never explanatory text");

      for (const input of await form.locator('[name="categories"]').all()) await input.uncheck();
      ensure(await visibleRows() === 0, "Zero-category state");
      await form.locator('[name="categories"][value="installation"]').check();
      ensure(await visibleRows() === 10, "Category filter must show installation's 10 criteria");
      await form.locator("[data-comparison-reset]").click();
      ensure(await visibleRows() === 53 && await form.locator('[name="frameworks"]:checked').count() === 7
        && await form.locator('[name="categories"]:checked').count() === 7
        && !await form.locator('[name="differences"]').isChecked()
        && !await form.locator('[name="differences"]').isDisabled(), "Exact reset state");
      checks.push(lang + ": zero categories, category selection and exact reset");

      const firstInput = form.locator('[name="frameworks"]').first();
      await firstInput.focus();
      await tab.keyboard.press("Space");
      ensure(!await firstInput.isChecked(), "Native keyboard checkbox");
      await tab.keyboard.press("Space");
      ensure(await firstInput.isChecked(), "Native keyboard checkbox toggle back");
      const scrollRegion = tab.locator("[data-comparison-region]");
      await scrollRegion.focus();
      await tab.keyboard.press("ArrowRight");
      await tab.waitForFunction(() => document.querySelector("[data-comparison-region]").scrollLeft > 0);
      ensure(await scrollRegion.evaluate(el => el.clientHeight < el.scrollHeight), "Matrix must have bounded vertical scrolling");
      ensure(await tab.locator("thead th").first().evaluate(el => getComputedStyle(el).position === "sticky"), "Framework headers must stay visible");
      await scrollRegion.evaluate(el => { el.scrollLeft = 0; });
      checks.push(lang + ": keyboard checkboxes and horizontal table navigation");

      // Derive an expected subset mathematically from a captured, unfiltered table.
      const values = await tab.locator("[data-criterion]").evaluateAll(rows => rows.map(row => ({
        id: row.dataset.criterion,
        cells: Object.fromEntries([...row.querySelectorAll("[data-result]")].map(cell => [cell.dataset.framework, cell.dataset.result]))
      })));
      await setFrameworks(["sencif", "spec-kit", "openspec"]);
      await form.locator('[name="differences"]').check();
      const expected = values.filter(row => new Set(["sencif", "spec-kit", "openspec"].map(id => row.cells[id])).size > 1).map(row => row.id);
      const actual = await tab.locator("[data-criterion]:visible").evaluateAll(rows => rows.map(row => row.dataset.criterion));
      ensure(JSON.stringify(expected) === JSON.stringify(actual), "Exact multi-framework difference rows");
      checks.push(lang + ": exact three-framework differences (" + actual.length + " rows)");
      await form.locator("[data-comparison-reset]").click();

      for (const width of [320, 390, 768, 980, 1024, 1120, 1240, 1280, 1440, 1920]) {
        await tab.setViewportSize({ width, height: 1000 });
        await tab.evaluate(() => window.scrollTo(0, 0));
        ensure(!await tab.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1), "Page overflow " + lang + " " + width);
        ensure(await tab.locator("[data-language-link]:visible").count() === 1, "Visible language selector " + width);
        const mobile = await tab.locator(".mobile-menu").isVisible();
        if (mobile) {
          await tab.locator(".mobile-menu summary").focus();
          await tab.keyboard.press("Space");
          ensure(await tab.locator('.mobile-menu-panel a[href="' + (lang === "es" ? "comparacion.html" : "comparison.html") + '"]').isVisible(), "Comparison menu link " + width);
          await tab.keyboard.press("Space");
        }
        if (width === 390 || width === 1440) {
          await tab.screenshot({ path: ".agents/iterations/iteration-12/artifacts/comparison-" + lang + "-" + width + ".png" });
        }
      }
      checks.push(lang + ": ten viewport widths, language and menu, no page overflow");
      await tab.goto(origin + "/sencif-web/" + route + "#method");
      await tab.locator("[data-language-link]:visible").click();
      await tab.waitForLoadState("load");
      ensure(new URL(tab.url()).hash === "#method", "Language switch must preserve section");
      ensure(await tab.locator("html").getAttribute("lang") !== lang, "Language must change");
      checks.push(lang + ": equivalent-language link and preserved section");
    }

    for (const prefix of ["/", "/sencif-web/"]) {
      const context = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 844 } });
      contexts.push(context);
      const tab = await context.newPage();
      inspectErrors(tab);
      const rowInventories = [];
      for (const route of ["comparison.html", "es/comparacion.html"]) {
        await tab.goto(origin + prefix + route);
        ensure(!await tab.locator("[data-comparison-filters]").isVisible(), "No-JS inactive controls must be hidden");
        ensure(await tab.locator("[data-criterion]:visible").count() === 53, "No-JS criteria missing");
        ensure(await tab.locator("[data-result]").count() === 371, "No-JS cells missing");
        ensure(await tab.locator(".comparison-sources article").count() === 7, "No-JS version/source records missing");
        rowInventories.push(await tab.locator("[data-result]").evaluateAll(cells => cells.map(c => [c.dataset.framework, c.dataset.result])));
      }
      ensure(JSON.stringify(rowInventories[0]) === JSON.stringify(rowInventories[1]), "EN/ES classifications must be identical");
      checks.push(prefix + ": complete static matrix without JavaScript and identical EN/ES result codes");
    }
    ensure(errors.length === 0, errors.join("\n"));
    return { browser: browser.version(), checks, errors };
  } finally {
    for (const context of contexts) await context.close();
  }
}
