async (page) => {
  const context = page.context();
  const origin = "http://127.0.0.1:8768/";
  const endpoint = "https://api.github.com/repos/Sencif/Sencif";
  const results = [];
  const state = { mode: "success", count: 142, calls: 0 };
  const ensure = (condition, message) => { if (!condition) throw new Error(message); };

  await context.unrouteAll();
  await context.route(endpoint, async (route) => {
    state.calls += 1;
    if (state.mode === "failure") return route.abort("failed");
    const body = state.mode === "invalid"
      ? { stargazers_count: "many" }
      : { stargazers_count: state.count };
    return route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(body) });
  });

  const inspectHeaders = async (language, expectedCount) => {
    const buttons = page.locator("[data-github-repository]");
    ensure(await buttons.count() === 2, "Expected desktop and mobile repository links");
    for (const button of await buttons.all()) {
      ensure(await button.getAttribute("href") === "https://github.com/Sencif/Sencif", "Official repository URL changed");
      const badge = button.locator("[data-repository-stars]");
      if (expectedCount === null) ensure(await badge.evaluate((node) => node.hidden), "Unavailable count should stay hidden");
      else {
        ensure(!(await badge.evaluate((node) => node.hidden)), "Valid count should be available");
        ensure((await badge.innerText()).includes(expectedCount), "Unexpected star count");
        ensure((await badge.innerText()).includes(language === "es" ? "estrellas" : "stars"), "Counter label not localized");
      }
    }
  };

  // Fresh API result is displayed and stored; a reload reuses it without another request.
  await page.evaluate(() => sessionStorage.clear());
  state.calls = 0;
  await page.goto(origin);
  await page.locator("[data-repository-stars]:not([hidden])").first().waitFor({ timeout: 5000 }).catch(() => { throw new Error("Fresh English response did not display; API calls: " + state.calls); });
  await inspectHeaders("en", "142");
  await page.waitForTimeout(1000);
  ensure(state.calls === 1, "Star counter should not poll periodically");
  ensure(state.calls === 1, "Fresh load should make one API request");
  await page.reload();
  await inspectHeaders("en", "142");
  ensure(state.calls === 1, "Fresh session cache should prevent a second API request");
  results.push({ scenario: "fresh response and session cache", apiCalls: state.calls });

  // An expired cache is refreshed once and the result is localized in Spanish.
  state.count = 143;
  await page.evaluate(() => sessionStorage.setItem("sencif.github.stars", JSON.stringify({ count: 15, fetchedAt: Date.now() - 600001 })));
  state.calls = 0;
  await page.goto(origin + "es/");
  await page.locator("[data-repository-stars]:not([hidden])").first().waitFor({ timeout: 5000 }).catch(() => { throw new Error("Expired cache refresh did not display; API calls: " + state.calls); });
  await inspectHeaders("es", "143");
  ensure(state.calls === 1, "Expired cache should make one API request");
  await page.setViewportSize({ width: 390, height: 900 });
  await page.locator(".mobile-menu summary").focus();
  await page.keyboard.press("Space");
  ensure(await page.locator(".mobile-menu").getAttribute("open") !== null, "Mobile menu must open by keyboard");
  ensure(await page.locator(".mobile-menu [data-repository-stars]").isVisible(), "Mobile repository button should be visible in the menu");
  results.push({ scenario: "expired cache and Spanish mobile menu", apiCalls: state.calls });

  // Verify Spanish singular on a fresh isolated session.
  const singularContext = await context.browser().newContext();
  let singularCalls = 0;
  await singularContext.route(endpoint, async (route) => {
    singularCalls += 1;
    await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify({ stargazers_count: 1 }) });
  });
  const singularPage = await singularContext.newPage();
  await singularPage.goto(origin + "es/");
  await singularPage.locator("[data-repository-stars]:not([hidden])").first().waitFor();
  const singularTexts = await singularPage.locator("[data-repository-stars]").allTextContents();
  ensure(singularTexts.length === 2 && singularTexts.every((text) => text.includes("1 estrella") && !text.includes("estrellas")), "Spanish singular should be localized in both headers");
  ensure(singularCalls === 1, "Spanish singular should use one API request");
  results.push({ scenario: "Spanish singular label", apiCalls: singularCalls });
  await singularContext.close();

  // An invalid response or network failure hides the count while leaving the link available.
  for (const mode of ["invalid", "failure"]) {
    state.mode = mode;
    await page.evaluate(() => sessionStorage.clear());
    state.calls = 0;
    await page.goto(origin);
    await page.waitForTimeout(150);
    await inspectHeaders("en", null);
    ensure(state.calls === 1, mode + " should trigger one initial request");
    results.push({ scenario: mode, apiCalls: state.calls, countHidden: true, repositoryLink: "available" });
  }

  // A stale value must not be shown if the refresh fails.
  state.mode = "failure";
  await page.evaluate(() => sessionStorage.setItem("sencif.github.stars", JSON.stringify({ count: 22, fetchedAt: Date.now() - 600001 })));
  state.calls = 0;
  await page.goto(origin);
  await page.waitForTimeout(150);
  await inspectHeaders("en", null);
  ensure(state.calls === 1, "Expired cache should not suppress the initial refresh");
  results.push({ scenario: "expired cache and unavailable API", apiCalls: state.calls, staleCountHidden: true });

  await context.unroute(endpoint);
  await page.goto(origin);
  return results;
}
