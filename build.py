"""Sinh các trang HTML tĩnh: python -I build.py  (nội dung và ảnh lấy từ www.gaschem.co.uk, ngày 25/12/2026)."""
import json
import zlib
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
EMAIL, PHONE, TEL = "sales@gaschem.co.uk", "+44 (0) 7795 614312", "+447795614312"
# TẠM: link trên web cũ, đang trỏ tới trang của Wix. Thay bằng LinkedIn thật của Gaschem trước khi chạy thật.
LINKEDIN = "https://il.linkedin.com/company/wix-com"
ADDRESS = "Stoke-on-Trent, Staffordshire ST2 7QN, United Kingdom"
NAV = [("index.html", "Home"), ("products.html", "Products"), ("systems.html", "Systems & Services"), ("projects.html", "Projects"), ("tools.html", "Tools"), ("contact.html", "Contact")]


def ver(name):
    """Đổi theo nội dung file để trình duyệt không giữ bản CSS/JS cũ."""
    return f"{zlib.crc32((ROOT / name).read_bytes()):08x}"


def img(name, alt="", cls="", eager=False):
    w, h = Image.open(ROOT / "img" / f"{name}.webp").size
    return f'<img src="img/{name}.webp" width="{w}" height="{h}" alt="{alt}"{f" class={cls}" if cls else ""}{"" if eager else " loading=lazy"}>'


def page(file, title, desc, body, band=True):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == file else ""}>{t}</a>' for h, t in NAV)
    cta = ('<section class="cta"><div class="wrap"><div><h2>Tell us about your application</h2><p>Send us your gases, pressures and flow rates and our engineers will suggest the right equipment.</p></div>'
           f'<div class="actions"><a class="btn lime" href="contact.html">Request a quote</a><a class="btn line" href="tel:{TEL}">{PHONE}</a></div></div></section>') if band else ""
    col = lambda title, items: f"<div><h4>{title}</h4>" + "".join(f'<a href="{h}">{t}</a>' for h, t in items) + "</div>"
    footer = (f'<div class="brand">{img("logo-white", "Gaschem")}<p>UK based, working worldwide.</p>'
              f'<a class="big" href="tel:{TEL}">{PHONE}</a><a class="big" href="mailto:{EMAIL}">{EMAIL}</a>'
              f'<p>Christopher Prince<br>{ADDRESS}</p><a class="chip" href="{LINKEDIN}">LinkedIn</a></div>'
              + col("Products", [("products.html", p[1]) for p in PRODUCTS])
              + col("Services", [("systems.html", t) for t, _ in SERVICES]).replace("<div>", '<div class="wide">', 1)
              + col("Company", NAV))
    (ROOT / file).write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans:ital,wght@0,400;0,700;1,400&display=swap">
