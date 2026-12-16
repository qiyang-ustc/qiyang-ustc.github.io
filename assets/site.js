const menu = document.querySelector(".nav-toggle");
menu.hidden = false;
function closeMenu() {
  menu.setAttribute("aria-expanded", "false");
}
menu.addEventListener("click", () => {
  menu.setAttribute("aria-expanded", String(menu.getAttribute("aria-expanded") !== "true"));
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
    closeMenu();
    menu.focus();
  }
});
document.addEventListener("click", event => {
  if (!menu.contains(event.target)) closeMenu();
});
document.addEventListener("focusin", event => {
  if (!event.target.closest(".mast")) closeMenu();
});

const toggle = document.querySelector(".toggle");
if (toggle) {
  toggle.hidden = false;
  const views = toggle.querySelectorAll("[data-model]");
  views.forEach(control => control.addEventListener("click", () => {
    for (const view of views) {
      view.setAttribute("aria-pressed", String(view === control));
      document.getElementById(view.dataset.model).hidden = view !== control;
    }
    document.getElementById("caption").textContent = control.dataset.model === "peps"
      ? "Four virtual bonds, one physical leg" : "Two virtual bonds, one physical leg";
  }));
}

const finder = document.querySelector(".finder");
if (finder) {
  finder.hidden = false;
  const input = finder.querySelector("input");
  const buttons = finder.querySelectorAll("[data-filter]");
  const sections = document.querySelectorAll(".catalog");
  const status = document.querySelector(".status");
  const normalize = text => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
  function filter() {
    const type = finder.querySelector('[aria-pressed="true"]').dataset.filter;
    const terms = normalize(input.value.trim()).split(/\s+/);
    let count = 0;
    for (const group of sections) {
      let matches = 0;
      for (const paper of group.querySelectorAll(".paper")) {
        const text = normalize(paper.querySelector(".copy").dataset.text + " " + paper.querySelector(".date").textContent);
        paper.hidden = !terms.every(term => text.includes(term));
        if (!paper.hidden) matches++;
      }
      group.hidden = !matches || (type !== "all" && type !== group.id);
      if (!group.hidden) count += matches;
    }
    status.textContent = !count ? "No matches. Try a different term or select All."
      : input.value || type !== "all" ? count + (count === 1 ? " result" : " results") : "";
  }
  input.addEventListener("input", filter);
  buttons.forEach(button => button.addEventListener("click", () => {
    buttons.forEach(b => b.setAttribute("aria-pressed", String(b === button)));
    filter();
  }));
  document.querySelectorAll(".copy").forEach(button => {
    button.hidden = false;
    button.setAttribute("aria-live", "polite");
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(button.dataset.text);
        button.textContent = "Copied";
        setTimeout(() => { button.textContent = "Copy citation"; }, 2200);
      } catch {
        const field = document.createElement("textarea");
        field.value = button.dataset.text;
        field.readOnly = true;
        field.rows = 4;
        field.setAttribute("aria-label", "Select and copy the citation");
        field.style.width = "100%";
        button.replaceWith(field);
        field.focus();
        field.select();
        field.addEventListener("blur", () => field.replaceWith(button), {once:true});
      }
    });
  });
}
