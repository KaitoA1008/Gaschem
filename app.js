const NAMES = {"fixed": "Fixed flow regulators", "dial": "Dial flow regulators", "demand": "Demand flow regulators", "vari": "Vari-flow regulators", "trigger": "Trigger regulators", "c10": "C10 cylinder valves", "adapters": "Connectors and adapters"};
const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];

// Menu trên điện thoại
$(".menu").addEventListener("click", (e) => e.currentTarget.setAttribute("aria-expanded", $("#nav").classList.toggle("open")));

// Ô tìm kiếm mở ra khi bấm kính lúp
$("[data-search]").addEventListener("click", (e) => {
  const form = $("#search"); form.hidden = !form.hidden; e.currentTarget.setAttribute("aria-expanded", !form.hidden);
  if (!form.hidden) form.q.focus();
});

// Danh sách hỏi giá, nhớ giữa các trang
const read = () => { try { return JSON.parse(localStorage.getItem("gc-list") || "[]").filter((k) => NAMES[k]); } catch { return []; } };
let list = read();
function paint() {
  $$("[data-count]").forEach((el) => (el.textContent = list.length));
  $$("[data-add]").forEach((b) => { const on = list.includes(b.dataset.add); b.classList.toggle("added", on); b.textContent = on ? "Added ✓" : "Add to enquiry"; });
  const ul = $("[data-picked]");
  if (ul) {
    ul.replaceChildren(...list.map((k) => {
      const li = document.createElement("li"), x = document.createElement("button");
      li.textContent = NAMES[k]; x.type = "button"; x.textContent = "Remove"; x.addEventListener("click", () => toggle(k)); li.append(x); return li;
    }));
    $("[data-empty]").hidden = list.length > 0;
  }
}
function toggle(k) {
  list = list.includes(k) ? list.filter((x) => x !== k) : [...list, k];
  try { localStorage.setItem("gc-list", JSON.stringify(list)); } catch {}
  paint();
}

document.addEventListener("click", (e) => {
  const add = e.target.closest("[data-add]"), spec = e.target.closest("[data-spec]"), zoom = e.target.closest("[data-zoom]");
  if (add) toggle(add.dataset.add);
  if (spec) { $("#spec [data-body]").replaceChildren($("#t-" + spec.dataset.spec).content.cloneNode(true)); paint(); $("#spec").showModal(); }
  if (zoom) { const i = $("#zoom img"); i.src = zoom.dataset.zoom; i.alt = zoom.querySelector("img").alt; $("#zoom").showModal(); }
  if (e.target.matches("dialog, [data-close], #zoom img")) e.target.closest("dialog").close();
});

// Bộ lọc sản phẩm
const filters = $$("[data-f]");
let query = (new URLSearchParams(location.search).get("q") || "").trim();
if (query) $(".search input").value = query;
function filter() {
  let n = 0;
  $$(".product").forEach((card) => {
    const ok = (!query || card.textContent.toLowerCase().includes(query.toLowerCase())) && filters.every((s) => !s.value || (s.dataset.f === "mats" ? card.dataset.mats.split(" ").includes(s.value) : card.dataset[s.dataset.f] === s.value));
    card.hidden = !ok; if (ok) { n++; card.classList.add("in"); }
  });
  $("[data-shown]").textContent = `${n} product ${n === 1 ? "family" : "families"}`;
  $("[data-none]").hidden = n > 0;
}
if (filters.length) { filters.forEach((s) => s.addEventListener("change", filter)); $("[data-reset]").addEventListener("click", () => { filters.forEach((s) => (s.value = "")); query = ""; $(".search input").value = ""; filter(); }); filter(); }

