async (page) => {
  const browser = page.context().browser();
  const origin = "http://127.0.0.1:8768";
  const artifacts = ".agents/iterations/iteration-12/artifacts";
  const results = [];
  const errors = [];
  const ensure = (value, message) => { if (!value) throw new Error(message); };
  const sizes = [[1440, 900], [1920, 1080], [768, 1024], [1024, 768], [390, 844], [320, 568]];

  // Capture geometry and hit testing together: dimensions alone cannot detect an overlay.
  const inspect = async tab => tab.evaluate(() => {
    const region = document.querySelector("[data-comparison-region]");
    const rect = region.getBoundingClientRect();
    const heads = [...region.querySelectorAll("thead th")].filter(el => !el.hidden);
    const corner = heads[0].getBoundingClientRect();
    const headerBottom = Math.max(...heads.map(el => el.getBoundingClientRect().bottom));
    const rows = [...region.querySelectorAll("[data-criterion]")].filter(el => !el.hidden && !el.parentElement.hidden);
    const inView = rows.filter(el => {
      const r = el.getBoundingClientRect();
      return r.bottom > headerBottom + 2 && r.top < rect.top + region.clientHeight - 2;
    });
    const exposed = (el, left, top, right, bottom) => {
      const r = el.getBoundingClientRect();
      const x = (Math.max(left, r.left) + Math.min(right, r.right)) / 2;
      const y = (Math.max(top, r.top) + Math.min(bottom, r.bottom)) / 2;
      const hit = document.elementFromPoint(x, y);
      return x >= left && x <= right && y >= top && y <= bottom && (hit === el || el.contains(hit));
    };
    const dataHeads = heads.slice(1);
    const first = dataHeads[0].getBoundingClientRect();
    const last = dataHeads.at(-1).getBoundingClientRect();
    return {
      viewport: [innerWidth, innerHeight],
      region: { left: rect.left, top: rect.top, right: rect.right, bottom: rect.bottom, width: rect.width, height: rect.height },
      scroll: [region.scrollLeft, region.scrollTop],
      maximum: [region.scrollWidth - region.clientWidth, region.scrollHeight - region.clientHeight],
      header: { top: corner.top, bottom: headerBottom, criterionRight: corner.right },
      pageOverflow: document.documentElement.scrollWidth > innerWidth + 1,
      font: parseFloat(getComputedStyle(region.querySelector("td:not([hidden])")).fontSize),
      firstWhole: first.left >= corner.right - 1 && first.right <= rect.left + region.clientWidth + 1,
      lastWhole: last.left >= corner.right - 1 && last.right <= rect.left + region.clientWidth + 1,
      versions: dataHeads.every(el => el.querySelector(".comparison-version").textContent.trim().length > 0),
      visibleCriteria: inView.map(row => ({
        id: row.dataset.criterion,
        pinned: Math.abs(row.cells[0].getBoundingClientRect().left - rect.left - 1) <= 1,
        exposed: exposed(row.cells[0], rect.left + 1, headerBottom + 1, corner.right, rect.top + region.clientHeight)
      })),
      headersExposed: heads.filter(el => {
        const r = el.getBoundingClientRect();
        return r.right > corner.right + 2 && r.left < rect.left + region.clientWidth - 2;
      }).every(el => exposed(el, corner.right + 1, corner.top, rect.left + region.clientWidth, headerBottom)),
      focus: getComputedStyle(region).outlineStyle,
      sourceCount: region.querySelectorAll(".comparison-source").length
    };
  });
  const align = async tab => {
    await tab.evaluate(() => {
      const region = document.querySelector("[data-comparison-region]");
      const header = document.querySelector(".site-header").getBoundingClientRect().height;
      window.scrollTo({ top: scrollY + region.getBoundingClientRect().top - header - 16, behavior: "instant" });
    });
  };
  const position = async (tab, x, y) => {
    await tab.locator("[data-comparison-region]").evaluate((el, [x, y]) => {
      el.scrollLeft = (el.scrollWidth - el.clientWidth) * x;
      el.scrollTop = (el.scrollHeight - el.clientHeight) * y;
    }, [x, y]);
    // Rendering also needs to settle when page JavaScript is disabled.
    await tab.waitForTimeout(50);
  };
  const traverse = async (tab, name, capture) => {
    const positions = [];
    await align(tab);
    for (const [vy, y] of [["start", 0], ["middle", 0.5], ["end", 1]]) {
      for (const [hx, x] of [["first", 0], ["middle", 0.5], ["last", 1]]) {
        await position(tab, x, y);
        const g = await inspect(tab);
        const label = name + "-" + vy + "-" + hx;
        ensure(!g.pageOverflow, label + ": page overflow");
        ensure(g.region.top >= 70 && g.region.bottom <= g.viewport[1], label + ": region/scrollbar outside viewport");
        ensure(g.region.width >= g.viewport[0] - 50, label + ": unused viewport width");
        ensure(g.header.top >= g.region.top && g.header.bottom < g.region.bottom - 40, label + ": clipped framework header");
        if (y > 0) ensure(Math.abs(g.header.top - g.region.top - 1) <= 1, label + ": header not pinned");
        ensure(g.versions && g.headersExposed, label + ": version or header obscured");
        ensure(g.visibleCriteria.length > 0 && g.visibleCriteria.every(c => c.pinned && c.exposed), label + ": criterion obscured " + JSON.stringify({ region: g.region, header: g.header, criteria: g.visibleCriteria }));
        ensure(g.font >= 14, label + ": illegible body font");
        if (x === 0) ensure(g.firstWhole, label + ": first framework clipped");
        if (x === 1) ensure(g.lastWhole, label + ": last framework clipped");
        if (capture) {
          g.screenshot = "matrix-" + label + ".png";
          await tab.screenshot({ path: artifacts + "/" + g.screenshot });
        }
        positions.push({ vertical: vy, horizontal: hx, ...g });
      }
    }
    return positions;
  };
  const frameworks = async (tab, ids) => {
    for (const input of await tab.locator('[name="frameworks"]').all()) {
      await input.setChecked(ids.includes(await input.inputValue()));
    }
  };
  const interact = async (tab, context, touch, name) => {
    const region = tab.locator("[data-comparison-region]");
    const settle = async () => {
      const stopped = await region.evaluate(el => new Promise(resolve => {
        let last = [el.scrollLeft, el.scrollTop];
        let stable = 0;
        let elapsed = 0;
        const timer = setInterval(() => {
          const current = [el.scrollLeft, el.scrollTop];
          stable = current[0] === last[0] && current[1] === last[1] ? stable + 50 : 0;
          elapsed += 50;
          last = current;
          if (stable >= 250 || elapsed >= 5000) {
            clearInterval(timer);
            resolve(stable >= 250);
          }
        }, 50);
      }));
      ensure(stopped, name + ": native scroll did not settle");
    };
    await align(tab);
    await position(tab, 0, 0);
    const limits = (await inspect(tab)).maximum;
    await region.focus();
    await tab.keyboard.press("ArrowRight");
    if (limits[0] > 0) await tab.waitForFunction(() => document.querySelector("[data-comparison-region]").scrollLeft > 0)
      .catch(error => { throw new Error(name + ": ArrowRight: " + error.message); });
    await tab.keyboard.press("PageDown");
    if (limits[1] > 0) await tab.waitForFunction(() => document.querySelector("[data-comparison-region]").scrollTop > 0)
      .catch(error => { throw new Error(name + ": PageDown: " + error.message); });
    // Let native keyboard scrolling finish before testing a different input device.
    await settle();
    ensure(await region.evaluate(el => el.matches(":focus-visible") && getComputedStyle(el).outlineStyle !== "none"), name + ": keyboard focus missing");
    if (touch) {
      const cdp = await context.newCDPSession(tab);
      const swipe = async horizontal => {
        await position(tab, 0, 0);
        const g = await inspect(tab);
        const startX = g.region.right - 24;
        const startY = g.region.bottom - 50;
        const distance = horizontal ? Math.min(140, startX - g.header.criterionRight - 10) : 150;
        await cdp.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: startX, y: startY }] });
        for (let step = 1; step <= 8; step++) {
          await cdp.send("Input.dispatchTouchEvent", { type: "touchMove", touchPoints: [{
            x: startX - (horizontal ? distance * step / 8 : 0),
            y: startY - (horizontal ? 0 : distance * step / 8)
          }] });
        }
        await cdp.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
        await tab.waitForFunction(horizontal => document.querySelector("[data-comparison-region]")[horizontal ? "scrollLeft" : "scrollTop"] > 10, horizontal)
          .catch(error => { throw new Error(name + ": touch " + (horizontal ? "horizontal: " : "vertical: ") + error.message); });
        await settle();
      };
      if (limits[0] > 0) await swipe(true);
      if (limits[1] > 0) await swipe(false);
      await cdp.detach();
    } else {
      await position(tab, 0, 0);
      const g = await inspect(tab);
      await tab.mouse.move(g.region.right - 60, g.region.bottom - 60);
      await tab.mouse.wheel(250, 300);
      await tab.waitForFunction(([maxX, maxY]) => {
        const el = document.querySelector("[data-comparison-region]");
        return (maxX === 0 || el.scrollLeft > 0) && (maxY === 0 || el.scrollTop > 0);
      }, limits).catch(error => { throw new Error(name + ": wheel: " + error.message); });
      await settle();
    }
    return { keyboard: "ArrowRight/PageDown; visible focus", pointer: touch ? "CDP touch swipes, both axes" : "wheel, both axes" };
  };
  const sourceAccess = async tab => {
    const region = tab.locator("[data-comparison-region]");
    const checked = [];
    for (const [id, x] of [["sencif", 1], ["template", 0]]) {
      await position(tab, x, 0);
      const link = tab.locator('[data-framework="' + id + '"] .comparison-source').first();
      await link.focus();
      await tab.waitForTimeout(200);
      const visible = await link.evaluate(el => {
        const r = el.getBoundingClientRect();
        const container = el.closest("[data-comparison-region]").getBoundingClientRect();
        const criterion = el.closest("tr").cells[0].getBoundingClientRect();
        const header = el.closest("table").querySelector("thead").getBoundingClientRect();
        const hit = document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2);
        return r.left >= criterion.right - 1 && r.right <= container.right + 1 && r.top >= header.bottom - 1
          && r.bottom <= container.bottom + 1 && (hit === el || el.contains(hit));
      });
      ensure(visible, "Focused source clipped for " + id);
      checked.push(id);
    }
    await region.focus();
    return checked;
  };

  for (const [lang, route] of [["en", "comparison.html"], ["es", "es/comparacion.html"]]) {
    for (const [width, height] of sizes) {
      const touch = width <= 1024;
      const context = await browser.newContext({ viewport: { width, height }, hasTouch: touch, isMobile: touch });
      try {
        await context.route("https://api.github.com/repos/Sencif/Sencif", route => route.fulfill({ json: { stargazers_count: 7 } }));
        const tab = await context.newPage();
        tab.on("pageerror", error => errors.push(error.message));
        const name = lang + "-" + width + "x" + height;
        await tab.goto(origin + "/sencif-web/" + route);
        const positions = await traverse(tab, name, true);
        const sources = await sourceAccess(tab);
        const interaction = await interact(tab, context, touch, name);
        const states = [];
        await frameworks(tab, ["sencif"]);
        ensure(await tab.locator('[name="differences"]').isDisabled(), name + ": single differences");
        states.push({ state: "single", positions: await traverse(tab, name + "-single", false) });
        await frameworks(tab, ["sencif", "spec-kit", "template"]);
        states.push({ state: "subset", positions: await traverse(tab, name + "-subset", false) });
        await tab.locator('[name="differences"]').check();
        for (const input of await tab.locator('[name="categories"]').all()) {
          await input.setChecked(["installation", "trace"].includes(await input.inputValue()));
        }
        states.push({ state: "categories-differences", positions: await traverse(tab, name + "-filtered", false) });
        await interact(tab, context, touch, name + "-filtered");
        await tab.locator("[data-comparison-reset]").click();
        ensure(await tab.locator('[name="frameworks"]:checked').count() === 7
          && await tab.locator('[name="categories"]:checked').count() === 7
          && !await tab.locator('[name="differences"]').isChecked(), name + ": reset");
        ensure(await tab.locator("[data-comparison-region]").evaluate(el => el.scrollLeft === 0 && el.scrollTop === 0), name + ": reset scroll origin");
        states.push({ state: "reset", positions: await traverse(tab, name + "-reset", false) });
        await frameworks(tab, []);
        ensure(!await tab.locator("[data-comparison-region]").isVisible()
          && (await tab.locator("[data-comparison-status]").innerText()).length > 0, name + ": zero state");
        results.push({ name, viewport: { width, height }, touch, positions, sources, interaction, states, zero: "localized status, hidden region" });
      } finally {
        await context.close();
      }
    }
  }
  const noJavaScript = [];
  for (const prefix of ["/", "/sencif-web/"]) {
    for (const [lang, route] of [["en", "comparison.html"], ["es", "es/comparacion.html"]]) {
      for (const [width, height] of [[1440, 900], [320, 568]]) {
        const context = await browser.newContext({ javaScriptEnabled: false, viewport: { width, height } });
        try {
          const tab = await context.newPage();
          await tab.goto(origin + prefix + route);
          const name = "nojs-" + (prefix === "/" ? "root-" : "project-") + lang + "-" + width + "x" + height;
          ensure(await tab.locator("[data-result]").count() === 371, name + ": static inventory");
          noJavaScript.push({ name, positions: await traverse(tab, name, false) });
        } finally {
          await context.close();
        }
      }
    }
  }
  ensure(errors.length === 0, errors.join("\n"));
  return { browser: browser.version(), results, noJavaScript, errors };
}