<link rel="stylesheet" href="style.css?v={ver("style.css")}"></head><body>
<header><div class="hwrap"><a class="logo" href="index.html">{img("logo", "Gaschem", eager=True)}</a>
<nav id="nav" aria-label="Main">{nav}</nav>
<div class="tools-bar"><button class="icon" type="button" data-search aria-label="Search products" aria-expanded="false" aria-controls="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg></button>
<a class="icon" href="contact.html" aria-label="Your enquiry list"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6h12M8 12h12M8 18h12M3.5 6h.01M3.5 12h.01M3.5 18h.01"/></svg><b data-count>0</b></a>
<a class="btn quote" href="contact.html">Request a quote</a>
<button class="icon menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></div>
<form class="search" id="search" action="products.html" role="search" hidden><div><input type="search" name="q" placeholder="Search products, e.g. trigger or brass" aria-label="Search products"><button class="btn">Search</button></div></form></header>
<main>{body}{cta}</main>
<footer><div class="wrap"><div class="cols">{footer}</div><p class="legal">© 2026 Gaschem. Figures shown are typical values; confirm the specification for your application with our engineers.</p></div></footer>
<script src="app.js?v={ver("app.src.js")}"></script></body></html>""", encoding="utf-8")


def phead(eyebrow, title, text, image):
    return f'<section class="phead">{img(image, eager=True)}<div class="wrap"><div><div class="crumb"><a href="index.html">Home</a> <span>/ {eyebrow}</span></div><h1>{title}</h1><p>{text}</p></div></div></section>'


def head(eyebrow, title, text="", extra=""):
    return f'<div class="head reveal"><div><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{f"<p>{text}</p>" if text else ""}</div>{extra}</div>'


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# id, tên, mô tả, kiểu điều khiển, áp suất cao?, vật liệu, thông số
PRODUCTS = [
    ("fixed", "Fixed flow regulators", "Factory-set flow for consistent delivery, with no operator variation.", "fixed", True, ["brass", "stainless"],
     [("Design", "Single stage"), ("Typical flow range", "About 0.1 to 8.0 L/min"), ("Inlet pressure", "Up to about 600 psig (40 bar); high-pressure version about 3000 psig (207 bar)"),
      ("Outlet pressure", "Typically about 60 psig (4.1 bar)"), ("Connections", "CGA600, C10, 1/8&quot; NPT or compression, custom"), ("Materials", "Nickel-plated brass, stainless steel, or stainless body with brass internals"), ("Typical uses", "Calibration gas cylinders, continuous sampling, field instruments")]),
    ("dial", "Dial flow regulators", "Switch between preset flow rates with a top-mounted dial.", "selectable", True, ["brass", "stainless"],
     [("Design", "Single-stage pressure reduction"), ("Typical flow ranges", "Low up to 0.3 L/min, medium up to 3 L/min, high up to 8 L/min"), ("Inlet pressure", "Up to about 1200 psig (83 bar); high-pressure version about 3000 psig (207 bar)"),
      ("Connections", "Inlet C10 or 1/4&quot; NPT; outlet typically 3/16&quot; hose barb"), ("Materials", "Nickel-plated brass, stainless steel or mixed"), ("Typical uses", "Calibration gas delivery, portable detector calibration, controlled purge")]),
    ("demand", "Demand flow regulators", "Gas flows only when your instrument draws it, then shuts off automatically.", "demand", True, ["brass", "stainless", "aluminium"],
     [("Operation", "Vacuum actuated, typically 0 to 3&quot; H₂O"), ("Inlet pressure", "Up to about 1200 psig; high-pressure version about 3000 psig"), ("Outlet", "3/16&quot; hose barb"),
      ("Materials", "Nickel-plated brass, stainless steel or anodised aluminium"), ("Typical uses", "Gas detection systems, portable analysers, environmental monitoring")]),
    ("vari", "Vari-flow regulators", "Continuously adjustable flow when you need fine control.", "adjustable", False, ["stainless", "aluminium"],
     [("Design", "Single stage, adjustable knob, integrated gauge"), ("Flow range", "About 0 to 8 L/min, depending on configuration"), ("Inlet pressure", "Up to about 1200 psig"), ("Materials", "Stainless steel or anodised aluminium"), ("Typical uses", "Laboratory testing, analytical instruments, variable calibration")]),
    ("trigger", "Trigger regulators", "Gas is released only while the trigger is pressed.", "manual", False, ["brass"],
     [("Typical flow range", "About 0.1 to 8.0 L/min, fixed to requirement"), ("Inlet pressure", "Up to about 1200 psig (83 bar)"), ("Outlet pressure", "About 60 psig (4.1 bar)"),
      ("Connections", "Inlet C10 (5/8&quot; x 18 UN), outlet 6 mm tube"), ("Materials", "Nickel-plated brass body, stainless steel trigger"), ("Typical uses", "Bump testing, short and field calibration")]),
    ("c10", "C10 cylinder valves", "Self-closing valves for portable and refillable calibration cylinders.", "valve", False, ["brass", "stainless", "aluminium"],
     [("Working pressure", "Up to about 1305 psig (90 bar)"), ("Threads", "Inlet 1&quot; x 14 UN, outlet 5/8&quot; x 18 UN"), ("Seals", "Viton or Buna-N"), ("Variants", "Stainless steel, brass, aluminium, burst disc, refillable and non-refillable")]),
    ("adapters", "Connectors and adapters", "Join different gas standards, regulators and cylinders.", "fitting", False, [],
     [("Pressure rating", "Up to about 1200 psi, higher depending on model"), ("Connections", "CGA600, C10, 1/4&quot; NPT male or female, aerosol fittings"), ("Seals", "Viton or Buna-N"), ("Variants", "Straight, filling, on/off valve, push-to-check, male to female and cross")]),
]
CONTROL = {"fixed": "Fixed flow", "selectable": "Preset steps", "adjustable": "Adjustable", "demand": "On demand", "manual": "Trigger", "valve": "Cylinder valve", "fitting": "Fitting"}


def product(p, full=True):
    pid, name, text, control, high, mats, _ = p
    tags = [CONTROL[control]] + (["High-pressure option"] if high else []) + [m.title() for m in mats]
    actions = f'<div class="row"><button class="btn small" type="button" data-add="{pid}">Add to enquiry</button><button class="more" type="button" data-spec="{pid}">Specification ›</button></div>'
    return (f'<article class="product reveal" data-control="{control}" data-high="{int(high)}" data-mats="{" ".join(mats)}"><div class="shot">{img("cut-" + pid, name)}</div>'
            f'<div class="body"><h3>{name}</h3><p>{text}</p><div class="tags">{"".join(f"<span>{t}</span>" for t in tags)}</div>{actions}</div></article>')


specs = '<dialog id="spec"><div class="in"><button class="close" type="button" data-close aria-label="Close">×</button><div data-body></div></div></dialog>' + "".join(
    f'<template id="t-{p[0]}"><h2>{p[1]}</h2><p style="margin-top:.6rem">{p[2]}</p><dl>' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in p[6]) +
    f'</dl><button class="btn" type="button" data-add="{p[0]}">Add to enquiry</button></template>' for p in PRODUCTS)

APPS = [("lab", "Laboratory and analytical"), ("detection", "Gas detection and calibration"), ("o2h2", "Hydrogen, oxygen and helium"), ("systems", "Engineered distribution"),
        ("oilgas", "Oil and gas field monitoring"), ("marine", "Marine monitoring"), ("environment", "Environmental and emissions"), ("compliance", "Industrial safety and compliance")]
STEPS = [("Consult", "We learn your gases, pressures, flows and site."), ("Design", "CAD layouts and equipment drawings before anything is built."), ("Manufacture", "Panels, manifolds, ovens and specialist equipment."),
         ("Install", "Installation and commissioning, including orbital welding."), ("Maintain", "Training, preventative maintenance and written schemes.")]

SERVICES = [("Consultancy", "Project support from initial idea through to completion."), ("Gas mixing and blending", "Binary and multicomponent systems with high accuracy."), ("Gas distribution", "From bulk storage or cylinders to the point of use."),
            ("Equipment supply", "Regulators, manifolds, hoses, valves and components."), ("Oxygen, hydrogen and helium", "Specialist handling of gaseous and liquid gases."), ("Cylinder preparation", "Ovens, scrubbers, rolling machines and related systems."),
            ("Written schemes", "Written schemes of examination in line with current legislation."), ("Maintenance", "Evaluation and preventative schedules to reduce downtime."), ("Laboratory installations", "Orbital welded, mechanical and brazed pipework."),
            ("Gas detection", "Cylinder stores, distribution areas and workplace safety."), ("Cylinder disposal", "Identification, removal and disposal of redundant cylinders."), ("Gas purification", "Systems tailored to your gas quality requirements.")]
# biểu tượng cho 12 dịch vụ, cùng thứ tự với SERVICES
SVC_ICONS = ['<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>', '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3M8 15h8"/>',
             '<circle cx="5" cy="12" r="2.5"/><circle cx="19" cy="5" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M7.5 12H12M12 5v14M12 5h4.5M12 19h4.5"/>', '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9"/>',
             '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.500 6-11 6-11z"/><path d="M9 14a3 3 0 0 0 3 3"/>', '<path d="M9 8a3 3 0 0 1 6 0v11a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2zM10 5V3h4v2M9 12h6"/>',
             '<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h5"/>', '<path d="M14.5 6a4.5 4.5 0 0 0-6 5.700L3 17.200 6.800 21l5.500-5.500A4.5 4.5 0 0 0 18 9.500L15 12l-3-3z"/>',
             '<path d="M3 21h18M5 21V4h6v17M19 21V10h-8M8 8h0M8 12h0M8 16h0M15 14h0M15 17h0"/>', '<circle cx="12" cy="12" r="2"/><path d="M8 16a5.500 5.500 0 0 1 0-8M16 8a5.500 5.500 0 0 1 0 8M5 19a10 10 0 0 1 0-14M19 5a10 10 0 0 1 0 14"/>',
             '<path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14M10 11v6M14 11v6"/>', '<path d="M3 4h18l-7 8v7l-4 2v-9z"/>']
# ảnh nền cho từng dịch vụ, cùng thứ tự
SVC_PHOTOS = ["d-drawings", "g-panel1", "hero", "g-connectors", "c-tank", "g-oven", "a-compliance", "a-lab", "g-labroom", "a-detection", "g-manifold2", "pipes"]
services = "".join(f'<details name="svc"{" open" if n == 0 else ""}><summary>{t}</summary><div>{img(p)}<svg viewBox="0 0 24 24" aria-hidden="true">{i}</svg><h3>{t}</h3><p>{d}</p><a class="btn lime" href="contact.html">Talk to an engineer</a></div></details>' for n, (i, (t, d), p) in enumerate(zip(SVC_ICONS, SERVICES, SVC_PHOTOS)))

# Trang chủ
USES = {"lab": "Analytical instruments and bench supply", "detection": "Bump testing and detector calibration", "o2h2": "Gaseous and liquid gas handling", "systems": "Cylinder or bulk to point of use",
        "oilgas": "Field instruments and sampling", "marine": "Portable analysers and detectors", "environment": "Emissions and continuous sampling", "compliance": "Written schemes and safety systems"}
ICONS = ['<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>', '<path d="M4 20l4-1L19 8l-3-3L5 16z"/><path d="M14 7l3 3M13 20h8"/>',
         '<circle cx="12" cy="12" r="3.5"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>',
         '<path d="M14.5 6a4.5 4.5 0 0 0-6 5.7L3 17.2 6.8 21l5.5-5.5A4.5 4.5 0 0 0 18 9.5L15 12l-3-3z"/>', '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.500-1-8-4-8-9V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>']
apps = "".join(f'<a class="app reveal" href="contact.html"><span class="pic">{img("a-" + k, t)}</span><span class="txt"><b>{t}</b><small>{USES[k]}</small></span></a>' for k, t in APPS)
flow = "".join(f'<li class="reveal"><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg></span><h3><i>0{n + 1}</i>{t}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(STEPS))
FACTS = [('<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>', "45+ years", "of gas industry experience"),
         ('<path d="M4 16a8 8 0 1 1 16 0"/><path d="M12 16l4-5M3 20h18"/>', "Up to 300 bar", "high-pressure manifolds"),
         ('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>', "Worldwide", "UK-based project support"),
         ('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>', "Compliance", "BCGA codes, PSSR 2000")]
facts = "".join(f'<div><svg viewBox="0 0 24 24" aria-hidden="true">{i}</svg><p><b>{t}</b><span>{d}</span></p></div>' for i, t, d in FACTS)
# slide 1-12: ảnh công trình Jun gửi ngày 26/12 và một ảnh từ web cũ; slide 13: các sản phẩm
CASES = ["g-labroom", "g-manifold2", "j-hall", "g-manifold1", "j-cabinets", "g-labbench", "j-machine", "g-panel3", "c-tank", "j-station", "c-unit", "g-panel2"]
NAMES6 = [("fixed", "Fixed flow"), ("dial", "Dial flow"), ("demand", "Demand flow"), ("vari", "Vari-flow"), ("trigger", "Trigger"), ("c10", "C10 valves")]
arrow = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
carousel = ('<div class="carousel" role="region" aria-roledescription="carousel" aria-label="Our work and products"><div class="track">' +
            "".join(f'<a class="slide{" tall" if "640" in img(i).split("height=")[1][:6] else ""}" href="projects.html" style="--bg:url(img/{i}.webp)">{img(i, f"Gas engineering installation {n}", eager=n == 1)}</a>' for n, i in enumerate(CASES, 1)) +
            '<div class="slide range">' + "".join(f'<a href="products.html">{img("cut-" + k, "")}<b>{t}</b></a>' for k, t in NAMES6) + '</div>' +
            f'</div><div class="controls"><button type="button" class="prev" data-prev aria-label="Previous slide">{arrow("M15 5l-7 7 7 7")}</button>'
            f'<button type="button" class="next" data-next aria-label="Next slide">{arrow("M9 5l7 7-7 7")}</button></div></div>')
cats = "".join(f'<a class="cat" href="products.html"><span>{img("cut-" + k, "")}</span><b>{p[1]}</b></a>' for p in PRODUCTS for k in [p[0]])
cats += '<a class="cat ask" href="contact.html"><b>Need something bespoke?</b><small>Ask an engineer ›</small></a>'
page("index.html", "Gaschem | Gas control equipment and engineered gas systems, UK", "Specialist gas regulators, valves and engineered gas systems for industrial, laboratory and calibration applications.",
     f'''<section class="banner"><div class="wrap"><div class="copy"><h1>Gas control equipment you can rely on</h1><p>Regulators, valves and complete engineered gas systems, with design, installation and support from one UK team.</p>
<div class="actions"><a class="btn lime" href="products.html">See products</a><a class="btn line" href="contact.html">Talk to an engineer</a></div></div>
{carousel}</div></section>
<div class="facts"><div class="wrap">{facts}</div></div>
<section class="block"><div class="wrap intro"><div><span class="eyebrow">Gaschem, your source for gas system solutions</span><h2>From a single regulator to a complete gas installation</h2>
<p style="margin-top:1rem">We are a manufacturer and supplier of specialist gas control equipment for industrial, laboratory, calibration and specialty gas applications.</p>
<p>Our work covers consultancy, design, manufacture, installation, commissioning and long-term maintenance.</p><div class="actions"><a class="btn" href="systems.html">Engineering services</a></div></div>{img("g-labbench", "Analytical bench supply")}</div></section>
<section class="block soft"><div class="wrap">{head("", "Products", "Regulators, cylinder valves, connectors and adapters.", '<a class="btn line" href="products.html">View all</a>')}<div class="cats">{cats}</div></div></section>
<section class="block"><div class="wrap">{head("", "Applications we serve")}<div class="appgrid">{apps}</div></div></section>
<section class="block soft"><div class="wrap">{head("", "Engineering services", "", '<a class="btn line" href="systems.html">All services</a>')}<div class="svc">{"".join(f'<a href="systems.html">{t}</a>' for t, _ in SERVICES)}</div></div></section>
<section class="block"><div class="wrap">{head("", "How we work")}<ol class="flow" style="background:none">{flow}</ol></div></section>''')

# Sản phẩm với bộ lọc
EQUIP = [("g-connectors", "Connectors, adapters, gaskets and washers (BS/DIN/CGA)"), ("e-roller", "Cylinder roller machines (1–4 cylinders) for multicomponent mixing and safe blending of flammable mixtures"),
         ("g-labbench", "High-pressure manifolds (up to 300 bar), including oxygen-clean builds where required"), ("g-oven", "Manual and PLC-controlled ovens for cylinder and bundle thermal evacuation (moisture reduction)"),
         ("g-pump", "Multi-gas filling and mixing panels for high-accuracy blending (binary and multicomponent)"), ("g-filling", "Non-refillable cylinder filling panels with vertical clamping and protective screens"),
         ("e-clamp", "Cylinder clamp and valve machines (air driven, up to 450 Nm torque) with adjustable pneumatic torque control"), ("e-scales", "Gravimetric mixing scales and weighing solutions for high-standard blending workflows")]
equipment = (f'<section class="block"><div class="wrap">{head("We manufacture", "Specialist equipment")}<div class="equip">' +
             "".join(f'<figure class="reveal">{img(i, t)}<figcaption>{t}</figcaption></figure>' for i, t in EQUIP) + "</div></div></section>")
page("products.html", "Gas valves and regulators | Gaschem", "Filter fixed, dial, demand, vari-flow and trigger regulators, C10 cylinder valves and adapters.",
     phead("Products", "Find the right regulator or valve", "Filter by how you want gas to flow, pressure and material. Add items to your enquiry list and send it in one go.", "g-connectors") +
     '<section class="block soft"><div class="wrap"><div class="filters">'
     '<label>How should gas flow?<select data-f="control"><option value="">Any</option>' + "".join(f'<option value="{k}">{v}</option>' for k, v in CONTROL.items()) + '</select></label>'
     '<label>Pressure<select data-f="high"><option value="">Any</option><option value="1">Needs high-pressure option (about 3000 psig)</option></select></label>'
     '<label>Material<select data-f="mats"><option value="">Any</option><option value="brass">Brass</option><option value="stainless">Stainless steel</option><option value="aluminium">Aluminium</option></select></label>'
     '<button class="btn line small" type="button" data-reset>Reset</button></div><p class="count" role="status" data-shown></p>'
     '<div class="products">' + "".join(product(p) for p in PRODUCTS) + '<a class="ask" href="contact.html"><b>Need something bespoke?</b><span>Tell us your gas, pressure and flow and ask an engineer ›</span></a></div><p data-none hidden class="card">No product matches all of these. <a href="contact.html">Ask an engineer</a> about a bespoke option.</p></div></section>' + equipment + specs)

MAKE = [("g-filling", "Filling and mixing panels", "Multi-gas panels for binary and multicomponent blending, and non-refillable filling panels with protective screens."),
        ("g-manifold1", "High-pressure manifolds", "Up to 300 bar, including oxygen-clean builds where required."),
        ("g-oven", "Cylinder ovens", "Manual and PLC-controlled ovens for cylinder and bundle thermal evacuation."),
        ("g-pump", "Vacuum and purification", "Vacuum and purification integration for sensitive processes."),
        ("g-connectors", "Connectors and seals", "Connectors, adapters, gaskets and washers to BS, DIN and CGA."),
        ("g-panel1", "Control panels", "Point-of-use and distribution panels built to your process.")]
page("systems.html", "Gas systems and engineering services | Gaschem", "Design, manufacture, installation, commissioning and maintenance of engineered gas systems.",
     phead("Systems & Services", "Engineered gas systems, concept to completion", "Design, manufacture, installation, commissioning, compliance support and long-term maintenance.", "g-manifold1") +
     f'<section class="block"><div class="wrap">{head("We manufacture", "Specialist equipment", "Also cylinder roller machines, air-driven clamp and valve machines (up to 450 Nm) and gravimetric mixing scales.")}<div class="tiles">' +
     "".join(f'<article class="tile reveal">{img(i, t)}<div class="in"><h3>{t}</h3><p>{d}</p></div></article>' for i, t, d in MAKE) + "</div></div></section>" +
     f'<section class="block services"><div class="wrap">{head("Services", "Practical, engineering-led delivery")}<div class="svcs">{services}</div></div></section>' +
     f'<section class="block"><div class="wrap split"><div class="reveal"><span class="eyebrow">Design</span><h2>See it before we build it</h2><p style="color:var(--grey);margin-top:1rem">Modern CAD tools give you detailed layouts and equipment drawings, so system compatibility is checked before manufacture.</p>'
     + ticks(["British Compressed Gas Association (BCGA) Codes of Practice, where applicable", "Pressure Equipment Regulations", "Pressure Systems Safety Regulations 2000", "Certification, test records and written schemes where required"]) +
     f'</div><div class="photos reveal">{img("d-cad", "CAD model on screen")}{img("d-drawings", "Engineering drawings")}{img("g-panel2", "Installed gas panels")}</div></div></section>')

WORK = [("g-labroom", "Laboratory gas installation"), ("g-manifold2", "Cylinder manifold"), ("g-oven", "Cylinder preparation oven"), ("g-labbench", "Analytical bench supply"), ("g-filling", "Filling panel"), ("g-manifold1", "Changeover manifold"),
        ("g-panel1", "Distribution panel"), ("j-hall", "Cylinder racks and pipework"), ("j-cabinets", "Gas cylinder cabinets"), ("j-machine", "Specialist equipment"), ("j-station", "Wall-mounted gas panel"), ("g-pump", "Vacuum pump unit"), ("g-manifold3", "High-pressure manifold"), ("g-panel2", "Point-of-use panels"), ("g-panel3", "Control station")]
page("projects.html", "Projects and installations | Gaschem", "Photographs of gas installations, manifolds, panels and specialist equipment.",
     phead("Projects", "Our work, up close", "Installations, manifolds, panels and specialist equipment. Select a photo to enlarge it.", "g-labroom") +
     '<section class="block"><div class="wrap gallery">' + "".join(f'<button type="button" class="reveal" data-zoom="img/{i}.webp">{img(i, t)}<span>{t}</span></button>' for i, t in WORK) +
     '</div></section><dialog id="zoom"><img alt="" src="img/logo.webp"></dialog>')

# Công cụ
page("tools.html", "Gas calculators and unit converters | Gaschem", "Estimate calibration cylinder run time and convert pressure and flow units.",
     phead("Tools", "Quick tools for gas users", "Estimate how long a cylinder will last and convert between common pressure and flow units.", "g-panel2") +
     '''<section class="block soft"><div class="wrap tools">
<div class="calc"><h3>Cylinder run time</h3><div class="two"><label>Cylinder water volume (litres)<input type="number" min="0" step="any" value="1" data-r="v"></label><label>Fill pressure (bar)<input type="number" min="0" step="any" value="100" data-r="p"></label></div>
<label>Flow rate (L/min)<input type="number" min="0" step="any" value="0.5" data-r="q"></label><output data-rout></output><p class="note">A rough ideal-gas estimate for planning. Real content depends on the gas, temperature and residual pressure. Do not use it for safety decisions.</p></div>
<div class="calc"><h3>Pressure converter</h3><div class="two"><label>Value<input type="number" step="any" value="100" data-c="pressure"></label><label>Unit<select data-u="pressure"><option value="100000">bar</option><option value="6894.757">psi</option><option value="1000">kPa</option><option value="1000000">MPa</option></select></label></div><output data-out="pressure"></output></div>
<div class="calc"><h3>Flow converter</h3><div class="two"><label>Value<input type="number" step="any" value="1" data-c="flow"></label><label>Unit<select data-u="flow"><option value="1">L/min</option><option value="16.6667">m³/h</option><option value="0.471947">ft³/h</option><option value="0.001">mL/min</option></select></label></div><output data-out="flow"></output></div>
</div></section>''')

# Liên hệ: chưa có máy chủ nhận form nên mở email soạn sẵn
page("contact.html", "Contact and quote requests | Gaschem", "Send your enquiry list, request a quote or talk to an engineer.",
     phead("Contact", "Request a quote or talk to an engineer", "Tell us about your gases, pressures and application.", "g-manifold3") +
     f'''<section class="block soft"><div class="wrap contact"><div class="reach"><h2>Contact us</h2><ul>
<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg><b>Phone</b><a href="tel:{TEL}">{PHONE}</a><span>Christopher Prince</span></li>
<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3zM3 7l9 7 9-7"/></svg><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg><b>Address</b><span>{ADDRESS}</span></li></ul></div>
<div class="panel"><h2>Send your enquiry</h2>
<div class="mylist"><h3>Your enquiry list</h3><ul class="picked" data-picked></ul><p class="note" data-empty>Nothing added yet. <a href="products.html">Browse products</a> and press “Add to enquiry”.</p></div>
<form id="f" data-email="{EMAIL}"><label>First name<input name="first" required autocomplete="given-name"></label><label>Last name<input name="last" autocomplete="family-name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label><label>Company<input name="company" autocomplete="organization"></label>
<label>Gas or mixture<input name="gas"></label><label>Required flow or pressure<input name="need"></label><label class="full">Your message<textarea name="message" rows="3" required></textarea></label>
<div class="full"><button class="btn">Prepare my email</button></div></form></div></div></section>''', band=False)

(ROOT / "app.js").write_text("const NAMES = " + json.dumps({p[0]: p[1] for p in PRODUCTS}) + ";\n" + (ROOT / "app.src.js").read_text(encoding="utf-8"), encoding="utf-8")
(ROOT / "engineering.html").unlink(missing_ok=True)
print("ok")
