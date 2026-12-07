(() => {
  const repositoryButtons = document.querySelectorAll("[data-github-repository]");
  if (!repositoryButtons.length) return;

  const cacheKey = "sencif.github.stars";
  const cacheLifetime = 10 * 60 * 1000;
  const endpoint = "https://api.github.com/repos/Sencif/Sencif";
  const countNodes = document.querySelectorAll("[data-repository-star-count]");

  const showCount = (count) => {
    countNodes.forEach((node) => {
      node.textContent = new Intl.NumberFormat(document.documentElement.lang).format(count);
      const badge = node.closest("[data-repository-stars]");
      if (badge) {
        badge.hidden = false;
        const label = badge.querySelector("[data-repository-star-label]");
        if (label) {
          const isSpanish = document.documentElement.lang.toLowerCase().startsWith("es");
          label.textContent = isSpanish
            ? (count === 1 ? " estrella" : " estrellas")
            : (count === 1 ? " star" : " stars");
        }
      }
    });
  };

  const readFreshCache = () => {
    try {
      const cached = JSON.parse(window.sessionStorage.getItem(cacheKey));
      const age = Date.now() - cached?.fetchedAt;
      if (
        Number.isSafeInteger(cached?.count) && cached.count >= 0 &&
        Number.isFinite(age) && age >= 0 && age <= cacheLifetime
      ) return cached.count;
    } catch {
      // Storage may be disabled; the public link remains available.
    }
    return null;
  };

  const cachedCount = readFreshCache();
  if (cachedCount !== null) {
    showCount(cachedCount);
    return;
  }

  fetch(endpoint, { headers: { Accept: "application/vnd.github+json" } })
    .then((response) => {
      if (!response.ok) throw new Error("GitHub API response was not successful");
      return response.json();
    })
    .then((repository) => {
      const count = repository?.stargazers_count;
      if (!Number.isSafeInteger(count) || count < 0) return;

      showCount(count);
      try {
        window.sessionStorage.setItem(cacheKey, JSON.stringify({ count, fetchedAt: Date.now() }));
      } catch {
        // A successful response is still displayed when storage is disabled.
      }
    })
    .catch(() => {
      // Keep the count hidden and the repository link usable on failure.
    });
})();
