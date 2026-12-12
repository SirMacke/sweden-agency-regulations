// PROTOTYPE. Do readers find their municipality more easily with a large map (1)
// or a searchable A–Ö list and locator map (2)? Switch on the existing page with ?variant=.
export function mount({variant, shapes, places, select, $, h, t, tipAt, municipalCounts}) {
  if (places.length !== 290 || Object.keys(shapes.paths).length !== 290 ||
      places.some(m => !shapes.paths[m.kommunkod])) throw Error("Municipal map mismatch");

  const sv = (se, en) => document.documentElement.lang === "sv" ? se : en;
  const section = $("kommun-karta");
  const button = (text, click) => {
    const b = h("button", {type: "button"}, text);
    b.onclick = click;
    return b;
  };
  const zoomIn = button("+", () => zoom(2));
  const zoomOut = button("−", () => zoom(.5));
  const reset = button("↺", () => zoom(0));
  const marker = h("div.geo-marker", {"aria-hidden": "true", hidden: ""});
  const frame = h("div.geo-frame", h("div.geo-tools", zoomIn, zoomOut, reset),
    h("small", "SCB · 2023"));
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("aria-hidden", "true"); // The searchable list provides the same choices.
  svg.innerHTML = '<defs><pattern id="absent" patternUnits="userSpaceOnUse" width="90" height="90" patternTransform="rotate(-45)"><rect width="90" height="90" fill="var(--bg)"/><rect width="42" height="90" fill="var(--ink)"/></pattern></defs>';
  frame.append(svg, marker);
  const title = h("label", {for: "geo-search"});
  const query = h("input", {type: "search", id: "geo-search", autocomplete: "off", "aria-controls": "geo-list"});
  const choices = h("div", {id: "geo-list"});
  const finder = h("div.geo-finder", title, query, choices);
  const detail = h("div.geo-detail", {"aria-live": "polite", "aria-atomic": "true", tabindex: "-1"});
  const key = h("ul.geo-key.legend");
  const panel = h("div.geo-panel", finder, frame, detail, key);
  const label = h("span", {"aria-live": "polite"});
  const prev = button("←", flip), next = button("→", flip);
  const switcher = h("div.geo-switch", prev, label, next);
  let picked, scale = 1, cx, cy, drag, moved;
  const paths = new Map(), rows = new Map();
  const status = m => !m.source ? "missing" : m.live ? "findings" : "clean";

  for (const m of places) {
    const path = document.createElementNS(svg.namespaceURI, "path");
    path.setAttribute("d", shapes.paths[m.kommunkod]);
    path.dataset.code = m.kommunkod;
    path.dataset.status = status(m);
    path.onpointermove = e => {
      if (!drag && e.pointerType === "mouse") tipAt(e, h("b", m.name), municipalCounts(m));
    };
    path.onpointerleave = () => { $("tip").hidden = true; };
    path.onclick = () => { if (!moved) choose(m); };
    paths.set(m, path);
    svg.append(path);
    const row = button("", e => choose(m, !e.detail));
    row.tabIndex = -1;
    row.append(h("span", m.name), h("b", m.source ? m.live : "–"), h("span", m.source ? m.typos : "–"));
    row.onkeydown = e => {
      if (e.key === "ArrowUp" || e.key === "ArrowDown") {
        e.preventDefault();
        const target = e.key === "ArrowDown" ? row.nextElementSibling : row.previousElementSibling;
        if (target?.matches("button")) target.focus();
        else if (e.key === "ArrowUp") query.focus();
      }
    };
    rows.set(m, row);
  }

  // Fit to the actual frame so the narrow silhouette never stretches on resize.
  function unit() {
    return Math.max(shapes.width / svg.clientWidth, shapes.height / svg.clientHeight) * 1.07 / scale;
  }
  function draw() {
    if (!frame.clientWidth) return;
    if (scale === 1) { cx = shapes.width / 2; cy = shapes.height / 2; }
    const w = svg.clientWidth * unit(), h = svg.clientHeight * unit();
    cx = Math.max(0, Math.min(shapes.width, cx));
    cy = Math.max(0, Math.min(shapes.height, cy));
    svg.setAttribute("viewBox", [cx - w / 2, cy - h / 2, w, h].join(" "));
    svg.classList.toggle("zoomed", scale > 1);
    zoomOut.disabled = reset.disabled = scale === 1;
    zoomIn.disabled = scale === 64;
    marker.hidden = !picked || scale !== 1 || svg.clientWidth < 300;
    if (!marker.hidden) {
      const box = paths.get(picked).getBoundingClientRect(), mapBox = svg.getBoundingClientRect();
      const x = box.left + box.width / 2 - mapBox.left;
      marker.textContent = picked.name;
      marker.style.left = x + "px";
      marker.style.top = (box.top + box.height / 2 - mapBox.top) + "px";
      marker.classList.toggle("west", x > mapBox.width / 2);
    }
  }
  function center() {
    const box = paths.get(picked).getBBox();
    cx = box.x + box.width / 2;
    cy = box.y + box.height / 2;
  }
  function zoom(factor) {
    if (scale === 1 && picked) center();
    scale = Math.max(1, Math.min(64, scale * factor));
    draw();
  }
  svg.onpointerdown = e => {
    moved = false;
    if (scale === 1) return;
    drag = {x: e.clientX, y: e.clientY, cx, cy};
    $("tip").hidden = true;
  };
  svg.onpointermove = e => {
    if (!drag) return;
    const dx = drag.x - e.clientX, dy = drag.y - e.clientY;
    if (!moved && Math.hypot(dx, dy) < 4) return;
    moved = true;
    svg.setPointerCapture(e.pointerId);
    cx = drag.cx + dx * unit();
    cy = drag.cy + dy * unit();
    draw();
  };
  svg.onpointerup = svg.onpointercancel = svg.onpointerleave = () => { drag = null; };

  function choose(m, keyboard = false) {
    $("tip").hidden = true;
    if (picked) {
      paths.get(picked).classList.remove("chosen");
      rows.get(picked).removeAttribute("aria-current");
    }
    picked = m;
    const path = paths.get(m);
    path.classList.add("chosen");
    svg.append(path);
    rows.get(m).setAttribute("aria-current", "true");
    if (scale > 1) center();
    draw();
    query.value = "";
    query.blur();
    listing();
    results();
    if (variant === "2") revealRow();
    if (keyboard) detail.focus({preventScroll: true});
  }
  function revealRow() {
    if (!picked || !rows.get(picked).isConnected) return;
    const row = rows.get(picked);
    choices.scrollTop += row.getBoundingClientRect().top - choices.getBoundingClientRect().top
      - (choices.clientHeight - row.offsetHeight) / 2;
  }
  function results() {
    if (!picked) {
      detail.replaceChildren(h("p", sv("Välj en kommun på kartan eller i sökresultatet för att se fynd och felskrivningar.",
          "Choose a municipality on the map or in the search results to see findings and misprints.")));
      return;
    }
    const headings = h("div.geo-heading", h("h3", picked.name), h("span", picked.county));
    if (!picked.source) {
      detail.replaceChildren(headings, h("p", t("municipalMissing") + "."));
      return;
    }
    const stat = (kind, caption) => {
      const n = picked[kind];
      const node = h(n ? "a" : "span", h("b", n), h("span", caption));
      if (n) {
        node.href = "#kommuner";
        node.onclick = () => select(picked.kommunkod, kind);
      }
      return node;
    };
    detail.replaceChildren(headings, h("div.geo-stats",
      stat("live", sv("Bekräftade fynd", "Confirmed findings")),
      stat("typos", sv("Felskrivningar", "Misprints"))));
  }

  function matches() {
    const q = query.value.trim().toLocaleLowerCase("sv");
    if (!q) return places;
    const first = [], rest = [];
    for (const m of places) {
      const name = m.name.toLocaleLowerCase("sv");
      if (name.startsWith(q) || m.kommunkod.startsWith(q)) first.push(m);
      else if (name.includes(q)) rest.push(m);
    }
    return first.concat(rest);
  }
  function listing() {
    choices.hidden = variant === "1" && !query.value.trim();
    const found = matches();
    choices.replaceChildren(h("div.geo-columns", h("span", t("municipality")),
      h("span", t("statusFindings")), h("span", sv("Felskr.", "Typos"))), ...found.map(m => rows.get(m)));
    if (!found.length) choices.append(h("p", sv("Ingen kommun hittades.", "No municipality found.")));
    choices.scrollTop = 0;
  }
  query.oninput = listing;
  query.onkeydown = e => {
    if (e.key === "ArrowDown") {
      e.preventDefault();
      choices.hidden = false;
      choices.querySelector("button")?.focus();
    }
    if (e.key === "Enter" && query.value.trim() && matches().length) {
      const found = matches();
      choose(found.find(m => m.name.localeCompare(query.value.trim(), "sv", {sensitivity: "accent"}) === 0) || found[0], true);
    }
  };
  finder.onkeydown = e => {
    if (e.key === "Escape") {
      query.value = "";
      query.focus();
      listing();
    }
  };
  for (const event of ["pointerdown", "focusin"]) document.addEventListener(event, e => {
    if (variant === "1" && !finder.contains(e.target)) choices.hidden = true;
  });
  query.onfocus = listing;

  function layout() {
    section.dataset.layout = variant;
    query.placeholder = variant === "2" ? sv("Sök kommun", "Find municipality")
      : sv("Sök på namn eller kommunkod", "Search by name or municipal code");
    label.textContent = variant === "1" ? sv("Prototyp 1 · Karta", "Prototype 1 · Map")
      : sv("Prototyp 2 · Lista", "Prototype 2 · List");
    listing();
    draw();
    if (variant === "2") revealRow();
  }
  function flip() {
    variant = variant === "1" ? "2" : "1";
    const url = new URL(location.href);
    url.searchParams.set("variant", variant);
    history.replaceState(null, "", url);
    layout();
    section.scrollIntoView();
  }
  document.addEventListener("keydown", e => {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey || e.target.isContentEditable ||
        e.target.closest("input,textarea,select,[role=tablist]")) return;
    if (["ArrowLeft", "ArrowRight"].includes(e.key)) { e.preventDefault(); flip(); }
  });

  const css = h("link", {rel: "stylesheet", href: "./map-prototype.css"});
  css.onload = () => {
    draw();
    if (!location.hash || location.hash === "#kommun-karta") section.scrollIntoView();
  };
  document.head.append(css);
  document.querySelector('nav a[href="#kommuner"]').href = "#kommun-karta";
  $("municipal-key").before(panel);
  section.append(switcher);
  new ResizeObserver(draw).observe(frame);
  return () => {
    title.textContent = sv("Hitta din kommun", "Find your municipality");
    for (const [b, text] of [[zoomIn, sv("Zooma in", "Zoom in")], [zoomOut, sv("Zooma ut", "Zoom out")],
        [reset, sv("Hela Sverige", "All of Sweden")], [prev, sv("Föregående", "Previous")], [next, sv("Nästa", "Next")]]) {
      b.setAttribute("aria-label", text);
      b.title = text;
    }
    for (const [m, row] of rows) row.setAttribute("aria-label", m.name + " · " + municipalCounts(m));
    const item = (state, symbol, caption) => {
      const count = places.filter(m => status(m) === state).length;
      const unit = count === 1 ? sv("kommun", "municipality") : sv("kommuner", "municipalities");
      return h("li", h("span.sw", {"data-status": state, "aria-hidden": "true"}, symbol),
        h("span", caption), h("span.geo-total", count + " " + unit));
    };
    key.replaceChildren(item("findings", "1+", sv("Med bekräftade fynd", "With confirmed findings")),
      item("clean", "✓", sv("Granskade utan fynd", "Reviewed, no findings")),
      item("missing", "", t("municipalMissing")));
    $("municipal-key").textContent = t("municipalCoverage", {total: places.length,
      covered: places.filter(m => m.source).length, missing: places.filter(m => !m.source).map(m => m.name).join(", ")})
      + " " + sv("Noll gäller bara granskade texter.", "Zero applies only to the texts reviewed.");
    layout();
    results();
  };
}