// Công cụ tính
const fmt = (v) => v.toLocaleString("en-GB", { maximumSignificantDigits: 4 });
function runtime() {
  const [v, p, q] = ["v", "p", "q"].map((k) => parseFloat($(`[data-r="${k}"]`).value));
  if (!(v > 0 && p > 0 && q > 0)) return ($("[data-rout]").textContent = "Enter all three values");
  const gas = v * p, min = gas / q;
  $("[data-rout]").textContent = `About ${min >= 60 ? Math.floor(min / 60) + " h " + Math.floor(min % 60) + " min" : Math.floor(min) + " min"}\n(${fmt(gas)} L of gas)`;
}
if ($("[data-rout]")) { $$("[data-r]").forEach((i) => i.addEventListener("input", runtime)); runtime(); }
$$("[data-c]").forEach((input) => {
  const key = input.dataset.c, unit = $(`[data-u="${key}"]`), out = $(`[data-out="${key}"]`);
  const run = () => {
    const base = parseFloat(input.value) * parseFloat(unit.value);
    out.textContent = Number.isFinite(base) ? [...unit.options].filter((o) => !o.selected).map((o) => `${fmt(base / o.value)} ${o.text}`).join("\n") : "Enter a value";
  };
  input.addEventListener("input", run); unit.addEventListener("change", run); run();
});

// Gửi: ghép nội dung và danh sách vào email soạn sẵn
const form = $("#f");
if (form) form.addEventListener("submit", (e) => {
  e.preventDefault();
  const d = new FormData(form), line = (l, k) => (d.get(k) ? `${l}: ${d.get(k)}\n` : "");
  const body = d.get("message") + "\n\n" + (list.length ? "Interested in:\n- " + list.map((k) => NAMES[k]).join("\n- ") + "\n\n" : "") +
    line("Gas", "gas") + line("Flow or pressure", "need") + `Name: ${d.get("first")} ${d.get("last")}\n` + line("Company", "company") + line("Email", "email");
  location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent("Website enquiry")}&body=${encodeURIComponent(body)}`;
});

// Carousel ảnh: tự chạy, dừng khi rê chuột, đang chọn bằng bàn phím hoặc bấm Pause
const carousel = $(".carousel");
if (carousel) {
  const track = carousel.querySelector(".track"), dots = [...carousel.querySelectorAll(".dots button")], pause = carousel.querySelector("[data-pause]");
  let at = 0, stopped = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const mark = () => dots.forEach((d, i) => d.setAttribute("aria-current", i === at));
  const go = (i) => { at = (i + dots.length) % dots.length; track.scrollTo({ left: at * track.clientWidth }); mark(); };
  const label = () => (pause.textContent = stopped ? "Play" : "Pause");
  carousel.querySelector("[data-prev]").addEventListener("click", () => go(at - 1));
  carousel.querySelector("[data-next]").addEventListener("click", () => go(at + 1));
  dots.forEach((d, i) => d.addEventListener("click", () => go(i)));
  pause.addEventListener("click", () => { stopped = !stopped; label(); });
  track.addEventListener("scrollend", () => { at = Math.round(track.scrollLeft / track.clientWidth); mark(); });
  setInterval(() => { if (!stopped && !document.hidden && !carousel.matches(":hover, :has(.track :focus-visible)")) go(at + 1); }, 4000);
  label(); mark();
}

// Chuyển động: hiện dần khi cuộn tới, số đếm lên, bóng đầu trang
if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const io = new IntersectionObserver((entries) => entries.forEach((x) => {
    if (!x.isIntersecting) return;
    const el = x.target; io.unobserve(el); el.classList.add("in");
    // gỡ class sau khi chạy xong để hiệu ứng rê chuột hoạt động bình thường
    el.addEventListener("animationend", (e) => e.target === el && el.classList.remove("anim", "in"));
    el.querySelectorAll("b").forEach(countUp);
  }), { threshold: 0.12 });
  $$(".facts .wrap>div,.intro>*,.head,.cat,.app,.svc a,.flow li,.product,.products>.ask,.tile,.services li,.card,.gallery button,.split>*,.cta .wrap>*,.calc,#f,.picked").forEach((el) => {
    el.style.setProperty("--d", ([...el.parentNode.children].indexOf(el) % 4) * 90 + "ms");
    el.classList.add("anim"); io.observe(el);
  });
}
function countUp(el) {
  const text = el.textContent, m = el.closest(".facts") && text.match(/\d+/);
  if (!m) return;
  const end = +m[0], t0 = performance.now();
  const step = (t) => {
    const k = Math.min((t - t0) / 1200, 1);
    el.textContent = text.replace(m[0], Math.round(end * (1 - (1 - k) ** 3)));
    if (k < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
const onScroll = () => $("header").classList.toggle("scrolled", scrollY > 8);
addEventListener("scroll", onScroll, { passive: true }); onScroll();
paint();
