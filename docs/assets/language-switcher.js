(() => {
  const languageLinks = document.querySelectorAll("[data-language-link]");

  languageLinks.forEach((link) => {
    link.addEventListener("click", () => {
      const currentHash = window.location.hash;
      if (!currentHash || currentHash === "#") return;

      const destination = new URL(link.href, window.location.href);
      destination.hash = currentHash;
      link.href = destination.href;
    });
  });
})();

