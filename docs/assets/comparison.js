(() => {
  "use strict";
  const form = document.querySelector("[data-comparison-filters]");
  const table = document.querySelector("[data-comparison-table]");
  const region = document.querySelector("[data-comparison-region]");
  const status = document.querySelector("[data-comparison-status]");
  if (!form || !table || !region || !status) return;

  const frameworkInputs = [...form.querySelectorAll('[name="frameworks"]')];
  const categoryInputs = [...form.querySelectorAll('[name="categories"]')];
  const differences = form.elements.namedItem("differences");
  const one = form.querySelector("[data-comparison-one]");
  const rows = [...table.querySelectorAll("[data-criterion]")];

  function update() {
    const frameworks = frameworkInputs.filter(input => input.checked).map(input => input.value);
    const categories = categoryInputs.filter(input => input.checked).map(input => input.value);
    differences.disabled = frameworks.length < 2;
    if (differences.disabled) differences.checked = false;
    one.hidden = frameworks.length !== 1;

    for (const cell of table.querySelectorAll("[data-framework]")) {
      cell.hidden = !frameworks.includes(cell.dataset.framework);
    }
    let visible = 0;
    for (const row of rows) {
      const results = [...row.querySelectorAll("[data-result]")]
        .filter(cell => frameworks.includes(cell.dataset.framework))
        .map(cell => cell.dataset.result);
      const differs = new Set(results).size > 1;
      row.hidden = frameworks.length === 0 || !categories.includes(row.parentElement.dataset.category)
        || (differences.checked && !differs);
      if (!row.hidden) visible += 1;
    }
    for (const body of table.tBodies) {
      body.hidden = [...body.rows].every(row => row.hidden);
    }
    region.hidden = visible === 0;
    table.style.setProperty("--framework-count", String(frameworks.length));
    status.textContent = frameworks.length === 0 ? status.dataset.zero
      : visible === 0 ? status.dataset.noRows
        : status.dataset.count.replace("{rows}", String(visible)).replace("{frameworks}", String(frameworks.length));
  }

  form.addEventListener("change", update);
  form.querySelector("[data-comparison-reset]").addEventListener("click", () => {
    form.reset();
    update();
    region.scrollLeft = 0;
    region.scrollTop = 0;
  });
  // Restore the declared initial state even after browser form-state restoration.
  form.reset();
  update();
  form.hidden = false;
})();
