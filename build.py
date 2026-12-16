#!/usr/bin/env python3
"""Static pre-rendered builder for bryankim.org (V2).
Centered, low-text gamified academic portfolio with strictly gradual 4-level progression
(LV 1 calm paper -> LV 2 sparks & Sort Arcade -> LV 3 interactive dotted ground & Dev Notes -> LV 4 constellation & prestige),
4-Town WASD/tap RPG Connect Finale, pre-rendered semantic HTML, JSON-LD, sitemap.xml, robots.txt, and llms.txt.
"""
import html, json, os, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(ROOT, "data.json"), "r", encoding="utf-8") as f:
    D = json.load(f)

TODAY = datetime.date.today().isoformat()

def esc(s):
    return html.escape(str(s or ""), quote=True)

def write_file(rel, content):
    full = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

def build_jsonld():
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "@id": "https://bryankim.org/#person",
                "name": "Bryan Kim",
                "honorificPrefix": "Dr.",
                "jobTitle": "Assistant Professor of Game Design",
                "description": D["bio"],
                "url": "https://bryankim.org/",
                "email": f"mailto:{D['email']}",
                "image": "https://bryankim.org/bryankim.png",
                "worksFor": {
                    "@type": "CollegeOrUniversity",
                    "name": "Texas A&M University — College of Performance, Visualization & Fine Arts",
                    "url": "https://pvfa.tamu.edu/"
                },
                "memberOf": [
                    {"@type": "ResearchOrganization", "name": "Texas A&M Game Lab", "url": "https://tamu.games/"},
                    {"@type": "Organization", "name": "Institute for Applied Creativity, Texas A&M University", "url": "https://pvfa.tamu.edu/institutes/"}
                ],
                "alumniOf": [
                    {"@type": "CollegeOrUniversity", "name": "Rensselaer Polytechnic Institute", "description": "Ph.D. in Critical Game Design (first Ph.D.-granting program in Critical Game Design in the United States)"},
                    {"@type": "CollegeOrUniversity", "name": "Carnegie Mellon University", "description": "Master of Entertainment Technology (ETC)"},
                    {"@type": "CollegeOrUniversity", "name": "Purdue University", "description": "B.S. in Computer Graphics Technology"}
                ],
                "knowsAbout": [
                    "Game Design",
                    "Game Design and Development",
                    "Serious Games",
                    "Social AI in Games",
                    "Therapeutic Games",
                    "Digital Therapeutics",
                    "Educational Games",
                    "XR Game Research",
                    "Extended Reality",
                    "Embodied Interaction",
                    "Accessible Gaming",
                    "Brain-Computer Interface Games",
                    "Alzheimer's Cognitive Training Games",
                    "AI in Games",
                    "Human-Computer Interaction"
                ],
                "sameAs": [
                    D["links"]["pvfa"],
                    D["links"]["scholar"],
                    D["links"]["linkedin"],
                    D["links"]["lab"],
                    "https://github.com/tamu-game-lab"
                ]
            },
            {
                "@type": "WebSite",
                "@id": "https://bryankim.org/#website",
                "url": "https://bryankim.org/",
                "name": "Bryan Kim — Game Design Professor at Texas A&M University",
                "author": {"@id": "https://bryankim.org/#person"}
            },
            {
                "@type": "ItemList",
                "name": "Texas A&M Game Design & Visualization Courses Taught by Dr. Bryan Kim",
                "itemListElement": [
                    {
                        "@type": "Course",
                        "position": i + 1,
                        "courseCode": c["code"],
                        "name": c["title"],
                        "provider": {"@type": "CollegeOrUniversity", "name": "Texas A&M University", "sameAs": "https://www.tamu.edu/"}
                    }
                    for i, c in enumerate(D["courses"])
                ]
            },
            {
                "@type": "ItemList",
                "name": "Selected Publications by Dr. Bryan Kim",
                "itemListElement": [
                    {
                        "@type": "ScholarlyArticle",
                        "position": i + 1,
                        "headline": pub["title"],
                        "author": pub["authors"],
                        "isPartOf": pub["venue"],
                        "datePublished": pub.get("year", "")
                    }
                    for i, pub in enumerate(D["publications"])
                ]
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": f["a"]}
                    }
                    for f in D["faqSchemaOnly"]
                ]
            }
        ]
    }
    return json.dumps(graph, ensure_ascii=False)

def build_prerendered_sections():
    roles_html = "".join(f"<span>{esc(r)}</span>" for r in D["roles"])
    tags_html = "".join(f'<li class="chip">{esc(t)}</li>' for t in D["tags"])
    strip_html = "".join(
        f'<li class="cabinet" data-pid="{esc(p["id"])}" style="--c:{p["color"]}">'
        f'<span class="thumb"><img src="{esc(p["image"])}" alt="{esc(p["title"])}: {esc(p["hook"])}" width="640" height="360" loading="lazy"></span>'
        f'<div class="meta"><h3 class="card-title"><a class="open" href="#projects/{esc(p["id"])}" data-route="projects/{esc(p["id"])}">{esc(p["title"])}</a></h3><p class="hook">{esc(p["hook"])}</p></div></li>'
        for p in D["lab"]["projects"]
    )
    lab_grid_html = "".join(
        f'<li class="cabinet" id="p-{esc(p["id"])}" data-pid="{esc(p["id"])}" style="--c:{p["color"]}">'
        f'<span class="thumb"><img src="{esc(p["image"])}" alt="{esc(p["title"])}: {esc(p["hook"])}" width="640" height="360" loading="lazy"></span>'
        f'<div class="meta"><h3 class="card-title"><button class="open" type="button" aria-expanded="false" aria-controls="drawer">{esc(p["title"])}</button></h3><p class="hook">{esc(p["hook"])}</p></div></li>'
        for p in D["lab"]["projects"]
    )
    early_html = "".join(
        f'<li class="row"><div class="row-static"><strong>{esc(p["title"])}</strong> · <span>{esc(p["org"])}, {esc(p["year"])}</span> — {esc(p["role"])}. {esc(p["description"])}'
        + (' <span class="chips">' + "".join(f'<a class="chip" href="{esc(v["url"])}" target="_blank" rel="noopener">{esc(v["label"])}</a>' for v in p.get("videos", [])) + '</span>' if p.get("videos") else "")
        + '</div></li>'
        for p in D["projects"]
    )
    path_html = "".join(
        f'<li class="{"here" if i==len(D["background"])-1 else ""}"><span class="yr">{esc(s["year"])}</span><b>{esc(s["place"])}</b>'
        + "".join(f'<span class="what">{esc(w)}</span>' for w in (s["what"] if isinstance(s["what"], list) else [s["what"]]))
        + (f'<p class="detail">{esc(s["more"])}</p>' if s.get("more") else "")
        + "</li>"
        for i, s in enumerate(D["background"])
    )
    courses_html = "".join(
        f'<li class="course-pill"><b>{esc(c["code"])}</b><span>{esc(c["title"])}</span></li>'
        for c in D["courses"]
    )
    official_html = "".join(
        f'<a class="chip" href="{esc(l["url"])}" target="_blank" rel="noopener">{esc(l["label"])} &#8599;</a>'
        for l in D["officialLinks"]
    )
    focus_html = "".join(f'<li class="chip">{esc(f)}</li>' for f in D["lab"]["focusAreas"])
    pubs_html = "".join(
        f'<li class="row"><div class="row-static"><span class="chip">{esc(p["venue"])}</span> '
        + (f'<span class="chip award">{esc(p["award"])}</span> ' if p.get("award") else "")
        + f'<strong>{esc(p["title"])}</strong> — <span>{esc(p["authors"])}</span>'
        + (f'<p class="note">{esc(p["plainEnglish"])}</p>' if p.get("plainEnglish") else "")
        + "</div></li>"
        for p in D["publications"]
    )
    awards_html = "".join(f"<li>{esc(a)}</li>" for a in D["awards"])
    return {
        "roles": roles_html, "tags": tags_html, "strip": strip_html, "lab_grid": lab_grid_html,
        "early": early_html, "path": path_html, "courses": courses_html, "official": official_html,
        "focus": focus_html, "pubs": pubs_html, "awards": awards_html
    }

def build_index():
    pre = build_prerendered_sections()
    jsonld = build_jsonld()
    data_blob = json.dumps(D, ensure_ascii=False)
    focuses = ["Game Design & Dev", "Social AI in Games", "Serious & Therapeutic Games", "XR & Embodied Interaction", "Think It Rover / BCI"]
    rpg_focus_html = "".join(
        f'<button type="button" class="rpg-chip" data-rfocus="{esc(f)}" aria-pressed="{"true" if i==0 else "false"}">{esc(f)}</button>'
        for i, f in enumerate(focuses)
    )

    page = f"""<!DOCTYPE html>
<html lang="en" data-level="1">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Bryan Kim — Game Design Professor at Texas A&amp;M University | TAMU Game Lab</title>
<meta name="description" content="Dr. Bryan Kim is a tenure-track Assistant Professor of Game Design at Texas A&amp;M University (PVFA), Director of the Texas A&amp;M Game Lab (tamu.games), and Ph.D. in Critical Game Design from RPI (first U.S. program). Serious games, social AI in games, digital therapeutics, embodied XR, and accessible BCI gaming.">
<meta name="keywords" content="Bryan Kim, Texas A&amp;M game design professor, TAMU game design, Texas A&amp;M Game Lab, Critical Game Design PhD, serious games, social AI in games, therapeutic games, digital therapeutics, educational games, XR game research, embodied interaction, accessibility gaming, AI in games, Think It Rover">
<link rel="canonical" href="https://bryankim.org/">
<meta property="og:site_name" content="Dr. Bryan Kim · Texas A&amp;M University">
<meta property="og:title" content="Bryan Kim — Game Design Professor at Texas A&amp;M University | TAMU Game Lab">
<meta property="og:description" content="Tenure-track Assistant Professor of Game Design at Texas A&amp;M University (PVFA) &amp; Director of the Texas A&amp;M Game Lab. Serious games, digital therapeutics, XR, accessible BCI gaming, and AI in games.">
<meta property="og:type" content="profile">
<meta property="og:url" content="https://bryankim.org/">
<meta property="og:image" content="https://bryankim.org/bryankim.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Bryan Kim — Game Design Professor at Texas A&amp;M University">
<meta name="twitter:description" content="Director of the Texas A&amp;M Game Lab. Serious games, digital therapeutics, educational games, XR, accessible BCI gaming, and AI in games.">
<meta name="twitter:image" content="https://bryankim.org/bryankim.png">
<meta name="theme-color" content="#500000">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='10' fill='%23fff' stroke='%23500000' stroke-width='6'/%3E%3C/svg%3E">
<link rel="preload" href="assets/fonts/oswald.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/open-sans.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{jsonld}</script>
<style>
  @font-face{{font-family:"Oswald";src:url("assets/fonts/oswald.woff2") format("woff2");font-weight:200 700;font-display:swap}}
  @font-face{{font-family:"Open Sans";src:url("assets/fonts/open-sans.woff2") format("woff2");font-weight:300 800;font-style:normal;font-display:swap}}

  :root{{
    --accent:#500000;
    --accent-dark:#380000;
    --accent-soft:rgba(80,0,0,.055);
    --accent-line:rgba(80,0,0,.22);
    --ink:#1b1a19;
    --body:#363532;
    --mid:#636059;
    --line:#dad6cb;
    --line-strong:#c2bdb0;
    --limestone:#e6e2d6;
    --wash:#f4f1ea;
    --paper:#ffffff;
    --gold:#f2b21c;
    --amber:#ffa826;
    --mast-h:58px;
    --hud-h:46px;
    --shadow-sm:0 2px 8px rgba(27,26,25,.05),0 1px 2px rgba(27,26,25,.04);
    --shadow-md:0 14px 32px rgba(27,26,25,.1),0 2px 6px rgba(27,26,25,.05);
    --ease-out:cubic-bezier(0.23,1,0.32,1);
    --ease-pop:cubic-bezier(0.34,1.56,0.64,1);
    --display:"Oswald","Arial Narrow",Arial,sans-serif;
    --text:"Open Sans","Helvetica Neue",Helvetica,Arial,sans-serif;
    color-scheme:light;
  }}
  *,*::before,*::after{{box-sizing:border-box}}
  html{{-webkit-text-size-adjust:100%;overflow-x:clip}}
  /* Strictly gradual paper background: LV 1 & LV 2 = calm white paper; LV 3 & LV 4 = interactive dotted canvas */
  body{{
    margin:0;min-height:100vh;display:flex;flex-direction:column;
    background-color:var(--paper);
    background-image:none;
    color:var(--body);font-family:var(--text);font-size:1rem;line-height:1.65;
    transition:background-color 300ms ease;
  }}
  html[data-level="3"] body{{
    background-image:radial-gradient(circle,rgba(27,26,25,.13) 1.1px,transparent 1.6px);
    background-size:32px 32px;
  }}
  html[data-level="4"] body{{
    background-image:radial-gradient(circle,rgba(80,0,0,.2) 1.25px,transparent 1.8px);
    background-size:32px 32px;
  }}
  main{{flex:1 0 auto;position:relative;z-index:2}}
  body::before{{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top, 0px);z-index:52;background:var(--paper)}}
  h1,h2,h3,p,ul,ol,dl,dd{{margin:0}}
  ul,ol{{padding:0;list-style:none}}
  img{{max-width:100%;height:auto}}
  a{{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:.24em}}
  ::selection{{background:var(--accent);color:#fff}}
  :focus-visible{{outline:2px solid var(--accent);outline-offset:3px}}
  button{{font:inherit;color:inherit}}
  [hidden]{{display:none!important}}
  .wrap{{max-width:1248px;margin-inline:auto;padding-left:max(24px, env(safe-area-inset-left, 0px));padding-right:max(24px, env(safe-area-inset-right, 0px))}}
  .vh{{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap;border:0}}
  .skip{{position:absolute;left:-9999px;top:0}}
  .skip:focus{{left:12px;top:12px;z-index:99;background:var(--paper);color:var(--accent);padding:10px 16px;border:2px solid var(--accent);font-weight:700;text-decoration:none}}

  /* ---------- masthead ---------- */
  .masthead{{
    position:sticky;top:env(safe-area-inset-top, 0px);z-index:51;
    background:rgba(255,255,255,.93);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);
    border-bottom:1px solid var(--line);
  }}
  .mast-inner{{display:flex;justify-content:space-between;align-items:center;gap:6px 24px;flex-wrap:wrap;padding-block:5px}}
  .lockup{{padding-block:7px;font-family:var(--display);font-weight:600;font-size:1.2rem;letter-spacing:.06em;text-transform:uppercase;color:var(--ink);text-decoration:none;line-height:1.15}}
  .nav{{display:flex;flex-wrap:wrap;gap:0 22px}}
  .nav a{{
    position:relative;display:flex;align-items:center;gap:5px;padding:9px 2px 6px;
    font-family:var(--display);font-weight:500;font-size:.9375rem;letter-spacing:.08em;text-transform:uppercase;
    color:var(--body);text-decoration:none;border-bottom:3px solid transparent;
    transition:color 150ms ease,border-color 150ms ease;
  }}
  @media (hover:hover) and (pointer:fine){{.nav a:hover{{color:var(--accent)}}}}
  .nav a[aria-current="page"]{{color:var(--accent);border-bottom-color:var(--accent)}}
  .nav a.fresh::after{{content:"";position:absolute;top:7px;right:-9px;width:7px;height:7px;border-radius:50%;background:var(--accent)}}
  .nav a .lock{{display:none}}
  .nav a.locked{{color:var(--mid)}}
  .nav a.locked .lock{{display:block}}
  .nav a.locked::before{{content:attr(data-need);position:absolute;z-index:2;left:50%;top:calc(100% + 6px);padding:3px 9px;border-radius:4px;background:var(--ink);color:#fff;font-size:.75rem;letter-spacing:.08em;white-space:nowrap;opacity:0;transform:translate(-50%,-4px);transition:opacity 150ms ease,transform 150ms var(--ease-out);pointer-events:none}}
  .nav a.locked.nudge::before{{opacity:1;transform:translate(-50%,0)}}

  /* ---------- slim HUD ---------- */
  .hud{{
    position:sticky;top:calc(var(--mast-h) + env(safe-area-inset-top, 0px));z-index:50;
    padding:6px 0;background:rgba(244,241,234,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);
    border-bottom:1px solid var(--line);
  }}
  .hud-in{{display:flex;align-items:center;gap:14px}}
  .xp{{flex:1;min-width:0;display:flex;align-items:center}}
  .lv{{
    appearance:none;position:relative;z-index:1;flex:none;display:inline-flex;align-items:center;gap:5px;
    height:32px;padding:0 13px;border:0;border-radius:16px;background:var(--accent);color:#fff;
    font-family:var(--display);line-height:1;cursor:pointer;
    transition:background-color 150ms ease,transform 160ms var(--ease-out);
  }}
  .lv:active{{transform:scale(.96)}}
  @media (hover:hover) and (pointer:fine){{.lv:hover{{background:var(--accent-dark)}}}}
  .lv small{{font-size:.6875rem;font-weight:500;letter-spacing:.12em}}
  .lv b{{font-size:1.125rem;font-weight:600}}
  .bar{{position:relative;flex:1;min-width:36px;height:9px;margin:0 -6px;background:#cfcabe;box-shadow:inset 0 1px 0 rgba(0,0,0,.1);overflow:hidden}}
  .bar-fill{{position:absolute;inset:0;background:linear-gradient(90deg,var(--accent),#8b1212);transform-origin:0 50%;transform:scaleX(0);transition:transform 320ms var(--ease-out)}}
  html[data-level="4"] .bar-fill{{background:linear-gradient(90deg,var(--accent),var(--gold))}}
  .next{{position:relative;z-index:1;flex:none;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--paper);border:3px solid var(--ink);font-family:var(--display);font-weight:600;font-size:.78rem;line-height:1;color:var(--ink)}}
  .next.max{{border-color:var(--gold);background:var(--accent);color:var(--gold)}}
  .xp-n{{flex:none;font-size:.8125rem;color:var(--mid);white-space:nowrap}}
  .xp-n b{{display:inline-block;min-width:2ch;font-family:var(--display);font-weight:600;font-size:1.125rem;color:var(--ink);text-align:right;font-variant-numeric:tabular-nums}}
  .picks-n{{flex:none;display:inline-flex;align-items:center;gap:6px;font-family:var(--display);font-weight:600;font-size:.875rem;letter-spacing:.02em;color:var(--ink);font-variant-numeric:tabular-nums}}
  .picks-n i{{flex:none;width:12px;height:12px;transform:rotate(45deg);border:2.5px solid var(--accent);background:var(--gold);border-radius:2px}}
  .picks-n.full{{color:var(--accent)}}
  .snd{{appearance:none;flex:none;display:grid;place-items:center;width:32px;height:32px;margin-right:-4px;padding:0;border:0;border-radius:50%;background:none;color:var(--mid);cursor:pointer;transition:color 150ms,background-color 150ms}}
  .snd[aria-pressed="true"]{{color:var(--accent)}}
  .snd[aria-pressed="true"] .snd-off,.snd[aria-pressed="false"] .snd-on{{display:none}}
  @media (hover:hover) and (pointer:fine){{.snd:hover{{background:rgba(0,0,0,.06);color:var(--ink)}}}}

  /* ---------- shared centered pieces ---------- */
  .page{{display:none;padding-bottom:84px}}
  .page.active{{display:block}}
  .page-head{{text-align:center;padding-block:42px 30px}}
  h1,.page-title{{font-family:var(--display);font-weight:600;color:var(--ink);letter-spacing:.01em;text-transform:uppercase;line-height:1.04;text-wrap:balance}}
  .page-title{{font-size:clamp(2rem,5.4vw,3.3rem)}}
  .page-title:focus{{outline:none}}
  .kicker{{display:block;font-family:var(--display);font-weight:600;font-size:.8125rem;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:8px}}
  .rule{{width:56px;height:4px;background:var(--accent);margin:16px auto 0;border-radius:2px}}
  .tag{{margin:14px auto 0;max-width:60ch;font-size:clamp(1rem,2vw,1.08rem);line-height:1.58;text-wrap:balance}}
  .btn{{
    appearance:none;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:11px 24px;border:0;border-radius:4px;cursor:pointer;
    background:var(--accent);color:#fff;text-decoration:none;white-space:nowrap;
    font-family:var(--display);font-weight:600;font-size:.96875rem;letter-spacing:.08em;text-transform:uppercase;
    transition:background-color 150ms ease,transform 160ms var(--ease-out),box-shadow 160ms ease;
  }}
  .btn:active{{transform:scale(.97)}}
  @media (hover:hover) and (pointer:fine){{.btn:hover{{background:var(--accent-dark);box-shadow:0 8px 20px rgba(80,0,0,.22)}}}}
  .btn-ghost{{background:var(--paper);color:var(--ink);border:1px solid var(--line-strong)}}
  @media (hover:hover) and (pointer:fine){{.btn-ghost:hover{{border-color:var(--accent);color:var(--accent);background:var(--wash);box-shadow:none}}}}
  .link-quiet{{appearance:none;display:inline-block;padding:8px 6px;border:0;background:none;cursor:pointer;font-weight:600;color:var(--accent);text-decoration:underline;text-decoration-color:var(--accent-line);text-underline-offset:.3em;transition:text-decoration-color 150ms ease}}
  @media (hover:hover) and (pointer:fine){{.link-quiet:hover{{text-decoration-color:var(--accent)}}}}
  .copy{{appearance:none;cursor:pointer;padding:9px 16px;min-height:42px;border:1px solid var(--line-strong);border-radius:4px;background:var(--paper);font-size:.86rem;font-weight:700;color:var(--ink);white-space:nowrap;transition:border-color 150ms,color 150ms}}
  @media (hover:hover) and (pointer:fine){{.copy:hover{{border-color:var(--accent);color:var(--accent)}}}}
  .section-h{{
    font-family:var(--display);font-weight:600;font-size:1.5rem;color:var(--accent);
    letter-spacing:.06em;text-transform:uppercase;line-height:1.25;text-align:center;
    scroll-margin-top:calc(var(--mast-h) + var(--hud-h) + 28px);
  }}
  .count{{display:inline-block;margin-left:10px;font-family:var(--display);font-size:1rem;font-weight:500;letter-spacing:.06em;color:var(--mid);font-variant-numeric:tabular-nums}}
  .count.full{{color:var(--accent);font-weight:600}}
  .pubs-top{{display:flex;justify-content:center;align-items:center;gap:8px;min-height:36px;margin-top:8px}}
  .pubs-top .count{{margin-left:0}}
  .block{{margin-top:64px}}
  .chips{{display:flex;flex-wrap:wrap;align-items:center;gap:7px}}
  .chips.center{{justify-content:center}}
  .chip{{display:inline-flex;align-items:center;padding:5px 11px;border:1px solid var(--line);border-radius:4px;font-size:.8125rem;font-weight:600;line-height:1.35;color:var(--mid);text-decoration:none;background:var(--paper)}}
  a.chip{{position:relative;z-index:2;min-height:32px;transition:color 150ms ease,border-color 150ms ease}}
  @media (hover:hover) and (pointer:fine){{a.chip:hover{{color:var(--accent);border-color:var(--accent)}}}}
  .center{{text-align:center}}

  /* ---------- 14 deliberate collectible secrets ---------- */
  .pick{{
    appearance:none;position:relative;display:inline-grid;place-items:center;width:36px;height:36px;
    padding:0;border:0;border-radius:50%;background:none;color:var(--c,var(--gold));cursor:pointer;
    vertical-align:middle;touch-action:manipulation;-webkit-tap-highlight-color:transparent;
  }}
  .section-h .pick,.pubs-top .pick,.lab .pick{{margin-block:-8px;margin-left:6px}}
  .pick i{{
    display:block;width:15px;height:15px;transform:rotate(45deg);border-radius:3px;
    border:3px solid var(--accent);background:currentColor;
    box-shadow:0 2px 8px rgba(80,0,0,.22);
    transition:transform 180ms var(--ease-pop);
  }}
  .pick::after{{content:"";position:absolute;left:50%;top:50%;width:18px;height:18px;margin:-9px;border-radius:4px;border:2px solid currentColor;transform:rotate(45deg);opacity:0}}
  @media (hover:hover) and (pointer:fine){{.pick:hover i{{transform:rotate(45deg) scale(1.24)}}}}
  .pick:active i{{transform:rotate(45deg) scale(.88)}}
  .fly{{position:fixed;z-index:96;width:14px;height:14px;border-radius:3px;transform:rotate(45deg);pointer-events:none}}

  /* ---------- HOME HERO ---------- */
  .hero{{text-align:center;padding-block:36px 0}}
  .avatar{{
    position:relative;width:clamp(180px,20vw,222px);aspect-ratio:1 / 1;margin:4px auto 22px;
    transform:perspective(760px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));
    transition:transform 220ms var(--ease-out);
  }}
  .portrait{{
    position:absolute;inset:9.5%;border-radius:50%;background:var(--limestone);overflow:hidden;cursor:pointer;
    box-shadow:0 12px 28px rgba(27,26,25,.14);-webkit-tap-highlight-color:transparent;
  }}
  .portrait img{{display:block;width:100%;height:100%;object-fit:cover}}
  .ring{{position:absolute;inset:0;width:100%;height:100%;transform:rotate(-90deg);pointer-events:none}}
  .ring-t{{fill:none;stroke:var(--line-strong);stroke-width:2.5}}
  .ring-f{{fill:none;stroke:var(--accent);stroke-width:6.5;stroke-linecap:round;stroke-dasharray:355;stroke-dashoffset:355;transition:stroke-dashoffset 420ms var(--ease-out),stroke 300ms ease}}
  html[data-level="4"] .ring-f{{stroke:var(--gold);filter:drop-shadow(0 0 6px rgba(242,178,28,.55))}}
  .avatar .pick{{position:absolute;right:-6px;top:4px}}
  .hero h1{{font-size:clamp(2.5rem,6.8vw,4.1rem)}}
  .hero .tag span{{display:block}}
  .hero .tag span:last-child{{font-size:.95rem;color:var(--mid);margin-top:2px}}
  .cred-line{{margin:12px auto 0;max-width:58ch;font-size:.88rem;color:var(--mid);font-weight:600}}
  .hero .chips{{margin-top:16px}}
  .cta-row{{margin-top:22px;display:flex;gap:8px 14px;justify-content:center;align-items:center;flex-wrap:wrap}}

  .strip-head{{position:relative;margin-top:60px}}
  .strip-nav{{display:none;position:absolute;right:max(24px, env(safe-area-inset-right, 0px));bottom:-4px;gap:8px}}
  @media (hover:hover) and (pointer:fine){{.strip-nav{{display:flex}}}}
  .strip-nav button{{appearance:none;display:grid;place-items:center;width:38px;height:38px;padding:0;border:1px solid var(--line-strong);border-radius:50%;background:var(--paper);color:var(--ink);cursor:pointer;box-shadow:var(--shadow-sm);transition:border-color 150ms,color 150ms,opacity 150ms}}
  .strip-nav button:disabled{{opacity:.35;cursor:default}}
  @media (hover:hover) and (pointer:fine){{.strip-nav button:not(:disabled):hover{{border-color:var(--accent);color:var(--accent)}}}}
  .strip{{--pad:max(24px, env(safe-area-inset-left, 0px), calc((100% - 1200px) / 2));display:flex;gap:20px;margin-top:22px;padding:8px var(--pad) 16px;scroll-padding-inline:var(--pad);overflow-x:auto;scroll-snap-type:x proximity;overscroll-behavior-x:contain;scrollbar-width:thin;scrollbar-color:var(--limestone) transparent}}
  .strip > .cabinet{{flex:0 0 min(304px,76vw);scroll-snap-align:start}}

  /* ---------- PROJECT CARDS WITH SPECULAR TILT ---------- */
  .thumb{{position:relative;display:block;aspect-ratio:16 / 9;background:var(--wash);overflow:hidden}}
  .thumb img{{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}}
  .thumb video{{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 220ms var(--ease-out)}}
  .thumb video.ready{{opacity:1}}
  .thumb::after{{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:var(--c,var(--accent));z-index:2}}
  .grid{{display:flex;flex-wrap:wrap;justify-content:center;gap:22px;margin-top:26px}}
  .grid > .cabinet{{flex:0 0 calc((100% - 66px) / 4);min-width:0;scroll-margin-top:calc(var(--mast-h) + var(--hud-h) + 64px)}}
  .cabinet{{
    position:relative;display:flex;flex-direction:column;background:var(--paper);
    border:1px solid var(--line);border-radius:8px;overflow:hidden;box-shadow:var(--shadow-sm);
    transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));
    transition:border-color 180ms ease,transform 220ms var(--ease-out),box-shadow 220ms var(--ease-out);
  }}
  .cabinet::after{{
    content:"";position:absolute;inset:0;pointer-events:none;z-index:3;opacity:0;
    background:radial-gradient(circle 220px at var(--mx,50%) var(--my,50%),rgba(255,255,255,.32),transparent 70%);
    transition:opacity 200ms ease;
  }}
  .cabinet .thumb{{border-bottom:1px solid var(--line)}}
  @media (hover:hover) and (pointer:fine){{
    .cabinet:hover{{border-color:var(--c,var(--accent));box-shadow:var(--shadow-md);transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg)) translateY(-4px)}}
    .cabinet:hover::after{{opacity:1}}
  }}
  .cabinet:active{{transform:perspective(900px) scale(.985)}}
  .cabinet.is-open{{border-color:var(--ink);box-shadow:var(--shadow-md)}}
  .cabinet.is-new .thumb::before{{content:"NEW";position:absolute;z-index:2;top:12px;right:10px;padding:2px 7px;border-radius:3px;background:var(--accent);color:#fff;font-family:var(--display);font-size:.6875rem;font-weight:600;letter-spacing:.1em;box-shadow:0 2px 6px rgba(0,0,0,.22)}}
  .meta{{display:flex;flex-direction:column;gap:6px;padding:15px 17px 17px}}
  .card-title{{font-family:var(--display);font-weight:600;font-size:1.125rem;line-height:1.2;letter-spacing:.03em;text-transform:uppercase;color:var(--ink);text-wrap:balance}}
  .open{{appearance:none;border:0;background:none;padding:0;margin:0;cursor:pointer;font:inherit;letter-spacing:inherit;text-transform:inherit;color:inherit;text-align:left;text-decoration:none}}
  .open::after{{content:"";position:absolute;inset:0;z-index:1}}
  .hook{{color:var(--mid);font-size:.91rem;line-height:1.48;text-wrap:pretty}}

  /* ---------- EXPANDABLE PROJECT DRAWER ---------- */
  .drawer{{
    position:relative;flex:0 0 100%;min-width:0;display:grid;grid-template-columns:minmax(0,48fr) minmax(0,52fr);
    gap:10px 28px;align-items:start;margin-top:-6px;padding:22px;
    border:1.5px solid var(--ink);border-radius:10px;background:var(--paper);box-shadow:var(--shadow-md);
    scroll-margin-top:calc(var(--mast-h) + var(--hud-h) + 24px);
  }}
  .drawer:focus{{outline:none}}
  .drawer::before{{content:"";position:absolute;top:-7px;left:var(--caret,50%);width:12px;height:12px;margin-left:-6px;background:var(--paper);border:solid var(--ink);border-width:1.5px 0 0 1.5px;transform:rotate(45deg)}}
  .drawer-screen{{border:1px solid var(--line-strong);border-radius:6px;background:#141210}}
  .drawer-screen iframe{{position:absolute;inset:0;width:100%;height:100%;border:0;z-index:4;background:#141210}}
  .drawer-body{{display:flex;flex-direction:column;align-items:flex-start;gap:9px;min-width:0;padding-right:34px}}
  .drawer-body .card-title{{font-size:1.55rem}}
  .drawer-body .hook{{font-size:1rem;color:var(--accent);font-weight:600}}
  .drawer-blurb{{margin-top:4px;line-height:1.62;text-wrap:pretty}}
  .drawer-extra{{display:flex;flex-direction:column;align-items:flex-start;gap:10px;width:100%;margin-top:4px}}
  .drawer-extra:empty{{display:none}}
  .drawer-actions{{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px}}
  .drawer-close{{appearance:none;position:absolute;top:12px;right:12px;z-index:6;display:grid;place-items:center;width:36px;height:36px;padding:0;border:1px solid var(--line-strong);border-radius:50%;background:rgba(255,255,255,.94);color:var(--ink);box-shadow:0 2px 8px rgba(0,0,0,.16);cursor:pointer;transition:color 150ms,background-color 150ms,border-color 150ms}}
  @media (hover:hover) and (pointer:fine){{.drawer-close:hover{{color:var(--accent);border-color:var(--accent);background:#fff}}}}

  /* Director's Commentary notes (unlocked at Level 3) */
  .note{{
    position:relative;padding:11px 14px 11px 15px;border-radius:6px;
    background:var(--wash);border:1px solid var(--line);border-left:4px solid var(--accent);
    color:var(--body);font-size:.92rem;line-height:1.55;width:100%;
  }}
  .note::before{{content:"DEV NOTE";display:block;font-family:var(--display);font-size:.7rem;font-weight:600;letter-spacing:.12em;color:var(--accent);margin-bottom:3px}}
  .lockchip{{display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border:1px dashed var(--line-strong);border-radius:4px;font-family:var(--display);font-size:.8rem;font-weight:500;letter-spacing:.1em;line-height:1;color:var(--mid);background:var(--paper)}}
  html[data-level="1"] .note,html[data-level="2"] .note,html[data-level="3"] .lockchip,html[data-level="4"] .lockchip{{display:none}}

  /* rows */
  .rows{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 40px;max-width:1020px;margin:24px auto 0;background:rgba(255,255,255,.9);padding:8px 20px;border-radius:10px;border:1px solid var(--line)}}
  .rows.single{{grid-template-columns:minmax(0,1fr);max-width:860px}}
  .row{{border-top:1px solid var(--line)}}
  .row:first-child{{border-top:0}}
  .row-open{{appearance:none;position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:4px;width:100%;padding:13px 38px 13px 2px;border:0;background:none;cursor:pointer;text-align:left}}
  .row-open::after{{content:"";position:absolute;right:4px;top:50%;width:14px;height:14px;margin-top:-7px;color:var(--mid);background:linear-gradient(currentColor,currentColor) 50% 50% / 100% 2px no-repeat,linear-gradient(currentColor,currentColor) 50% 50% / 2px 100% no-repeat}}
  .row.is-open .row-open::after{{background-size:100% 2px,2px 0;color:var(--accent)}}
  .row-title{{font-weight:700;color:var(--ink);line-height:1.4;transition:color 150ms ease}}
  @media (hover:hover) and (pointer:fine){{.row-open:hover .row-title{{color:var(--accent)}}}}
  .row.is-open .row-title{{color:var(--accent)}}
  .row-meta{{font-size:.875rem;color:var(--mid);line-height:1.4}}
  .row .more{{margin:0 2px 16px;display:flex;flex-direction:column;align-items:flex-start;gap:10px;font-size:.93rem}}
  .row > .note{{margin:0 2px 14px}}
  .award{{border-color:var(--accent-line);color:var(--accent);background:var(--accent-soft)}}

  /* ---------- CENTERED ABOUT, TIMELINE, 6-COURSE STRIP ---------- */
  .prose{{max-width:62ch;margin:0 auto;text-align:center;font-size:1.03rem;line-height:1.75;background:rgba(255,255,255,.92);padding:22px 26px;border-radius:10px;border:1px solid var(--line)}}
  .path{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));max-width:1160px;margin:32px auto 0}}
  .path li{{position:relative;padding:38px 10px 0;min-width:0;text-align:center}}
  .path li::before{{content:"";position:absolute;z-index:1;left:50%;top:0;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:var(--paper);border:4px solid var(--ink);transition:background-color .3s ease}}
  .path li:not(:last-child)::after{{content:"";position:absolute;left:50%;width:100%;top:9px;height:4px;background:var(--ink)}}
  .path li.here::before,.path li.is-open::before{{background:var(--accent)}}
  .path .yr{{display:block;font-size:.8125rem;font-weight:600;color:var(--mid)}}
  .path b{{display:block;margin-top:2px;font-weight:700;color:var(--ink);line-height:1.3;text-wrap:balance}}
  .path .what{{display:block;margin-top:4px;font-size:.86rem;line-height:1.4;color:var(--mid);text-wrap:balance}}
  .path-more{{appearance:none;display:inline-flex;align-items:center;gap:6px;margin-top:2px;padding:8px;border:0;background:none;cursor:pointer;font-size:.85rem;font-weight:700;color:var(--accent);text-decoration:underline;text-decoration-color:var(--accent-line);text-underline-offset:.24em}}
  .path .detail{{display:none;margin-top:8px;font-size:.875rem;line-height:1.5;color:var(--body)}}
  .path-panel{{max-width:640px;margin:20px auto 0;padding:15px 20px;border:1px solid var(--line-strong);border-top:4px solid var(--accent);border-radius:8px;background:var(--paper);font-size:.94rem;line-height:1.6;text-align:center;box-shadow:var(--shadow-sm)}}

  .course-pills{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;max-width:900px;margin:24px auto 0}}
  .course-pill{{padding:16px 14px;border:1px solid var(--line);border-top:3px solid var(--accent);border-radius:8px;background:rgba(255,255,255,.94);text-align:center;box-shadow:var(--shadow-sm)}}
  .course-pill b{{display:block;font-family:var(--display);font-weight:600;font-size:1rem;letter-spacing:.06em;text-transform:uppercase;color:var(--accent)}}
  .course-pill span{{display:block;margin-top:3px;font-size:.9rem;font-weight:600;color:var(--ink)}}
  .official-row{{margin-top:20px;display:flex;justify-content:center;flex-wrap:wrap;gap:9px}}

  .lab{{max-width:740px;margin-inline:auto;text-align:center;background:rgba(255,255,255,.92);padding:26px 24px;border-radius:10px;border:1px solid var(--line)}}
  .lab > p{{margin-top:12px}}
  .focus{{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:7px;margin-top:14px}}
  .awards{{max-width:800px;margin:20px auto 0;background:rgba(255,255,255,.9);padding:6px 22px;border-radius:10px;border:1px solid var(--line);text-align:center}}
  .awards li{{padding:11px 2px;border-top:1px solid var(--line);color:var(--body);font-size:.94rem}}
  .awards li:first-child{{border-top:0}}
  .after-list{{display:flex;justify-content:center;align-items:center;gap:10px;margin-top:26px}}

  /* ---------- 4-TOWN RPG CONNECT FINALE (UNIFIED IN-VIEWPORT CONSOLE) ---------- */
  .rpg-shell{{max-width:960px;margin-inline:auto;text-align:center}}
  .rpg-frame{{container-type:inline-size;margin-top:8px;border:2px solid var(--ink);border-radius:14px;overflow:hidden;background:#141210;box-shadow:var(--shadow-md);text-align:left}}
  .rpg-hud{{display:flex;justify-content:space-between;align-items:center;gap:8px 14px;flex-wrap:wrap;padding:9px 14px;background:#1b1a19;color:#f5f0e6;border-bottom:1px solid rgba(255,255,255,.12);font-family:var(--display);transition:background-color 240ms ease}}
  .rpg-frame[data-scene="highschool"] .rpg-hud{{background:#7c2d23}}
  .rpg-frame[data-scene="tamu"] .rpg-hud{{background:#500000}}
  .rpg-frame[data-scene="phd"] .rpg-hud{{background:#0b1326;border-bottom-color:rgba(56,189,248,.3)}}
  .rpg-frame[data-scene="collab"] .rpg-hud{{background:#1b1917;border-bottom-color:rgba(245,158,11,.35)}}
  .rpg-hud-left,.rpg-hud-right{{display:flex;align-items:center;gap:8px 10px;flex-wrap:wrap}}
  .rpg-mode-sw{{display:inline-flex;align-items:center;padding:2px;border-radius:5px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16)}}
  .rpg-mode-btn{{appearance:none;padding:4px 10px;border:0;border-radius:3px;cursor:pointer;background:transparent;color:rgba(245,240,230,.72);font-family:var(--display);font-weight:600;font-size:.73rem;letter-spacing:.09em;text-transform:uppercase;transition:background-color 150ms,color 150ms}}
  .rpg-mode-btn:hover{{color:#fff}}
  .rpg-mode-btn[aria-pressed="true"]{{background:#ffffff;color:var(--ink)}}
  .rpg-frame[data-mode="ar"] .rpg-hud{{background:#09111f;border-bottom-color:rgba(56,189,248,.32)}}
  .rpg-frame[data-mode="ar"] .rpg-mode-btn[data-imode="ar"][aria-pressed="true"]{{background:#38bdf8;color:#08101e}}
  .rpg-char-btn{{appearance:none;padding:4px 10px;border:1px solid rgba(255,255,255,.22);border-radius:4px;background:rgba(255,255,255,.07);color:#f5f0e6;cursor:pointer;font-family:var(--display);font-weight:500;font-size:.73rem;letter-spacing:.08em;text-transform:uppercase;transition:background-color 150ms,border-color 150ms}}
  .rpg-char-btn:hover{{background:rgba(255,255,255,.16);border-color:#ffa826;color:#fff}}
  .rpg-cam-stop{{appearance:none;padding:4px 10px;border:1px solid rgba(248,113,113,.55);border-radius:4px;background:rgba(220,38,38,.22);color:#fecaca;cursor:pointer;font-family:var(--display);font-weight:600;font-size:.73rem;letter-spacing:.08em;text-transform:uppercase;transition:background-color 150ms,border-color 150ms}}
  .rpg-cam-stop:hover{{background:rgba(220,38,38,.45);border-color:#f87171;color:#fff}}
  .rpg-loc{{font-size:.82rem;font-weight:600;letter-spacing:.11em;text-transform:uppercase;color:#f5f0e6}}
  .rpg-exit{{appearance:none;padding:4px 12px;border:1px solid rgba(255,255,255,.35);border-radius:999px;background:rgba(255,255,255,.12);color:#fff;cursor:pointer;font-family:var(--display);font-weight:600;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;transition:background-color 150ms,border-color 150ms}}
  .rpg-exit:hover{{background:rgba(255,255,255,.24);border-color:#fff}}
  .rpg-warps{{display:flex;align-items:center;gap:6px;flex-wrap:wrap}}
  .rpg-warp{{appearance:none;display:inline-flex;align-items:center;gap:6px;padding:4px 10px;border:1px solid rgba(255,255,255,.2);border-radius:999px;background:rgba(255,255,255,.07);color:#f5f0e6;cursor:pointer;font-family:var(--display);font-weight:500;font-size:.76rem;letter-spacing:.07em;text-transform:uppercase;transition:background-color 150ms,border-color 150ms}}
  .rpg-warp i{{width:7px;height:7px;border-radius:50%;background:var(--tc,#ffa826);flex:none}}
  .rpg-warp:hover,.rpg-warp.is-visited{{border-color:var(--tc,#ffa826);background:rgba(255,255,255,.16)}}
  .rpg-count{{padding:2px 8px;border-radius:999px;background:rgba(255,255,255,.12);font-size:.75rem;font-weight:600;letter-spacing:.08em;color:#ffa826;font-variant-numeric:tabular-nums}}
  .rpg-viewport{{position:relative;background:#121722}}
  .rpg-canvas{{display:block;width:100%;aspect-ratio:960 / 520;cursor:pointer;touch-action:manipulation}}
  .rpg-canvas:focus{{outline:none}}
  .rpg-ar-gate{{position:absolute;inset:0;z-index:5;display:grid;place-items:center;padding:20px;background:radial-gradient(ellipse 80% 70% at 50% 45%, rgba(12,24,44,.88), rgba(7,11,20,.96));backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}}
  .rpg-ar-card{{max-width:520px;padding:24px 26px 22px;border-radius:8px;text-align:center;background:rgba(13,20,34,.94);color:#f1f5f9;border:1px solid rgba(56,189,248,.34);box-shadow:0 24px 56px rgba(0,0,0,.55)}}
  .rpg-ar-kicker{{display:block;font-family:var(--display);font-weight:600;font-size:.74rem;letter-spacing:.16em;text-transform:uppercase;color:#38bdf8}}
  .rpg-ar-card h3{{margin-top:6px;font-family:var(--display);font-weight:600;font-size:1.45rem;letter-spacing:.04em;text-transform:uppercase;color:#ffffff}}
  .rpg-ar-card p{{margin-top:9px;font-size:.9rem;line-height:1.55;color:#cbd5e1}}
  .rpg-ar-btns{{margin-top:18px;display:flex;justify-content:center;flex-wrap:wrap;gap:10px}}
  .rpg-ar-start{{background:#38bdf8;color:#08101e;border:0;cursor:pointer}}
  .rpg-ar-start:hover{{background:#7dd3fc}}
  .rpg-ar-sim{{color:#e2e8f0;border-color:rgba(255,255,255,.28)}}
  .rpg-ar-sim:hover{{border-color:#38bdf8;color:#fff}}
  .rpg-ar-err{{margin-top:12px;font-size:.82rem;color:#fca5a5}}
  .rpg-sim-bar{{position:absolute;left:16px;right:16px;bottom:14px;z-index:4;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;padding:8px 14px;border-radius:8px;background:rgba(8,16,30,.88);border:1px solid rgba(56,189,248,.35);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}}
  .rpg-sim-grp{{display:flex;align-items:center;gap:6px}}
  .rpg-sim-lbl{{font-family:var(--display);font-size:.73rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#94a3b8}}
  .rpg-sim-btn{{appearance:none;width:28px;height:28px;border-radius:4px;cursor:pointer;border:1px solid rgba(56,189,248,.4);background:rgba(56,189,248,.12);color:#e0f2fe;font-size:.7rem;display:grid;place-items:center;transition:background-color 140ms,border-color 140ms}}
  .rpg-sim-btn:hover{{background:#38bdf8;color:#08101e}}
  .rpg-sim-clap{{appearance:none;padding:7px 18px;border-radius:5px;border:1.5px solid #ffa826;cursor:pointer;background:rgba(255,168,38,.18);color:#ffe8c2;user-select:none;-webkit-user-select:none;touch-action:none;font-family:var(--display);font-weight:700;font-size:.82rem;letter-spacing:.09em;text-transform:uppercase;transition:background-color 140ms,color 140ms,transform 120ms}}
  .rpg-sim-clap:hover{{background:rgba(255,168,38,.32);color:#fff}}
  .rpg-sim-clap.is-holding,.rpg-sim-clap:active{{background:#ffa826;color:#08101e;transform:scale(.97)}}
  .rpg-ar-launch{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:6;width:min(540px, calc(100% - 36px));padding:20px 22px 18px;border-radius:10px;background:rgba(8,15,28,.94);color:#f8fafc;border:1.5px solid var(--tc,#38bdf8);box-shadow:0 24px 64px rgba(0,0,0,.68);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);animation:rpg-pop 240ms var(--ease-out)}}
  @keyframes rpg-pop{{from{{opacity:0;transform:translate(-50%,-46%) scale(.95)}}to{{opacity:1;transform:translate(-50%,-50%) scale(1)}}}}
  .rpg-ar-launch-top{{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}}
  .rpg-ar-launch-kicker{{display:block;font-family:var(--display);font-size:.72rem;font-weight:600;letter-spacing:.15em;text-transform:uppercase;color:var(--tc,#38bdf8)}}
  .rpg-ar-launch-title{{display:block;margin-top:2px;font-family:var(--display);font-size:1.3rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#fff}}
  .rpg-ar-launch-reset{{appearance:none;padding:5px 11px;border-radius:4px;cursor:pointer;flex:none;border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.08);color:#e2e8f0;font-family:var(--display);font-size:.74rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase}}
  .rpg-ar-launch-reset:hover{{border-color:#38bdf8;color:#fff;background:rgba(56,189,248,.18)}}
  .rpg-ar-launch-line{{margin-top:10px;font-size:.9rem;line-height:1.5;color:#cbd5e1}}
  .rpg-ar-launch-links{{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px}}
  .rpg-ar-launch-links a{{display:inline-flex;align-items:center;gap:6px;padding:8px 15px;border-radius:5px;background:var(--tc,#38bdf8);color:#ffffff;text-decoration:none;font-family:var(--display);font-weight:700;font-size:.84rem;letter-spacing:.08em;text-transform:uppercase;transition:filter 140ms,transform 140ms}}
  .rpg-frame[data-scene="phd"] .rpg-ar-launch-links a,.rpg-frame[data-scene="collab"] .rpg-ar-launch-links a{{color:#08101e}}
  .rpg-ar-launch-links a:hover{{filter:brightness(1.12);transform:translateY(-1px)}}
  .rpg-ar-launch-links a.sec{{background:rgba(255,255,255,.1);color:#fff !important;border:1px solid rgba(255,255,255,.28)}}
  .rpg-ar-launch-links a.sec:hover{{border-color:#fff;background:rgba(255,255,255,.18)}}
  .rpg-ar-launch-foot{{margin-top:14px;padding-top:12px;border-top:1px solid rgba(255,255,255,.14);display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}}
  .rpg-ar-launch-subj{{font-family:var(--display);font-size:.76rem;letter-spacing:.05em;color:#94a3b8;word-break:break-word}}
  .rpg-ar-launch-mail{{background:rgba(255,255,255,.14);color:#fff;border:1px solid rgba(255,255,255,.32)}}
  .rpg-ar-launch-mail:hover{{background:#fff;color:#08101e}}
  .rpg-dlg{{position:absolute;left:16px;right:16px;bottom:14px;z-index:4;padding:12px 16px 13px;border-radius:10px;background:rgba(255,253,248,.96);color:var(--ink);border:2px solid var(--tc,var(--accent));box-shadow:0 12px 28px rgba(0,0,0,.24)}}
  .rpg-frame[data-scene="phd"] .rpg-dlg,.rpg-frame[data-scene="collab"] .rpg-dlg,.rpg-frame[data-mode="ar"] .rpg-dlg{{background:rgba(10,16,28,.92);color:#f8fafc;border-color:rgba(56,189,248,.35);border-left:4px solid var(--tc,#38bdf8);box-shadow:0 14px 32px rgba(0,0,0,.55);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}}
  .rpg-dlg-top{{display:flex;justify-content:space-between;align-items:center;gap:8px 14px;flex-wrap:wrap}}
  .rpg-dlg-title{{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}}
  .rpg-dlg-kicker{{font-family:var(--display);font-weight:600;font-size:.74rem;letter-spacing:.13em;text-transform:uppercase;color:var(--tc,var(--accent))}}
  .rpg-dlg-name{{font-family:var(--display);font-weight:600;font-size:1.15rem;letter-spacing:.04em;text-transform:uppercase}}
  .rpg-dlg-tabs{{display:flex;gap:5px}}
  .rpg-tab{{appearance:none;padding:4px 12px;border:1px solid rgba(128,128,128,.35);border-radius:999px;background:transparent;color:inherit;cursor:pointer;opacity:.75;font-family:var(--display);font-weight:600;font-size:.76rem;letter-spacing:.08em;text-transform:uppercase;transition:all 140ms ease}}
  .rpg-tab:hover{{opacity:1;border-color:var(--tc,var(--accent))}}
  .rpg-tab[aria-selected="true"]{{opacity:1;background:var(--tc,var(--accent));border-color:var(--tc,var(--accent));color:#fff}}
  .rpg-frame[data-scene="phd"] .rpg-tab[aria-selected="true"],.rpg-frame[data-scene="collab"] .rpg-tab[aria-selected="true"]{{color:#0b101b}}
  .rpg-dlg-body{{margin-top:9px;padding-top:9px;border-top:1px solid rgba(128,128,128,.22)}}
  .rpg-c-line{{font-size:.9rem;line-height:1.45;opacity:.92}}
  .rpg-c-links{{margin-top:9px;display:flex;flex-wrap:wrap;gap:7px}}
  .rpg-link-pill{{display:inline-flex;align-items:center;padding:4px 11px;border-radius:999px;border:1px solid var(--tc,var(--accent));color:inherit;text-decoration:none;font-size:.8rem;font-weight:700;background:rgba(128,128,128,.08);transition:background-color 140ms,color 140ms}}
  .rpg-link-pill:hover{{background:var(--tc,var(--accent));color:#fff}}
  .rpg-frame[data-scene="phd"] .rpg-link-pill:hover,.rpg-frame[data-scene="collab"] .rpg-link-pill:hover{{color:#0b101b}}
  .rpg-focus{{display:flex;flex-wrap:wrap;gap:6px}}
  .rpg-chip{{appearance:none;padding:5px 12px;border:1px solid rgba(128,128,128,.35);border-radius:999px;background:rgba(128,128,128,.08);color:inherit;font-size:.8rem;font-weight:600;cursor:pointer;transition:all 140ms ease}}
  .rpg-chip:hover{{border-color:var(--tc,var(--accent))}}
  .rpg-chip[aria-pressed="true"]{{background:var(--tc,var(--accent));border-color:var(--tc,var(--accent));color:#fff}}
  .rpg-frame[data-scene="phd"] .rpg-chip[aria-pressed="true"],.rpg-frame[data-scene="collab"] .rpg-chip[aria-pressed="true"]{{color:#0b101b}}
  .rpg-mail-row{{display:flex;justify-content:space-between;align-items:center;gap:10px 14px;flex-wrap:wrap}}
  .rpg-c-subj{{padding:4px 10px;border-radius:4px;background:rgba(128,128,128,.12);font-family:var(--display);font-size:.82rem;letter-spacing:.04em;word-break:break-word}}
  .rpg-actions{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
  .rpg-act-pri{{display:inline-flex;align-items:center;justify-content:center;min-height:36px;padding:6px 16px;border-radius:4px;background:var(--tc,var(--accent));color:#fff;text-decoration:none;white-space:nowrap;font-family:var(--display);font-weight:600;font-size:.84rem;letter-spacing:.08em;text-transform:uppercase}}
  .rpg-frame[data-scene="phd"] .rpg-act-pri,.rpg-frame[data-scene="collab"] .rpg-act-pri{{color:#0b101b}}
  .rpg-act-sec{{appearance:none;min-height:36px;padding:6px 12px;border-radius:4px;cursor:pointer;border:1px solid rgba(128,128,128,.45);background:transparent;color:inherit;white-space:nowrap;font-size:.8rem;font-weight:700}}
  .rpg-act-sec:hover{{border-color:var(--tc,var(--accent))}}
  .rpg-direct{{margin-top:18px;display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:10px 16px;font-size:.88rem;color:var(--mid)}}

  /* ---------- PLAY: SORT ARCADE ---------- */
  .arcade{{--row:44px;--gap:4px;--bar:52px;max-width:860px;margin-inline:auto;scroll-margin:calc(var(--mast-h) + var(--hud-h) + 16px) 0 16px}}
  .arc-top{{display:flex;align-items:center;gap:14px;min-height:34px;font-family:var(--display);color:var(--ink)}}
  .arc-score{{font-size:.9375rem;font-weight:500;letter-spacing:.1em;text-transform:uppercase;color:var(--mid)}}
  .arc-score b{{margin-left:6px;font-size:1.5rem;font-weight:600;color:var(--ink);font-variant-numeric:tabular-nums}}
  .arc-streak{{min-width:3ch;font-size:1.5rem;font-weight:700;color:var(--accent)}}
  .arc-pips{{flex:1;min-width:0;display:flex;justify-content:flex-end;gap:clamp(2px,1vw,5px)}}
  .arc-pips li{{flex:0 1 12px;min-width:0;aspect-ratio:1 / 1;border-radius:50%;border:2px solid #8a8780}}
  .arc-pips li.hit{{border-color:var(--c);background:var(--c)}}
  .arc-pips li.miss{{border-color:var(--ink);background:var(--ink)}}
  .arc-well{{position:relative;margin-top:10px;border:2px solid var(--ink);border-radius:10px;background:var(--wash);overflow:hidden;box-shadow:var(--shadow-md)}}
  .arc-air{{position:relative;height:clamp(185px,29vh,236px);background:repeating-linear-gradient(to bottom,transparent 0 13px,rgba(32,32,32,.06) 13px 14px)}}
  .arc-tile{{position:absolute;z-index:2;left:8px;right:8px;top:8px;display:grid;place-items:center;height:var(--bar);padding:2px 12px;border:2px solid var(--ink);border-radius:6px;background:var(--paper);box-shadow:0 4px 0 var(--ink);font-weight:700;font-size:1.15rem;line-height:1.2;color:var(--ink);text-align:center;will-change:transform}}
  .arc-tile.wrong{{border-color:#b3261e;color:#b3261e;box-shadow:0 4px 0 #b3261e}}
  .arc-over{{position:absolute;z-index:3;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;padding:16px;background:rgba(244,241,234,.96);text-align:center}}
  .arc-cmd{{font-family:var(--display);font-weight:700;font-size:clamp(2.5rem,7vw,4.2rem);line-height:1;letter-spacing:.02em;text-transform:uppercase;color:var(--accent)}}
  .arc-hint{{max-width:44ch;font-size:.9rem;line-height:1.45;color:var(--body)}}
  .arc-best{{font-family:var(--display);font-size:.9rem;font-weight:500;letter-spacing:.1em;text-transform:uppercase;color:var(--mid)}}
  .arc-go{{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:4px 12px;margin-top:4px}}
  .arc-flash{{position:absolute;z-index:4;inset:0;display:grid;place-items:center;font-family:var(--display);font-weight:700;font-size:clamp(3rem,11vw,5.2rem);line-height:1;color:var(--accent);pointer-events:none}}
  .arc-buckets{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:2px dashed rgba(32,32,32,.4)}}
  .arc-well.late .arc-buckets{{border-top-color:#b3261e}}
  .arc-bucket{{appearance:none;position:relative;display:flex;flex-direction:column;min-width:0;margin:0;padding:0;border:0;border-left:1px solid var(--line);border-radius:0;background:none;cursor:pointer;text-align:center;touch-action:manipulation;-webkit-tap-highlight-color:transparent}}
  .arc-bucket:first-child{{border-left:0}}
  .arc-stack{{display:flex;flex-direction:column-reverse;gap:var(--gap);height:calc(var(--row) * 4 + var(--gap) * 3);margin:6px;border-radius:5px;background:repeating-linear-gradient(to top,var(--s) 0 var(--row),transparent var(--row) calc(var(--row) + var(--gap)))}}
  .arc-block{{flex:none;display:grid;place-items:center;height:var(--row);padding:1px 6px 4px;border:2px solid var(--c);border-radius:5px;background:var(--t);box-shadow:inset 0 -4px 0 var(--e);font-weight:700;font-size:.92rem;line-height:1.12;color:var(--ink);overflow:hidden;overflow-wrap:anywhere}}
  .arc-block.ghost{{padding-bottom:1px;border:2px dashed #8a8780;background:repeating-linear-gradient(135deg,transparent 0 6px,rgba(32,32,32,.06) 6px 12px);box-shadow:none;color:var(--body)}}
  .arc-foot{{display:grid;place-items:center;min-height:54px;padding:7px 6px;border-top:6px solid var(--c);background:var(--paper);font-family:var(--display);font-weight:600;font-size:.96rem;letter-spacing:.05em;line-height:1.18;text-transform:uppercase;color:var(--ink);transition:background-color 140ms}}
  .arc-foot .lbl-short{{display:none}}
  @media (hover:hover) and (pointer:fine){{.arc-bucket:hover{{background:rgba(32,32,32,.035)}}.arc-bucket:hover .arc-foot{{background:var(--t)}}}}
  .arc-bucket.hit .arc-foot{{background:var(--e)}}
  .arc-bucket.miss .arc-foot{{background:#f3dedc}}

  /* ---------- FOOTER ---------- */
  .site-footer{{position:relative;z-index:2;border-top:1px solid var(--line);background:rgba(255,255,255,.94);padding-block:14px 20px;font-size:.875rem;color:var(--mid)}}
  .foot{{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:2px 12px}}
  .foot .link-quiet{{color:var(--mid);text-decoration-color:var(--line)}}

  /* ---------- FX CANVASES & FROSTED LEVEL-UP MODAL ---------- */
  .fx{{position:fixed;inset:0;z-index:95;width:100%;height:100%;pointer-events:none}}
  .bg{{position:fixed;inset:0;z-index:1;width:100%;height:100%;pointer-events:none}}
  .pop{{position:absolute;z-index:96;pointer-events:none;font-family:var(--display);font-weight:700;font-size:1.55rem;line-height:1;color:var(--accent);text-shadow:2px 0 0 #fff,-2px 0 0 #fff,0 2px 0 #fff,0 -2px 0 #fff;transform:translate(-50%,-50%)}}

  .lvup-veil{{position:fixed;inset:0;z-index:93;display:grid;place-items:center;padding:20px;background:rgba(18,16,15,.46);backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px)}}
  .lvup-card{{position:relative;width:min(100%, 460px);padding:28px 26px 26px;border-radius:12px;background:linear-gradient(155deg,#241515 0%,#181414 100%);border:2px solid var(--gold);box-shadow:0 24px 60px rgba(0,0,0,.48);text-align:center;color:#fff;display:flex;flex-direction:column;align-items:center;gap:12px}}
  .lvup-kicker{{font-family:var(--display);font-size:.8125rem;letter-spacing:.18em;text-transform:uppercase;color:var(--gold)}}
  .lvup-t{{font-family:var(--display);font-weight:700;font-size:clamp(2.6rem,8vw,4.2rem);line-height:.95;letter-spacing:.03em;text-transform:uppercase;color:#fff}}
  .lvup-u{{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:4px;background:rgba(255,255,255,.12);color:#fff;font-family:var(--display);font-weight:600;font-size:1rem;letter-spacing:.1em;text-transform:uppercase}}
  .lvup-desc{{font-size:.9rem;color:rgba(255,255,255,.82);max-width:34ch;line-height:1.45}}
  .lvup-actions{{display:flex;gap:10px;margin-top:4px}}
  .lvup-go{{appearance:none;padding:10px 20px;border:0;border-radius:4px;background:var(--gold);color:#181414;font-family:var(--display);font-weight:700;font-size:.95rem;letter-spacing:.08em;text-transform:uppercase;cursor:pointer}}
  .lvup-go:hover{{background:#ffc64a}}
  .lvup-dim{{appearance:none;padding:10px 14px;border:1px solid rgba(255,255,255,.28);border-radius:4px;background:transparent;color:#fff;font-family:var(--display);font-size:.85rem;letter-spacing:.08em;text-transform:uppercase;cursor:pointer}}

  .stat-wrap{{position:fixed;inset:0;z-index:80;display:grid;place-items:center;padding:16px;background:rgba(20,18,17,.58);backdrop-filter:blur(4px);overflow:auto}}
  .stat{{position:relative;width:min(100%,440px);padding:28px 26px 24px;border:1.5px solid var(--ink);border-radius:10px;background:var(--paper);text-align:center;box-shadow:var(--shadow-md)}}
  .stat:focus{{outline:none}}
  .stat-t{{font-family:var(--display);font-weight:700;font-size:2.5rem;line-height:1;letter-spacing:.02em;text-transform:uppercase;color:var(--accent)}}
  .stat-xp{{margin-top:6px;font-size:.875rem;color:var(--mid)}}
  .stat-xp b{{font-family:var(--display);font-weight:600;font-size:1.35rem;color:var(--ink)}}
  .stat-list{{margin-top:16px;border-top:1px solid var(--line)}}
  .stat-list div{{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:8px 2px;border-bottom:1px solid var(--line)}}
  .stat-list dt{{font-weight:600;color:var(--body)}}
  .stat-list dd{{font-family:var(--display);font-weight:600;font-size:1.1rem;color:var(--ink);font-variant-numeric:tabular-nums}}
  .stat-list dd.full{{color:var(--accent)}}
  .ladder{{display:flex;justify-content:center;gap:8px;margin-top:16px}}
  .ladder li{{flex:1;display:flex;flex-direction:column;align-items:center;gap:5px;padding:9px 6px;border:1px dashed var(--line-strong);border-radius:6px;font-family:var(--display);line-height:1;color:var(--mid)}}
  .ladder small{{font-size:.72rem;letter-spacing:.12em}}
  .ladder b{{font-size:.86rem;letter-spacing:.04em;text-transform:uppercase}}
  .ladder li.got{{border:1px solid var(--accent);background:var(--accent);color:#fff}}
  .stat-mail{{margin-top:18px;display:flex;flex-direction:column;align-items:center;gap:8px}}

  /* ---------- MOTION ---------- */
  @media (prefers-reduced-motion:no-preference){{
    .pick::after{{animation:ping 2.8s var(--ease-out) var(--d,0s) infinite}}
    @keyframes ping{{0%{{opacity:.7;transform:rotate(45deg) scale(1)}}70%,100%{{opacity:0;transform:rotate(45deg) scale(2.1)}}}}
    .pop{{animation:pop 820ms var(--ease-out) forwards}}
    @keyframes pop{{0%{{opacity:0;transform:translate(-50%,-30%) scale(.7)}}18%{{opacity:1;transform:translate(-50%,-72%) scale(1.2)}}100%{{opacity:0;transform:translate(-50%,-165%) scale(1)}}}}
    .bar.bump{{animation:bump 200ms var(--ease-out)}}
    @keyframes bump{{0%{{transform:scaleY(1)}}40%{{transform:scaleY(1.9)}}100%{{transform:scaleY(1)}}}}
    .lv.flip{{animation:flip 420ms var(--ease-pop)}}
    @keyframes flip{{0%{{transform:rotateX(90deg) scale(1.25)}}100%{{transform:none}}}}
    .next.popped,.picks-n.popped,.count.popped,.arc-streak.popped{{animation:popped 380ms var(--ease-pop)}}
    @keyframes popped{{0%{{transform:scale(1)}}40%{{transform:scale(1.5)}}100%{{transform:scale(1)}}}}
    .avatar.poke .portrait{{animation:poke 320ms var(--ease-pop)}}
    @keyframes poke{{0%{{transform:scale(.92)}}100%{{transform:scale(1)}}}}
    .nav a.nudge,.arc-bucket.miss{{animation:nope 300ms var(--ease-out)}}
    @keyframes nope{{0%,100%{{transform:translateX(0)}}25%{{transform:translateX(-5px)}}60%{{transform:translateX(5px)}}}}
    main.shake{{animation:quake 280ms var(--ease-out)}}
    @keyframes quake{{0%,100%{{transform:none}}20%{{transform:translate(-4px,2px)}}50%{{transform:translate(4px,-2px)}}80%{{transform:translate(-2px,1px)}}}}
    .lvup-card{{animation:card-in 280ms var(--ease-pop) both}}
    @keyframes card-in{{from{{opacity:0;transform:scale(.9) translateY(10px)}}to{{opacity:1;transform:none}}}}
    .drawer.drawer-in{{animation:drawer-in 220ms var(--ease-out) both}}
    @keyframes drawer-in{{from{{opacity:0;transform:translateY(-8px)}}to{{opacity:1;transform:none}}}}
    .arc-block.landed{{transform-origin:50% 100%;animation:squash 260ms var(--ease-pop)}}
    @keyframes squash{{from{{transform:scale(1.08,.66)}}to{{transform:none}}}}
    .arc-block.gone{{animation:row-clear 280ms var(--ease-out) forwards}}
    @keyframes row-clear{{0%{{filter:none}}30%{{filter:brightness(1.6) saturate(1.4);transform:scale(1.05)}}100%{{opacity:0;transform:scale(1.12,.2)}}}}
  }}

  /* ---------- RESPONSIVE ---------- */
  @media (max-width:1040px){{
    .grid > .cabinet{{flex-basis:calc((100% - 22px) / 2)}}
    .course-pills{{grid-template-columns:repeat(2,minmax(0,1fr))}}
    .path{{grid-template-columns:minmax(0,1fr);row-gap:20px;max-width:520px}}
    .path li{{padding:0 0 0 38px;text-align:left}}
    .path li::before{{left:0;margin-left:0}}
    .path li:not(:last-child)::after{{left:9px;top:11px;bottom:-30px;width:4px;height:auto}}
    .path .detail{{display:block}}
    .path-panel{{display:none}}
  }}
  @container (max-width:860px){{
    .rpg-dlg{{position:static;border-radius:0;border-inline:0;border-bottom:0;box-shadow:none;padding:12px 15px 14px}}
  }}
  @media (max-width:760px){{
    .mast-inner{{justify-content:space-between;padding-block:6px 4px;gap:4px 10px}}
    .nav{{width:100%;justify-content:space-between;flex-wrap:nowrap;gap:0 8px;overflow-x:auto;scrollbar-width:none}}
    .nav::-webkit-scrollbar{{display:none}}
    .nav a{{white-space:nowrap;font-size:.8rem;letter-spacing:.04em;padding:6px 1px 5px}}
    .nav a.fresh::after{{right:-6px;width:6px;height:6px}}
    .hud-in{{gap:10px}}
    .rows{{grid-template-columns:minmax(0,1fr)}}
    .drawer{{grid-template-columns:minmax(0,1fr);padding:16px}}
    .page-head{{padding-block:30px 22px}}
    .hero{{padding-top:24px}}
    .block{{margin-top:48px}}
    .rpg-hud{{padding:8px 10px}}
    .rpg-warp{{padding:3px 8px;font-size:.7rem}}
    .arcade{{--row:38px;--bar:46px}}
    .arc-air{{height:clamp(146px,23vh,185px)}}
    .arc-tile{{font-size:1.02rem}}
    .arc-block{{font-size:.74rem;padding-inline:3px}}
    .arc-foot{{min-height:50px;padding:6px 4px;font-size:.82rem}}
  }}
  @media (max-width:540px){{
    .strip-nav{{display:none}}
    .grid > .cabinet{{flex-basis:100%}}
    .course-pills{{grid-template-columns:1fr}}
    .arc-foot .lbl-full{{display:none}}
    .arc-foot .lbl-short{{display:inline}}
    .xp-n small{{display:none}}
  }}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<canvas class="bg" id="bg" aria-hidden="true"></canvas>

<header class="masthead" id="masthead">
  <div class="wrap mast-inner">
    <a class="lockup" href="#home" data-route="home">Bryan Kim</a>
    <nav class="nav" aria-label="Primary">
      <a href="#home" data-route="home" aria-current="page">Home</a>
      <a href="#projects" data-route="projects">Projects</a>
      <a href="#about" data-route="about">About</a>
      <a href="#publications" data-route="publications">Publications</a>
      <a href="#play" data-route="play" id="nav-play" class="locked" data-need="LV 2" aria-disabled="true">Play<svg class="lock" viewBox="0 0 24 24" width="12" height="12" aria-hidden="true"><path d="M7 11V8a5 5 0 0110 0v3" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><rect x="4.5" y="11" width="15" height="10" rx="2" fill="currentColor"/></svg><span class="vh" id="play-need">, opens at level 2</span></a>
      <a href="#contact" data-route="contact">Connect</a>
    </nav>
  </div>
</header>

<div class="hud" id="hud">
  <div class="wrap hud-in">
    <div class="xp" id="xp">
      <button class="lv" id="lv" type="button" aria-haspopup="dialog"><small>LV</small><b id="lv-n">1</b><span class="vh">, progress</span></button>
      <span class="bar" id="bar" role="progressbar" aria-label="XP to next level" aria-valuemin="0" aria-valuemax="60" aria-valuenow="0"><span class="bar-fill" id="bar-fill"></span></span>
      <span class="next" id="next" aria-hidden="true">2</span>
    </div>
    <span class="xp-n"><b id="xp-n">0</b> <small>XP</small></span>
    <span class="picks-n" id="picks-n" role="img" aria-label="Secrets found: 0"><i></i><b id="picks-b">0/14</b></span>
    <button class="snd" id="snd" type="button" aria-pressed="false" aria-label="Toggle sound"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z" fill="currentColor"/><path class="snd-on" d="M15.5 8.5a5 5 0 010 7M18 6a8.5 8.5 0 010 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path class="snd-off" d="M16 9.5l5 5M21 9.5l-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
  </div>
</div>

<main id="main">
  <!-- HOME -->
  <section class="page active" id="page-home" aria-labelledby="t-home">
    <div class="wrap hero">
      <div class="avatar" id="avatar">
        <div class="portrait" id="portrait"><img src="assets/bryan-kim.webp" width="560" height="560" alt="Dr. Bryan Kim, Assistant Professor of Game Design at Texas A&amp;M University" fetchpriority="high"></div>
        <svg class="ring" viewBox="0 0 120 120" aria-hidden="true"><circle class="ring-t" cx="60" cy="60" r="56.5"/><circle class="ring-f" id="ring-f" cx="60" cy="60" r="56.5"/></svg>
      </div>
      <h1 class="page-title" id="t-home" tabindex="-1">Bryan Kim</h1>
      <div class="rule"></div>
      <p class="tag" id="roles">{pre["roles"]}</p>
      <div class="cta-row" id="cta">
        <a class="btn" href="#projects" data-route="projects">Explore 8 Projects</a>
        <a class="btn btn-ghost" href="https://tamu.games/" data-earn="lab">Texas A&amp;M Game Lab &#8599;</a>
        <a class="link-quiet" href="cv.pdf" data-earn="cv">CV (PDF)</a>
        <a class="link-quiet" href="https://scholar.google.com/citations?user=o9k2tG0AAAAJ&amp;hl=en" data-earn="scholar">Scholar</a>
        <a class="link-quiet" href="https://www.linkedin.com/in/bryankimg/" data-earn="linkedin">LinkedIn</a>
      </div>
    </div>
    <div class="wrap strip-head">
      <h2 class="section-h" id="work-h">Selected Game Lab Work</h2>
      <div class="strip-nav" id="strip-nav">
        <button type="button" id="strip-prev" aria-label="Earlier projects"><svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <button type="button" id="strip-next" aria-label="More projects"><svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
      </div>
    </div>
    <ul class="strip" id="strip">{pre["strip"]}</ul>
  </section>

  <!-- PROJECTS -->
  <section class="page" id="page-projects" aria-labelledby="t-projects">
    <div class="wrap page-head">
      <span class="kicker">Playable Research &amp; Production</span>
      <h2 class="page-title" id="t-projects" tabindex="-1">Projects</h2>
      <div class="rule"></div>
    </div>
    <div class="wrap">
      <h3 class="section-h" id="lab-sec-h"><span id="lab-h">Texas A&amp;M Game Lab</span><span class="count" id="c-lab"></span></h3>
      <ul class="grid" id="lab-grid">{pre["lab_grid"]}</ul>
      <h3 class="section-h block" id="early-h">Earlier Work<span class="count" id="c-early"></span></h3>
      <ul class="rows" id="early">{pre["early"]}</ul>
      <p class="after-list" id="after-early"></p>
    </div>
  </section>

  <!-- ABOUT & COURSES -->
  <section class="page" id="page-about" aria-labelledby="t-about">
    <div class="wrap page-head">
      <span class="kicker">Credentials, Path &amp; Courses</span>
      <h2 class="page-title" id="t-about" tabindex="-1">About</h2>
      <div class="rule"></div>
    </div>
    <div class="wrap">
      <p class="prose" id="bio">{esc(D["bio"])}</p>
      <h3 class="section-h block" id="bg-h">Career Path</h3>
      <ol class="path" id="path">{pre["path"]}</ol>
      <p class="path-panel" id="path-panel" role="status" hidden></p>

      <h3 class="section-h block" id="teach-h">TAMU Courses</h3>
      <ul class="course-pills" id="courses">{pre["courses"]}</ul>
      <div class="official-row" aria-label="Official Texas A&amp;M PVFA links">{pre["official"]}</div>

      <div class="lab block">
        <h3 class="section-h" id="lab-name">Texas A&amp;M Game Lab</h3>
        <p id="lab-desc">{esc(D["lab"]["description"])}</p>
        <ul class="focus" id="focus">{pre["focus"]}</ul>
        <p id="lab-go" style="margin-top:20px;display:flex;justify-content:center;gap:12px;flex-wrap:wrap">
          <a class="btn" href="https://tamu.games/" data-earn="lab-btn">Visit tamu.games &#8599;</a>
          <a class="btn btn-ghost" href="#contact" data-route="contact">Walk the 4-Town Map &#8594;</a>
        </p>
      </div>
    </div>
  </section>

  <!-- PUBLICATIONS & AWARDS -->
  <section class="page" id="page-publications" aria-labelledby="t-publications">
    <div class="wrap page-head">
      <span class="kicker">Peer-Reviewed Scholarship</span>
      <h2 class="page-title" id="t-publications" tabindex="-1">Publications</h2>
      <div class="rule"></div>
      <p class="pubs-top" id="pubs-top"><span class="count" id="c-pubs"></span></p>
    </div>
    <div class="wrap">
      <ul class="rows single" id="pubs">{pre["pubs"]}</ul>
      <h3 class="section-h block" id="awards-h">Awards &amp; Honors</h3>
      <ul class="awards" id="awards">{pre["awards"]}</ul>
      <p class="after-list" id="after-awards"><a class="btn" href="cv.pdf" data-earn="cv-btn">Download CV (PDF)</a></p>
    </div>
  </section>

  <!-- PLAY (SORT ARCADE) -->
  <section class="page" id="page-play" aria-labelledby="t-play">
    <div class="wrap page-head">
      <span class="kicker">Level 2 Unlock · Mini-Game</span>
      <h2 class="page-title" id="t-play" tabindex="-1">Sort Arcade</h2>
      <div class="rule"></div>
    </div>
    <div class="wrap">
      <div class="arcade" id="arcade">
        <div class="arc-top">
          <span class="arc-score">Score<b id="arc-score">0</b></span>
          <span class="arc-streak" id="arc-streak" aria-hidden="true"></span>
          <ol class="arc-pips" id="arc-pips" aria-hidden="true"></ol>
        </div>
        <div class="arc-well" id="arc-field" role="group" aria-label="Sort arcade game" tabindex="-1">
          <div class="arc-air" id="arc-air">
            <div class="arc-tile" id="arc-tile" hidden></div>
            <div class="arc-over" id="arc-over">
              <b class="arc-cmd" id="arc-cmd">Sort</b>
              <p class="arc-hint">Tap a bin or press &#8592; &#8595; &#8594;. Stack all 3 bins to clear a row.</p>
              <span class="arc-best" id="arc-best" hidden></span>
              <span class="arc-go"><button class="btn" id="arc-start" type="button">Start</button><button class="link-quiet" id="arc-untimed" type="button">No timer</button></span>
            </div>
          </div>
          <div class="arc-buckets" id="arc-buckets"></div>
        </div>
      </div>
      <p class="after-list" id="after-arcade"></p>
    </div>
  </section>

  <!-- CONNECT: DUAL-MODE RPG & SPATIAL AR FINALE -->
  <section class="page" id="page-contact" aria-labelledby="t-contact">
    <div class="wrap page-head" style="padding-bottom:18px">
      <span class="kicker">Choose Your Interaction Mode · +15 XP per District</span>
      <h2 class="page-title" id="t-contact" tabindex="-1">Choose Your Path</h2>
      <div class="rule"></div>
      <p class="tag">Explore the <strong>RPG</strong> (WASD / tap) or switch to <strong>Spatial AR (Webcam)</strong> to dial your Sector &amp; Interest with both hands.</p>
    </div>
    <div class="wrap">
      <div class="rpg-shell">
        <div class="rpg-frame" id="bk-rpg" data-rpg data-rpg-manual="1" data-rpg-prefix="bryankim.org" data-scene="overworld" data-mode="rpg">
          <div class="rpg-hud">
            <div class="rpg-hud-left">
              <div class="rpg-mode-sw" role="group" aria-label="Interaction mode">
                <button type="button" class="rpg-mode-btn" data-imode="rpg" aria-pressed="true">RPG</button>
                <button type="button" class="rpg-mode-btn" data-imode="ar" aria-pressed="false">Spatial AR (Webcam)</button>
              </div>
              <button type="button" class="rpg-char-btn" title="Switch RPG character">Avatar: Explorer</button>
              <button type="button" class="rpg-exit" hidden>&#8592; Map</button>
              <span class="rpg-loc">OVERWORLD · GAME LAB HUB</span>
            </div>
            <div class="rpg-hud-right">
              <div class="rpg-warps" role="group" aria-label="Enter a town">
                <button type="button" class="rpg-warp" data-warp="highschool" style="--tc:#c94a38"><i></i>High School</button>
                <button type="button" class="rpg-warp" data-warp="tamu" style="--tc:#c43c3c"><i></i>Texas A&amp;M</button>
                <button type="button" class="rpg-warp" data-warp="phd" style="--tc:#38bdf8"><i></i>Ph.D. City</button>
                <button type="button" class="rpg-warp" data-warp="collab" style="--tc:#f59e0b"><i></i>Foundry</button>
              </div>
              <button type="button" class="rpg-cam-stop" hidden>Stop Camera</button>
              <span class="rpg-count" aria-live="polite">0/4</span>
            </div>
          </div>
          <div class="rpg-viewport">
            <canvas class="rpg-canvas" tabindex="0" role="application" aria-label="Interactive Choose Your Path world supporting RPG exploration and Two-Hand Spatial AR webcam tracking"></canvas>
            <div class="rpg-ar-gate" hidden>
              <div class="rpg-ar-card">
                <span class="rpg-ar-kicker">Embodied Interaction · Two-Hand Rhythm Wheel</span>
                <h3>Spatial Hand AR Interface</h3>
                <p>See yourself live in the center. Raise <strong>both hands</strong> (thumb, index &amp; middle) to unlock the rotating <strong>Left Sector</strong> and <strong>Right Interest</strong> wheels. Rotate each hand to choose, then bring both hands together for <strong>3 · 2 · 1</strong> to launch your links. Runs 100% locally in your browser.</p>
                <div class="rpg-ar-btns">
                  <button type="button" class="rpg-act-pri rpg-ar-start">Enable Webcam (2-Hand Tracking)</button>
                  <button type="button" class="rpg-act-sec rpg-ar-sim">Try Interactive Sim (No Camera)</button>
                </div>
                <p class="rpg-ar-err" hidden></p>
              </div>
            </div>
            <div class="rpg-sim-bar" hidden>
              <div class="rpg-sim-grp">
                <span class="rpg-sim-lbl">Left · Sector</span>
                <button type="button" class="rpg-sim-btn" data-sim-l="-1" aria-label="Previous sector">&#9650;</button>
                <button type="button" class="rpg-sim-btn" data-sim-l="1" aria-label="Next sector">&#9660;</button>
              </div>
              <button type="button" class="rpg-sim-clap">Hold: Close Hands Together (3·2·1)</button>
              <div class="rpg-sim-grp">
                <span class="rpg-sim-lbl">Right · Interest</span>
                <button type="button" class="rpg-sim-btn" data-sim-r="-1" aria-label="Previous interest">&#9650;</button>
                <button type="button" class="rpg-sim-btn" data-sim-r="1" aria-label="Next interest">&#9660;</button>
              </div>
            </div>
            <div class="rpg-ar-launch" hidden>
              <div class="rpg-ar-launch-top">
                <div>
                  <span class="rpg-ar-launch-kicker">Locked Combo · Ready to Launch</span>
                  <strong class="rpg-ar-launch-title"></strong>
                </div>
                <button type="button" class="rpg-ar-launch-reset">&#8634; Dial Another</button>
              </div>
              <p class="rpg-ar-launch-line"></p>
              <div class="rpg-ar-launch-links"></div>
              <div class="rpg-ar-launch-foot">
                <span class="rpg-ar-launch-subj"></span>
                <div class="rpg-actions">
                  <a class="rpg-act-pri rpg-ar-launch-mail" href="mailto:bryankim@tamu.edu">Open Email Draft</a>
                  <button type="button" class="rpg-act-sec rpg-ar-launch-copy">Copy Template</button>
                </div>
              </div>
            </div>
            <div class="rpg-dlg" hidden>
              <div class="rpg-dlg-top">
                <div class="rpg-dlg-title">
                  <span class="rpg-dlg-kicker"></span>
                  <strong class="rpg-dlg-name"></strong>
                </div>
                <div class="rpg-dlg-tabs" role="tablist" aria-label="Town stations">
                  <button type="button" class="rpg-tab" data-st="info" aria-selected="true">Guide</button>
                  <button type="button" class="rpg-tab" data-st="focus" aria-selected="false">Focus</button>
                  <button type="button" class="rpg-tab" data-st="mail" aria-selected="false">Email</button>
                </div>
              </div>
              <div class="rpg-dlg-body">
                <div class="rpg-pane" data-pane="info">
                  <p class="rpg-c-line"></p>
                  <div class="rpg-c-links"></div>
                </div>
                <div class="rpg-pane" data-pane="focus" hidden>
                  <div class="rpg-focus" role="group" aria-label="Select focus area">{rpg_focus_html}</div>
                </div>
                <div class="rpg-pane" data-pane="mail" hidden>
                  <div class="rpg-mail-row">
                    <span class="rpg-c-subj"></span>
                    <div class="rpg-actions">
                      <a class="rpg-act-pri rpg-c-mail" href="mailto:bryankim@tamu.edu">Open Email Draft</a>
                      <button type="button" class="rpg-act-sec rpg-c-copy">Copy Template</button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="rpg-direct" id="contact-links">
          <span><a href="mailto:bryankim@tamu.edu" style="font-weight:700">bryankim@tamu.edu</a></span>
          <button class="copy" type="button" data-copy style="min-height:34px;padding:4px 12px;font-size:.8rem">Copy email</button>
          <a class="link-quiet" href="https://tamu.games/" data-earn="lab-c">tamu.games</a>
          <a class="link-quiet" href="https://scholar.google.com/citations?user=o9k2tG0AAAAJ&amp;hl=en" data-earn="scholar-c">Scholar</a>
          <a class="link-quiet" href="https://www.linkedin.com/in/bryankimg/" data-earn="linkedin-c">LinkedIn</a>
        </div>
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap foot" id="foot">
    <a class="link-quiet" href="mailto:bryankim@tamu.edu">bryankim@tamu.edu</a>
    <a class="link-quiet" href="cv.pdf" data-earn="cv-foot">CV</a>
    <a class="link-quiet" href="https://tamu.games/" data-earn="lab-foot">Texas A&amp;M Game Lab</a>
    <a class="link-quiet" href="{D['links']['pvfa']}" target="_blank" rel="noopener">PVFA</a>
    <a class="link-quiet" href="llms.txt">AI Index</a>
    <button class="link-quiet" id="reset" type="button">Reset XP</button>
  </div>
</footer>

<!-- Frosted Arcade Level-Up Modal -->
<div class="lvup-veil" id="lvup" hidden>
  <div class="lvup-card" role="dialog" aria-modal="true" aria-labelledby="lvup-t">
    <span class="lvup-kicker">Achievement Unlocked</span>
    <b class="lvup-t" id="lvup-t">Level 2</b>
    <span class="lvup-u" id="lvup-u" hidden></span>
    <p class="lvup-desc" id="lvup-desc"></p>
    <div class="lvup-actions">
      <button class="lvup-go" id="lvup-go" type="button">Explore Unlock &#8594;</button>
      <button class="lvup-dim" id="lvup-close" type="button">Keep Browsing</button>
    </div>
  </div>
</div>

<!-- Progress Card -->
<div class="stat-wrap" id="stat-wrap" hidden>
  <div class="stat" id="stat" role="dialog" aria-modal="true" aria-labelledby="stat-t" tabindex="-1">
    <button class="drawer-close" id="stat-x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg></button>
    <p class="stat-t" id="stat-t">Level 1</p>
    <p class="stat-xp"><b id="stat-xp">0</b> XP</p>
    <dl class="stat-list">
      <div><dt>Game Lab Projects</dt><dd id="st-lab"></dd></div>
      <div><dt>Earlier Work</dt><dd id="st-early"></dd></div>
      <div><dt>Publications</dt><dd id="st-pubs"></dd></div>
      <div><dt>Secrets Found</dt><dd id="st-picks"></dd></div>
      <div><dt>Sort High Score</dt><dd id="st-sort"></dd></div>
    </dl>
    <ol class="ladder" id="ladder"></ol>
    <div class="stat-mail" id="stat-mail" hidden>
      <a class="btn" href="#contact" data-route="contact" id="stat-quest-btn">Walk the 4-Town Map &#8594;</a>
    </div>
  </div>
</div>
<p class="vh" id="say" role="status"></p>
<canvas class="fx" id="fx" aria-hidden="true"></canvas>

<script>window.__BRYAN_DATA__={data_blob};</script>
<script src="assets/rpg.js"></script>
<script>
(function(){{
  'use strict';
  var d = document, root = d.documentElement, W = window;
  var reduce = W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = W.matchMedia('(hover: hover) and (pointer: fine)').matches;
  function $(id){{ return d.getElementById(id); }}
  function el(tag, cls, text){{ var e = d.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }}
  function replay(node, cls){{ if (!node) return; node.classList.remove(cls); void node.offsetWidth; node.classList.add(cls); }}
  function centre(node){{ var r = node.getBoundingClientRect(); return {{x: r.left + r.width / 2, y: r.top + r.height / 2}}; }}
  var ICON = {{
    lock: '<svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true"><path d="M7 11V8a5 5 0 0110 0v3" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><rect x="4.5" y="11" width="15" height="10" rx="2" fill="currentColor"/></svg>',
    play: '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z" fill="currentColor"/></svg>',
    note: '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M5 6h14M5 12h14M5 18h9" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/></svg>',
    star: '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M12 2.6l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.5l-5.9 3.1 1.2-6.5L2.5 9.5l6.6-.9z" fill="currentColor"/></svg>',
    x: '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg>'
  }};

  /* ---------- Gradual 4-Level Game Rules ---------- */
  var LEVELS = [0, 60, 150, 280];
  var XP = {{tab:15, project:14, demo:12, row:8, paper:8, stop:10, link:6, pick:8, allPicks:40, set:15, poke:2, town:15, sortHit:4, sortRow:6, sortDone:20, sortPerfect:15}};
  var UNLOCK = [
    null,
    {{name:'Play + Pointer FX', icon:'play', desc:'Sort Arcade unlocked, and your pointer now trails ribbon & sparks!', go:'play', goLabel:'Play Sort Arcade →'}},
    {{name:'Dev Notes + Live Grid', icon:'note', desc:'Director\\'s Commentary unlocked across projects & papers, and the dotted canvas now reacts!', go:'projects', goLabel:'Read Dev Notes →'}},
    {{name:'Max · Constellation', icon:'star', desc:'Constellation grid, follow ring & gold halo unlocked. Ready to walk the 4-Town Map!', go:'contact', goLabel:'Walk the 4-Town Map →'}}
  ];
  var LINES = ['#d97706', '#f2b21c', '#2e6fd8', '#7d53c8', '#ee8a1f', '#e0443a', '#13998f', '#2e9e57'], MAROON = '#500000';
  var PICKS = ['hero', 'work', 'lab', 'early', 'rover-d', 'creative-d', 'piano-d', 'epic', 'teach', 'lab-about', 'pubs', 'awards', 'play', 'footer'];
  function pickColour(id){{ var i = Math.max(0, PICKS.indexOf(id)) % LINES.length; return LINES[i]; }}
  function found(){{ return PICKS.filter(function(id){{ return S.picks[id]; }}).length; }}

  var KEY = 'bryankim.game.v6';
  function blank(){{ return {{xp:0, opened:{{}}, tabs:{{home:1}}, links:{{}}, picks:{{}}, sets:{{}}, towns:{{}}, poke:0, sort:{{best:0, done:0, perfect:0}}, sound:false}}; }}
  var S = blank();
  try {{ var saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (saved && typeof saved.xp === 'number') for (var k in S) if (saved[k] != null) S[k] = saved[k]; }} catch (e) {{}}
  var DATA = window.__BRYAN_DATA__, live = false, saveT = 0, shown = S.xp, lvl = 0, holdBar = 0, shownPicks = {{}};
  function store(){{ clearTimeout(saveT); saveT = 0; try {{ localStorage.setItem(KEY, JSON.stringify(S)); }} catch (e) {{}} }}
  function save(){{ if (!saveT) saveT = setTimeout(store, 400); }}
  W.addEventListener('pagehide', store); d.addEventListener('visibilitychange', function(){{ if (d.hidden) store(); }});
  function levelOf(x){{ var l = 0; for (var i = 1; i < LEVELS.length; i++) if (x + 1e-6 >= LEVELS[i]) l = i; return l; }}
  function say(text){{ var s = $('say'); s.textContent = ''; setTimeout(function(){{ s.textContent = text; }}, 40); }}

  /* ---------- Web Audio synth ---------- */
  var snd = (function(){{
    var ctx = null, out = null, NOTES = [523.25, 587.33, 659.25, 783.99, 880, 1046.5, 1174.66, 1318.51];
    function ready(){{
      if (!S.sound) return false;
      try {{
        if (!ctx) {{ var AC = W.AudioContext || W.webkitAudioContext; if (!AC) return false; ctx = new AC(); out = ctx.createGain(); out.gain.value = .15; out.connect(ctx.destination); }}
        if (ctx.state === 'suspended') ctx.resume();
        return true;
      }} catch (e) {{ return false; }}
    }}
    function tone(f, at, dur, type, vol, to){{
      var o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + at;
      o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + dur);
      g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + .012); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
      o.connect(g); g.connect(out); o.start(t); o.stop(t + dur + .03);
    }}
    return {{
      orb: function(i){{ if (ready()) tone(NOTES[Math.min(i, NOTES.length - 1)], 0, .1, 'triangle', .7); }},
      pick: function(){{ if (ready()) {{ tone(1318.51, 0, .1, 'sine', .8); tone(1760, .08, .2, 'sine', .8); }} }},
      level: function(){{ if (ready()) {{ [523.25, 659.25, 783.99, 1046.5].forEach(function(f, i){{ tone(f, i * .085, .24, 'triangle', .9); }}); tone(1568, .35, .5, 'sine', .5); }} }},
      right: function(n){{ if (ready()) tone(NOTES[Math.min(n, NOTES.length - 1)], 0, .12, 'square', .28); }},
      wrong: function(){{ if (ready()) tone(170, 0, .2, 'sawtooth', .42, 90); }},
      thud: function(){{ if (ready()) tone(120, 0, .12, 'sine', .7, 70); }},
      clear: function(){{ if (ready()) [659.25, 783.99, 1046.5, 1318.51].forEach(function(f, i){{ tone(f, i * .05, .16, 'square', .25); }}); }},
      lock: function(){{ if (ready()) {{ tone(220, 0, .06, 'square', .3); tone(180, .08, .08, 'square', .3); }} }},
      hello: function(){{ if (ready()) {{ tone(659.25, 0, .09, 'triangle', .8); tone(880, .08, .14, 'triangle', .8); }} }}
    }};
  }})();

  /* ---------- FX particle canvas ---------- */
  var fx = (function(){{
    var c = $('fx'), g = c.getContext('2d'), P = [], R = [], O = [], raf = 0, last = 0, dpr = 1, rainUntil = 0, on = !reduce;
    var C = {{x:0, y:0, tx:0, ty:0, seen:0, down:0, live:false}};
    var T = [], tn = 0, tailLife = 340, tailWide = 6, tailLevel = 1;
    function size(){{ dpr = Math.min(2, W.devicePixelRatio || 1); c.width = Math.round(W.innerWidth * dpr); c.height = Math.round(W.innerHeight * dpr); }}
    function kick(){{ if (!raf) {{ last = performance.now(); raf = requestAnimationFrame(tick); }} }}
    function shard(x, y, vx, vy, o){{
      if (P.length > 420) P.shift();
      P.push({{x:x, y:y, vx:vx, vy:vy, g:o.g, drag:o.drag, s:o.s, shape:o.shape, col:o.col, rot:Math.random() * 6.28, vr:(Math.random() - .5) * 14, life:0, max:o.max, flip:o.flip ? Math.random() * 6.28 : -1, thin:!!o.thin}});
    }}
    function burst(x, y, o){{
      if (!on) return; o = o || {{}};
      var n = o.n || 10, cols = o.cols || LINES, sp = o.speed || 280, sz = o.size || 6.5;
      for (var i = 0; i < n; i++) {{
        var a = Math.random() * 6.283, v = sp * (.35 + Math.random() * .9);
        shard(x, y, Math.cos(a) * v, Math.sin(a) * v - sp * .24, {{g:o.g == null ? 880 : o.g, drag:2.4, s:sz * (.7 + Math.random() * .7), shape:i % 3, col:cols[(Math.random() * cols.length) | 0], max:500 + Math.random() * 400}});
      }}
      kick();
    }}
    function cannon(x, y, angle, n){{
      if (!on) return;
      for (var i = 0; i < n; i++) {{
        var a = angle + (Math.random() - .5) * .9, v = 600 + Math.random() * 760;
        shard(x, y, Math.cos(a) * v, Math.sin(a) * v, {{g:960, drag:.9, s:7 + Math.random() * 7, shape:i % 3, col:i % 9 === 8 ? MAROON : LINES[i % LINES.length], max:1450 + Math.random() * 1050, flip:true}});
      }}
      kick();
    }}
    function ring(x, y, col, r){{ if (!on) return; R.push({{x:x, y:y, col:col || MAROON, r:r || 64, t:0}}); kick(); }}
    function tail(x, y, L){{
      if (!on) return;
      var last = T[T.length - 1];
      T.push({{x:x, y:y, t:performance.now(), n:tn++, gap:!last || Math.abs(x - last.x) + Math.abs(y - last.y) > 220}});
      if (T.length > 100) T.shift();
      tailLevel = L; tailLife = L >= 3 ? 520 : L === 2 ? 420 : 320; tailWide = L >= 3 ? 9 : L === 2 ? 7 : 5;
      kick();
    }}
    function trail(x, y, ux, uy, L){{
      if (!on) return;
      for (var i = 0, n = L >= 3 ? 2 : 1; i < n; i++)
        shard(x + (Math.random() - .5) * 10, y + (Math.random() - .5) * 10, -ux * 50 + (Math.random() - .5) * 70, -uy * 50 + (Math.random() - .5) * 70,
          {{g: L >= 3 ? -60 : 0, drag:2.6, s:(L >= 3 ? 10 : 8) * (.7 + Math.random() * .6), shape:(Math.random() * 3) | 0, col: L === 1 ? (Math.random() < .5 ? MAROON : '#f2b21c') : LINES[(Math.random() * LINES.length) | 0], max:540 + Math.random() * 260, flip:L >= 3, thin:true}});
      kick();
    }}
    function follow(x, y, down){{ if (!on) return; var now = performance.now(); C.tx = x; C.ty = y; C.seen = now; if (down) C.down = now; if (!C.live) {{ C.x = x; C.y = y; C.live = true; }} kick(); }}
    function rain(ms){{ if (!on) return; rainUntil = performance.now() + ms; kick(); }}
    function orb(x, y, target, done, col, wait){{
      if (!on || O.length > 40) {{ done(); return; }}
      var t = target(), dx = t.x - x, dy = t.y - y, len = Math.sqrt(dx * dx + dy * dy) || 1, side = Math.random() < .5 ? -1 : 1, bow = Math.min(180, len * .4) * (.4 + Math.random() * .8);
      var dur = 460 + Math.random() * 240;
      O.push({{x0:x, y0:y, cx:(x + t.x) / 2 - dy / len * bow * side, cy:(y + t.y) / 2 + dx / len * bow * side, target:target, t:-(wait || 0) / dur, dur:dur, done:done, col:col || MAROON, px:x, py:y}});
      kick();
    }}
    function flush(){{ var o = O; O = []; o.forEach(function(q){{ var t = q.target(); q.done(t.x, t.y); }}); }}
    function tick(now){{
      var dt = Math.min(.05, (now - last) / 1000), w = W.innerWidth, h = W.innerHeight, i; last = now;
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, w, h);
      if (rainUntil > now) for (i = 0; i < 2; i++) shard(Math.random() * w, -12, (Math.random() - .5) * 120, 110 + Math.random() * 170, {{g:260, drag:.25, s:7 + Math.random() * 7, shape:(Math.random() * 3) | 0, col:Math.random() < .15 ? MAROON : LINES[(Math.random() * LINES.length) | 0], max:2500, flip:true}});
      for (i = P.length - 1; i >= 0; i--) {{
        var p = P[i]; p.life += dt * 1000;
        if (p.life >= p.max || p.y > h + 40) {{ P.splice(i, 1); continue; }}
        var dk = Math.exp(-p.drag * dt); p.vx *= dk; p.vy = p.vy * dk + p.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.rot += p.vr * dt;
        var k = p.life / p.max, s = p.thin ? p.s * (1 - k * .8) : p.s;
        g.save(); g.globalAlpha = k > .7 ? (1 - k) / .3 : 1; g.translate(p.x, p.y); g.rotate(p.rot); if (p.flip >= 0) g.scale(1, Math.cos(p.flip + p.life * .012)); g.fillStyle = p.col;
        if (p.shape === 0) {{ g.beginPath(); g.arc(0, 0, s * .5, 0, 6.283); g.fill(); }}
        else if (p.shape === 1) g.fillRect(-s * .5, -s * .5, s, s);
        else {{ g.beginPath(); g.moveTo(0, -s * .6); g.lineTo(s * .55, s * .45); g.lineTo(-s * .55, s * .45); g.closePath(); g.fill(); }}
        g.restore();
      }}
      for (i = R.length - 1; i >= 0; i--) {{
        var r = R[i]; r.t += dt / .52;
        if (r.t >= 1) {{ R.splice(i, 1); continue; }}
        g.globalAlpha = (1 - r.t) * .78; g.strokeStyle = r.col; g.lineWidth = 4.5 * (1 - r.t) + 1;
        g.beginPath(); g.arc(r.x, r.y, 10 + (1 - Math.pow(1 - r.t, 3)) * r.r, 0, 6.283); g.stroke();
      }}
      g.lineCap = 'round';
      for (i = O.length - 1; i >= 0; i--) {{
        var o = O[i]; o.t += dt * 1000 / o.dur;
        var u = Math.max(0, Math.min(1, o.t)), e = u * u, tg = o.target();
        var x = (1 - e) * (1 - e) * o.x0 + 2 * (1 - e) * e * o.cx + e * e * tg.x, y = (1 - e) * (1 - e) * o.y0 + 2 * (1 - e) * e * o.cy + e * e * tg.y;
        g.globalAlpha = .35; g.strokeStyle = o.col; g.lineWidth = 5; g.beginPath(); g.moveTo(o.px, o.py); g.lineTo(x, y); g.stroke();
        g.globalAlpha = 1; g.fillStyle = o.col; g.beginPath(); g.arc(x, y, 4.5, 0, 6.283); g.fill();
        o.px = x; o.py = y;
        if (o.t >= 1) {{ O.splice(i, 1); o.done(tg.x, tg.y); }}
      }}
      if (T.length) {{
        while (T.length && now - T[0].t > tailLife) T.shift();
        for (i = 1; i < T.length; i++) {{
          var t1 = T[i], t0 = T[i - 1], left = 1 - (now - t1.t) / tailLife;
          if (t1.gap || left <= 0) continue;
          g.globalAlpha = .55 * left; g.strokeStyle = tailLevel === 1 ? MAROON : LINES[(t1.n >> 2) % LINES.length]; g.lineWidth = Math.max(.5, tailWide * left);
          g.beginPath(); g.moveTo(t0.x, t0.y); g.lineTo(t1.x, t1.y); g.stroke();
        }}
      }}
      if (C.live) {{
        var idle = now - C.seen, fade = idle < 500 ? 1 : 1 - (idle - 500) / 400, ease = 1 - Math.exp(-dt * 15), press = Math.max(0, 1 - (now - C.down) / 340);
        C.x += (C.tx - C.x) * ease; C.y += (C.ty - C.y) * ease;
        if (fade <= 0) C.live = false;
        else {{ g.globalAlpha = fade * .75; g.strokeStyle = MAROON; g.lineWidth = 2 + press * 3; g.beginPath(); g.arc(C.x, C.y, 15 + press * 13, 0, 6.283); g.stroke(); }}
      }}
      g.globalAlpha = 1;
      if (P.length || R.length || O.length || T.length || C.live || rainUntil > now) raf = requestAnimationFrame(tick); else {{ raf = 0; g.clearRect(0, 0, w, h); }}
    }}
    size(); W.addEventListener('resize', size);
    d.addEventListener('visibilitychange', function(){{ if (d.hidden) flush(); }});
    return {{burst:burst, cannon:cannon, ring:ring, rain:rain, orb:orb, tail:tail, trail:trail, follow:follow, flush:flush}};
  }})();

  /* ---------- Interactive dotted ground: ASLEEP at LV 1 & LV 2, wakes up at LV 3 (lvl >= 2), Constellation at LV 4 (lvl >= 3) ---------- */
  var ground = (function(){{
    var c = $('bg'), g = c.getContext('2d'), SP = 32, HALF = 16, dpr = 1, w = 0, h = 0, raf = 0, px = -1e4, py = -1e4, waves = [], on = !reduce, drawn = false;
    function size(){{ dpr = Math.min(2, W.devicePixelRatio || 1); w = W.innerWidth; h = W.innerHeight; c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); kick(); }}
    function kick(){{ if (on && !raf) raf = requestAnimationFrame(draw); }}
    function colour(i, j){{ return LINES[(((i * 5 + j * 3) % LINES.length) + LINES.length) % LINES.length]; }}
    function draw(now){{
      raf = 0;
      /* Strictly calm at LV 1 & LV 2 (lvl < 2) */
      if (lvl < 2) {{
        waves = [];
        if (drawn) {{ g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, w, h); drawn = false; }}
        return;
      }}
      var k, q;
      for (k = waves.length - 1; k >= 0; k--) {{ q = waves[k]; q.age = (now - q.t0) / q.life; if (q.age >= 1) waves.splice(k, 1); else q.r = q.speed * Math.max(0, now - q.t0) / 1000; }}
      if (!waves.length && px < -999 && !drawn) return;
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, w, h); drawn = false;
      var max = lvl >= 3, sy = W.scrollY, j0 = Math.floor(sy / SP), R = max ? 190 : 152, cols = Math.ceil(w / SP), rows = Math.ceil(h / SP) + 1, lit = {{}}, any = false, i, j;
      for (j = 0; j <= rows; j++) for (i = 0; i < cols; i++) {{
        var x = HALF + i * SP, y = HALF + (j0 + j) * SP - sy, e = 0, ux = 0, uy = 0, push = 0, dx = x - px, dy = y - py, dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < R) {{ e = 1 - dist / R; e *= e; if (dist > .01) {{ ux = dx / dist; uy = dy / dist; }} push = e * 7.5; }}
        for (k = 0; k < waves.length; k++) {{
          q = waves[k]; if (now < q.t0) continue;
          var qx = x - q.x, qy = y - (q.y - sy), qd = Math.sqrt(qx * qx + qy * qy), band = 1 - Math.abs(qd - q.r) / q.width;
          if (band > 0) {{ var f = band * (1 - q.age); if (f > e) e = f; if (qd > .01) {{ ux += qx / qd * f; uy += qy / qd * f; }} if (f * 10 > push) push = f * 10; }}
        }}
        if (e < .04) continue;
        lit[i + ',' + (j0 + j)] = [x + ux * push, y + uy * push, e, x, y]; any = true;
      }}
      if (!any) return;
      drawn = true;
      var key, a, b, parts;
      if (max) {{
        g.lineWidth = 1.8; g.lineCap = 'round';
        for (key in lit) {{
          a = lit[key]; parts = key.split(','); i = +parts[0]; j = +parts[1];
          [[i + 1, j], [i, j + 1]].forEach(function(nb){{ b = lit[nb[0] + ',' + nb[1]]; if (!b) return; var m = Math.min(a[2], b[2]); if (m < .12) return; g.globalAlpha = m * .62; g.strokeStyle = colour(i, j); g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); }});
        }}
      }}
      for (key in lit) {{
        a = lit[key]; parts = key.split(',');
        g.globalAlpha = .32 + .68 * a[2]; g.fillStyle = colour(+parts[0], +parts[1]);
        g.beginPath(); g.arc(a[0], a[1], 1.4 + a[2] * (max ? 4.2 : 3.2), 0, 6.283); g.fill();
      }}
      g.globalAlpha = 1;
      if (waves.length) kick();
    }}
    function wave(x, y, big){{
      if (!on || lvl < 2) return;
      var t = performance.now(), n = lvl >= 3 ? 3 : 1;
      for (var i = 0; i < n; i++) {{ if (waves.length > 8) waves.shift(); waves.push({{x:x, y:y + W.scrollY, t0:t + i * 120, life: big ? 1600 : 900, speed: big ? 920 : 580, width: big ? 72 : 44, age:0, r:0}}); }}
      kick();
    }}
    function move(x, y){{ px = x; py = y; if (lvl >= 2) kick(); }}
    size(); W.addEventListener('resize', size); W.addEventListener('scroll', kick, {{passive:true}});
    return {{wave:wave, move:move, redraw:kick}};
  }})();

  /* ---------- Gradual pointer responsiveness: silent at LV 1 -> sparks/ribbon at LV 2 -> ground waves at LV 3 -> follow ring at LV 4 ---------- */
  (function(){{
    if (reduce) return;
    var lx = 0, ly = 0, tx = 0, ty = 0, gone = 0;
    function spark(x, y){{
      if (lvl < 1) return;
      if (lvl >= 2) ground.wave(x, y, false);
      var hue = lvl >= 2 ? LINES[(Math.random() * LINES.length) | 0] : MAROON;
      fx.ring(x, y, hue, lvl >= 3 ? 44 : 30);
      fx.burst(x, y, {{n: lvl >= 3 ? 9 : 5, cols: lvl >= 2 ? LINES : [MAROON, '#f2b21c'], speed:190, size:5, g:500}});
      if (lvl >= 3) fx.follow(x, y, true);
    }}
    W.addEventListener('pointermove', function(e){{
      if (e.pointerType === 'touch') return;
      if (lvl >= 2) ground.move(e.clientX, e.clientY);
      if (lvl < 1) return;
      if (lvl >= 3) fx.follow(e.clientX, e.clientY, false);
      var dx = e.clientX - lx, dy = e.clientY - ly, dist = Math.sqrt(dx * dx + dy * dy);
      if (dist < 4) return;
      lx = e.clientX; ly = e.clientY; gone += dist;
      fx.tail(e.clientX, e.clientY, lvl);
      if (gone < (lvl >= 3 ? 16 : 24)) return;
      gone = 0; fx.trail(e.clientX, e.clientY, dx / dist, dy / dist, lvl);
    }}, {{passive:true}});
    W.addEventListener('pointerdown', function(e){{
      if (e.pointerType === 'touch') {{ tx = e.clientX; ty = e.clientY; }} else spark(e.clientX, e.clientY);
    }}, {{passive:true}});
    W.addEventListener('pointerup', function(e){{
      if (e.pointerType !== 'touch') return;
      if (Math.abs(e.clientX - tx) + Math.abs(e.clientY - ty) < 12) spark(e.clientX, e.clientY);
    }}, {{passive:true}});
    d.documentElement.addEventListener('mouseleave', function(){{ ground.move(-1e4, -1e4); }});
  }})();

  function pop(x, y, n){{
    var f = el('div', 'pop', '+' + Math.max(1, Math.round(n)));
    f.style.left = (Math.max(26, Math.min(W.innerWidth - 26, x)) + W.scrollX) + 'px';
    f.style.top = (Math.max(40, y) + W.scrollY) + 'px';
    d.body.appendChild(f); setTimeout(function(){{ f.remove(); }}, 920);
  }}
  function celebrate(){{ if (reduce) return; fx.cannon(0, W.innerHeight, -Math.PI / 3.2, 42); fx.cannon(W.innerWidth, W.innerHeight, -Math.PI + Math.PI / 3.2, 42); replay($('main'), 'shake'); }}

  /* ---------- Frosted Level-Up Modal ---------- */
  var bannerQ = [], bannerOn = false, bannerTimer = 0, currentBanner = null;
  function banner(text, unlock){{ bannerQ.push({{text:text, unlock:unlock}}); if (!bannerOn) nextBanner(); }}
  function closeBanner(){{
    clearTimeout(bannerTimer); $('lvup').hidden = true; bannerOn = false; currentBanner = null;
    if (bannerQ.length) setTimeout(nextBanner, 180);
  }}
  function nextBanner(){{
    var q = bannerQ.shift(); if (!q) {{ bannerOn = false; return; }}
    bannerOn = true; currentBanner = q;
    $('lvup-t').textContent = q.text;
    var u = $('lvup-u'), desc = $('lvup-desc'), goBtn = $('lvup-go');
    if (q.unlock) {{
      u.hidden = false; u.innerHTML = ICON[q.unlock.icon] + '<span>' + q.unlock.name + '</span>';
      desc.textContent = q.unlock.desc || '';
      goBtn.hidden = !q.unlock.go; goBtn.textContent = q.unlock.goLabel || 'Explore →';
    }} else {{
      u.hidden = true; desc.textContent = 'Every secret or run completed!'; goBtn.hidden = true;
    }}
    $('lvup').hidden = false; celebrate(); snd.level();
    clearTimeout(bannerTimer); bannerTimer = setTimeout(closeBanner, 4400);
  }}
  $('lvup-close').addEventListener('click', closeBanner);
  $('lvup').addEventListener('click', function(e){{ if (e.target === $('lvup')) closeBanner(); }});
  $('lvup-go').addEventListener('click', function(){{
    var target = currentBanner && currentBanner.unlock && currentBanner.unlock.go;
    closeBanner(); if (target) go({{page:target, item:''}}, true);
  }});

  /* ---------- XP Engine ---------- */
  function barTip(){{ var r = $('bar-fill').getBoundingClientRect(); return {{x: r.right, y: r.top + r.height / 2}}; }}
  function credit(a){{
    shown = Math.min(S.xp, shown + a);
    while (lvl < LEVELS.length - 1 && shown + 1e-6 >= LEVELS[lvl + 1]) {{ lvl++; levelUp(); }}
    hud();
  }}
  function gain(n, x, y, o){{
    S.xp += n; save();
    if (x == null || !live) {{ credit(n); return; }}
    pop(x, y, n);
    if (reduce) {{ credit(n); return; }}
    o = o || {{}};
    fx.burst(x, y, {{n:o.n || 8, cols:o.cols, speed:o.speed || 250, size:6}});
    var k = Math.max(2, Math.min(6, Math.round(n / 3))), share = n / k;
    for (var i = 0; i < k; i++) (function(i){{
      fx.orb(x + (Math.random() - .5) * 24, y + (Math.random() - .5) * 18, barTip, function(tx, ty){{
        credit(i === k - 1 ? n - share * (k - 1) : share); replay($('bar'), 'bump'); snd.orb(i);
        if (tx != null) fx.burst(tx, ty, {{n:2, cols:[MAROON, '#f2b21c'], speed:120, size:4, g:300}});
      }}, i % 2 ? '#f2b21c' : MAROON, 100 + i * 50);
    }})(i);
  }}
  function gainAt(n, node, o){{ var c = centre(node); gain(n, c.x, c.y, o); }}
  function hud(){{
    var max = lvl >= LEVELS.length - 1, base = LEVELS[lvl], top = max ? base : LEVELS[lvl + 1];
    var frac = max ? 1 : Math.max(0, Math.min(1, (shown - base) / (top - base)));
    $('xp-n').textContent = Math.floor(shown + 1e-6);
    if (Date.now() < holdBar) return;
    var nx = $('next');
    if (nx.getAttribute('data-for') !== String(lvl)) {{ nx.setAttribute('data-for', lvl); $('lv-n').textContent = lvl + 1; nx.classList.toggle('max', max); if (max) nx.innerHTML = ICON.star; else nx.textContent = lvl + 2; }}
    $('bar-fill').style.transform = 'scaleX(' + frac.toFixed(4) + ')';
    $('ring-f').style.strokeDashoffset = (355 * (1 - frac)).toFixed(1); $('ring-f').style.visibility = frac > .004 ? '' : 'hidden';
    var bar = $('bar'); bar.setAttribute('aria-valuemin', max ? 0 : base); bar.setAttribute('aria-valuemax', top); bar.setAttribute('aria-valuenow', Math.floor(Math.min(shown, top)));
  }}
  function applyLevel(announce){{
    root.setAttribute('data-level', lvl + 1);
    var play = $('nav-play'), was = play.classList.contains('locked'), locked = lvl < 1;
    play.classList.toggle('locked', locked);
    if (locked) play.setAttribute('aria-disabled', 'true'); else play.removeAttribute('aria-disabled');
    $('play-need').hidden = !locked;
    if (was && !locked && announce) {{ mark('play'); var c = centre(play); fx.ring(c.x, c.y, MAROON, 48); fx.burst(c.x, c.y, {{n:14, speed:280}}); }}
    if (announce && lvl === 2) {{ mark('projects'); mark('publications'); }}
    if (announce && lvl === 3) {{ mark('contact'); fx.rain(2000); }}
    ground.redraw();
  }}
  function levelUp(){{
    applyLevel(live);
    if (!live) return;
    var max = lvl === LEVELS.length - 1, u = UNLOCK[lvl], text = max ? 'Max Level' : 'Level ' + (lvl + 1);
    say(text + '. ' + (u ? u.name + ' unlocked.' : ''));
    if (!reduce) {{
      $('bar-fill').style.transform = 'scaleX(1)'; holdBar = Date.now() + 450;
      setTimeout(function(){{
        var f = $('bar-fill'); f.style.transition = 'none'; f.style.transform = 'scaleX(0)'; void f.offsetWidth; f.style.transition = '';
        hud(); replay($('lv'), 'flip'); replay($('next'), 'popped');
      }}, 460);
      if (lvl >= 2) ground.wave(W.innerWidth / 2, W.innerHeight / 2, true);
    }}
    banner(text, u);
  }}

  /* Gentle reading XP */
  var lastY = 0, hushed = 0, touched = Date.now();
  function hush(ms){{ hushed = Date.now() + (ms || 600); }}
  W.addEventListener('scroll', function(){{
    var y = W.scrollY, delta = Math.abs(y - lastY);
    if (Date.now() < hushed) {{ lastY = y; return; }}
    if (delta <= 8) return;
    lastY = y;
    gain(Math.min(delta / Math.max(360, W.innerHeight) * 3.5, 1));
  }}, {{passive:true}});
  ['pointermove', 'pointerdown', 'keydown', 'scroll', 'touchstart'].forEach(function(t){{ W.addEventListener(t, function(){{ touched = Date.now(); }}, {{passive:true, capture:true}}); }});
  setInterval(function(){{ if (!d.hidden && live && Date.now() - touched < 45000) gain(.15); }}, 1000);

  /* ---------- 14 Secret Tokens ---------- */
  function pickButton(id){{
    var b = el('button', 'pick'), i = Math.max(0, PICKS.indexOf(id));
    b.type = 'button'; b.setAttribute('data-pick', id); b.setAttribute('aria-label', 'Collect secret token');
    b.style.setProperty('--c', pickColour(id)); b.style.setProperty('--d', (-(i * .47 % 2.8)).toFixed(2) + 's');
    b.appendChild(el('i')); return b;
  }}
  function hide(id, host, before){{ if (!host || S.picks[id]) return null; var b = pickButton(id); host.insertBefore(b, before || null); return b; }}
  function paintPicks(){{
    var n = PICKS.filter(function(id){{ return shownPicks[id]; }}).length, box = $('picks-n');
    $('picks-b').textContent = n + '/' + PICKS.length;
    box.setAttribute('aria-label', 'Secrets found: ' + n + ' of ' + PICKS.length); box.classList.toggle('full', n === PICKS.length);
  }}
  function collect(b){{
    var id = b.getAttribute('data-pick'); if (S.picks[id]) return;
    S.picks[id] = 1;
    var c = centre(b), col = pickColour(id), box = $('picks-n');
    var land = function(){{ shownPicks[id] = 1; paintPicks(); replay(box, 'popped'); }};
    snd.pick(); fx.ring(c.x, c.y, col, 60);
    if (reduce) land();
    else {{
      var t = centre(box.firstElementChild), f = el('i', 'fly'); f.style.background = col; f.style.left = (c.x - 7) + 'px'; f.style.top = (c.y - 7) + 'px'; d.body.appendChild(f);
      f.animate([{{transform:'rotate(45deg) scale(1.6)'}}, {{transform:'translate(' + (t.x - c.x) + 'px,' + (t.y - c.y) + 'px) rotate(45deg) scale(.8)'}}], {{duration:520, easing:'cubic-bezier(0.77,0,0.175,1)'}}).onfinish = function(){{ f.remove(); land(); }};
    }}
    gain(XP.pick, c.x, c.y, {{n:14, cols:[col, col, '#202020'], speed:320}});
    b.remove();
    var n = found(); say('Secret ' + n + ' of ' + PICKS.length);
    if (n === PICKS.length && !S.sets.picks) {{ S.sets.picks = 1; setTimeout(function(){{ banner('All ' + PICKS.length + ' Secrets!', null); gain(XP.allPicks, W.innerWidth/2, 90); }}, 700); }}
  }}
  d.addEventListener('click', function(e){{ var b = e.target.closest ? e.target.closest('.pick') : null; if (b) collect(b); }});

  /* ---------- Tally & Routing ---------- */
  function tally(){{
    var o = S.opened, run = function(prefix, total){{ var c = 0; for (var i = 0; i < total; i++) if (o[prefix + i]) c++; return [c, total]; }};
    return {{lab:[DATA.lab.projects.filter(function(p){{ return o['p-' + p.id]; }}).length, DATA.lab.projects.length], early:run('e-', DATA.projects.length), pubs:run('pub-', DATA.publications.length), picks:[found(), PICKS.length]}};
  }}
  function paintCounts(){{
    var t = tally();
    ['lab', 'early', 'pubs'].forEach(function(k){{ var n = $('c-' + k); n.textContent = t[k][0] + '/' + t[k][1]; n.classList.toggle('full', t[k][0] === t[k][1]); }});
  }}
  function firstOpen(id, worth, node, set){{
    if (S.opened[id]) return;
    S.opened[id] = 1; gainAt(worth, node); paintCounts();
    if (!set) return;
    var t = tally()[set], c = $('c-' + set); replay(c, 'popped');
    if (t[0] === t[1] && !S.sets[set]) {{ S.sets[set] = 1; setTimeout(function(){{ gainAt(XP.set, c, {{n:16, speed:360}}); }}, 650); }}
  }}

  var PAGES = ['home', 'projects', 'about', 'publications', 'contact', 'play'];
  function parse(h){{ var p = String(h || '').replace(/^#/, '').split('/'); return {{page: PAGES.indexOf(p[0]) >= 0 ? p[0] : 'home', item: p[1] || ''}}; }}
  function hashOf(r){{ return '#' + r.page + (r.item ? '/' + r.item : ''); }}
  var current = null;
  function tabOf(page){{ return d.querySelector('.nav a[data-route="' + page + '"]'); }}
  function mark(page){{ var a = tabOf(page); if (a && !(current && current.page === page)) a.classList.add('fresh'); }}
  function render(r, focus){{
    if (r.page === 'play' && lvl < 1) r = {{page:'home', item:''}};
    var changed = !current || current.page !== r.page, from = current && current.page;
    current = r;
    PAGES.forEach(function(p){{ $('page-' + p).classList.toggle('active', p === r.page); }});
    [].forEach.call(d.querySelectorAll('.nav a'), function(a){{ if (a.getAttribute('data-route') === r.page) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }});
    var tab = tabOf(r.page); if (tab) tab.classList.remove('fresh');
    if (changed) {{ hush(); W.scrollTo(0, 0); lastY = 0; pauseAll(); if (from === 'play') sort.leave(); }}
    if (r.page === 'home') syncStrip();
    if (focus && changed) {{ var t = $('t-' + r.page); if (t) t.focus({{preventScroll:true}}); }}
    if (!S.tabs[r.page]) {{ S.tabs[r.page] = 1; if (live && tab) gainAt(XP.tab, tab); else gain(XP.tab); }}
    if (r.page === 'projects') {{ if (r.item && byId[r.item]) openProject(r.item, true); else {{ closeProject(false); playActive(); }} }}
  }}
  function go(r, focus){{
    var h = hashOf(r);
    if (h !== location.hash) {{ try {{ history.pushState({{bk:1}}, '', h); }} catch (e) {{ location.hash = h; }} }}
    render(r, focus);
  }}
  W.addEventListener('popstate', function(){{ render(parse(location.hash), false); }});
  W.addEventListener('hashchange', function(){{ var r = parse(location.hash); if (!current || hashOf(current) !== hashOf(r)) render(r, false); }});
  var nudgeT = 0;
  d.addEventListener('click', function(e){{
    var a = e.target.closest ? e.target.closest('a') : null; if (!a) return;
    if (a.classList.contains('locked')) {{ e.preventDefault(); replay(a, 'nudge'); snd.lock(); clearTimeout(nudgeT); nudgeT = setTimeout(function(){{ a.classList.remove('nudge'); }}, 1400); return; }}
    var route = a.getAttribute('data-route');
    if (route) {{ if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return; e.preventDefault(); closeStat(); go(parse(route), true); return; }}
    var key = a.getAttribute('data-earn');
    if (key && !S.links[key]) {{ S.links[key] = 1; gain(XP.link, e.clientX, e.clientY); }}
  }});

  /* ---------- Media clips & specular tilt ---------- */
  function play(v){{
    if (!v || reduce) return; var src = v.getAttribute('data-src'); if (!src) return;
    if (v.getAttribute('src') !== src) {{ v.addEventListener('playing', function(){{ v.classList.add('ready'); }}, {{once:true}}); v.src = src; }}
    var p = v.play(); if (p && p.catch) p.catch(function(){{}});
  }}
  function stop(v){{ if (v && v.getAttribute('src')) v.pause(); }}
  function pauseAll(){{ [].forEach.call(d.querySelectorAll('.thumb video'), stop); }}
  function lean(node, max){{
    if (!fine || reduce) return;
    node.addEventListener('pointermove', function(e){{
      var r = node.getBoundingClientRect();
      var px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
      node.style.setProperty('--ry', ((px - .5) * 2 * max).toFixed(2) + 'deg');
      node.style.setProperty('--rx', ((.5 - py) * 2 * max).toFixed(2) + 'deg');
      node.style.setProperty('--mx', (px * 100).toFixed(1) + '%');
      node.style.setProperty('--my', (py * 100).toFixed(1) + '%');
    }});
    node.addEventListener('pointerleave', function(){{ node.style.setProperty('--rx', '0deg'); node.style.setProperty('--ry', '0deg'); }});
  }}

  /* ---------- Interactive DOM Hydration ---------- */
  function clip(src){{
    var v = d.createElement('video'); v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'none'; v.tabIndex = -1;
    v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('aria-hidden', 'true'); if (src) v.setAttribute('data-src', src); return v;
  }}
  function thumb(p){{
    var t = el('span', 'thumb'), img = new Image();
    img.src = p.image; img.alt = p.title + ': ' + p.hook; img.loading = 'lazy'; img.width = 640; img.height = 360; t.appendChild(img);
    if (p.clip) t.appendChild(clip(p.clip));
    return t;
  }}
  function card(p, opener){{
    var li = el('li', 'cabinet'); li.setAttribute('data-pid', p.id); li.style.setProperty('--c', p.color); if (!S.opened['p-' + p.id]) li.classList.add('is-new');
    li.appendChild(thumb(p));
    var meta = el('div', 'meta'), h = el('h3', 'card-title'); h.appendChild(opener);
    meta.appendChild(h); meta.appendChild(el('p', 'hook', p.hook)); li.appendChild(meta);
    var v = li.querySelector('video');
    if (fine && v) {{
      li.addEventListener('pointerenter', function(){{ if (!li.classList.contains('is-open')) play(v); }});
      li.addEventListener('pointerleave', function(){{ if (!li.classList.contains('is-open')) stop(v); }});
    }}
    lean(li, 4.5);
    return li;
  }}
  function stripCard(p){{ var a = el('a', 'open', p.title); a.href = '#projects/' + p.id; a.setAttribute('data-route', 'projects/' + p.id); return card(p, a); }}
  function labCard(p){{
    var b = el('button', 'open', p.title); b.type = 'button'; b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', 'drawer');
    var li = card(p, b); li.id = 'p-' + p.id;
    b.addEventListener('click', function(e){{
      if (activeId === p.id) {{ closeProject(false); return; }}
      openProject(p.id, false);
      if (e.detail === 0) drawer.focus({{preventScroll:true}});
    }});
    return li;
  }}
  function note(text){{
    var f = d.createDocumentFragment(), chip = el('span', 'lockchip');
    chip.innerHTML = ICON.lock + '<span>DEV NOTE · LV 3</span>'; f.appendChild(chip); f.appendChild(el('p', 'note', text));
    return f;
  }}

  /* ---------- Project Drawer ---------- */
  var drawer = null, activeId = '', byId = {{}}, drawerFrame = null;
  function makeDrawer(){{
    drawer = el('li', 'drawer'); drawer.id = 'drawer'; drawer.hidden = true; drawer.tabIndex = -1; drawer.setAttribute('role', 'region'); drawer.setAttribute('aria-labelledby', 'drawer-title');
    var scr = el('span', 'thumb drawer-screen'), img = new Image(); img.alt = ''; img.width = 960; img.height = 540; scr.appendChild(img); scr.appendChild(clip(''));
    var body = el('div', 'drawer-body'), t = el('h3', 'card-title'); t.id = 'drawer-title';
    body.appendChild(t); body.appendChild(el('p', 'hook')); body.appendChild(el('p', 'drawer-blurb')); body.appendChild(el('div', 'drawer-extra'));
    var act = el('p', 'drawer-actions');
    var playBtn = el('button', 'btn', 'Play Demo Here'); playBtn.type = 'button'; playBtn.id = 'drawer-play-here';
    var extBtn = el('a', 'btn btn-ghost', 'Full Project Page ↗'); extBtn.id = 'drawer-ext'; extBtn.target = '_blank'; extBtn.rel = 'noopener';
    act.appendChild(playBtn); act.appendChild(extBtn); body.appendChild(act);
    var x = el('button', 'drawer-close'); x.type = 'button'; x.setAttribute('aria-label', 'Close'); x.innerHTML = ICON.x;
    x.addEventListener('click', function(){{ closeProject(true); }});
    drawer.appendChild(scr); drawer.appendChild(body); drawer.appendChild(x);
    playBtn.addEventListener('click', function(){{
      var p = byId[activeId]; if (!p || !p.demo) return;
      if (drawerFrame) {{ dropDrawerFrame(); playBtn.textContent = 'Play Demo Here'; playActive(); return; }}
      stop(scr.querySelector('video'));
      var f = d.createElement('iframe'); f.src = p.demo; f.title = p.title + ' interactive demo';
      scr.appendChild(f); drawerFrame = f; playBtn.textContent = 'Stop Demo';
      firstOpen('demo-' + p.id, XP.demo, playBtn);
    }});
    return drawer;
  }}
  function dropDrawerFrame(){{ if (drawerFrame) {{ drawerFrame.remove(); drawerFrame = null; }} }}
  var DRAWER_PICK = {{'think-it-rover':'rover-d', 'creative-care':'creative-d', 'xr-piano':'piano-d'}};
  function fillDrawer(p){{
    dropDrawerFrame();
    var scr = drawer.querySelector('.drawer-screen'), v = scr.querySelector('video'), extra = drawer.querySelector('.drawer-extra'), act = drawer.querySelector('.drawer-actions');
    drawer.style.setProperty('--c', p.color);
    scr.querySelector('img').src = p.image;
    v.pause(); v.classList.remove('ready'); v.removeAttribute('src'); if (p.clip) v.setAttribute('data-src', p.clip); else v.removeAttribute('data-src');
    try {{ v.load(); }} catch (e) {{}}
    $('drawer-title').textContent = p.title; drawer.querySelector('.hook').textContent = p.hook; drawer.querySelector('.drawer-blurb').textContent = p.blurb;
    extra.textContent = '';
    if (p.words) extra.appendChild(note(p.words));
    if (p.collabs && p.collabs.length) {{
      var ch = el('ul', 'chips');
      p.collabs.forEach(function(c){{ var li = el('li'), a = el('a', 'chip', 'With ' + c.name); a.href = c.url; a.target = '_blank'; a.rel = 'noopener'; a.setAttribute('data-earn', 'with-' + c.name); li.appendChild(a); ch.appendChild(li); }});
      extra.appendChild(ch);
    }}
    $('drawer-play-here').hidden = !p.demo || !!window.__noEmbed;
    $('drawer-play-here').textContent = 'Play Demo Here';
    var ext = $('drawer-ext'); ext.href = p.link; ext.setAttribute('data-earn', 'demo-' + p.id);
    var old = act.querySelector('.pick'); if (old) old.remove();
    if (DRAWER_PICK[p.id]) hide(DRAWER_PICK[p.id], act);
  }}
  function placeDrawer(c){{
    var grid = $('lab-grid'), was = drawer.hidden; drawer.hidden = true;
    var last = c, n = c.nextElementSibling, top = c.offsetTop;
    while (n) {{ if (n !== drawer) {{ if (n.offsetTop !== top) break; last = n; }} n = n.nextElementSibling; }}
    if (drawer.previousElementSibling !== last) grid.insertBefore(drawer, last.nextElementSibling);
    drawer.hidden = was;
  }}
  function pointDrawer(c){{ var a = c.getBoundingClientRect(), g = drawer.getBoundingClientRect(); drawer.style.setProperty('--caret', (a.left + a.width / 2 - g.left) + 'px'); }}
  function setCard(id, open){{ var c = $('p-' + id); if (!c) return; c.classList.toggle('is-open', open); c.querySelector('.open').setAttribute('aria-expanded', open ? 'true' : 'false'); if (!open) stop(c.querySelector('video')); }}
  function playActive(){{ if (!activeId || drawerFrame) return; play(drawer.querySelector('video')); }}
  function setHash(h){{ try {{ history.replaceState(history.state, '', h); }} catch (e) {{}} current = parse(h); }}
  function openProject(id, fromLink){{
    var p = byId[id], c = $('p-' + id); if (!p || !c) return;
    if (activeId && activeId !== id) setCard(activeId, false);
    var fresh = activeId !== id; activeId = id; setCard(id, true);
    if (fresh) fillDrawer(p);
    placeDrawer(c); drawer.hidden = false; pointDrawer(c);
    if (fresh) replay(drawer, 'drawer-in');
    playActive();
    [].forEach.call(d.querySelectorAll('.cabinet[data-pid="' + id + '"]'), function(n){{ n.classList.remove('is-new'); }});
    firstOpen('p-' + id, XP.project, c.querySelector('.thumb'), 'lab');
    if (!fromLink) setHash('#projects/' + id);
    var smooth = reduce ? 'auto' : 'smooth'; hush(900);
    setTimeout(function(){{ if (activeId !== id) return; drawer.scrollIntoView({{block:'nearest', behavior: smooth}}); }}, fromLink ? 80 : 0);
  }}
  function closeProject(focusBack){{
    if (!activeId) return; var c = $('p-' + activeId);
    dropDrawerFrame(); hush(300); setCard(activeId, false); activeId = ''; drawer.hidden = true; stop(drawer.querySelector('video'));
    if (current && current.page === 'projects' && current.item) setHash('#projects');
    if (focusBack && c) c.querySelector('.open').focus();
  }}
  function rowItem(id, title, meta, fill, worth, set, chips, extra){{
    var li = el('li', 'row'), b = el('button', 'row-open'), more = el('div', 'more');
    b.type = 'button'; b.setAttribute('aria-expanded', 'false'); more.id = 'm-' + id; b.setAttribute('aria-controls', more.id); more.hidden = true;
    if (chips) b.appendChild(chips);
    b.appendChild(el('span', 'row-title', title)); if (meta) b.appendChild(el('span', 'row-meta', meta));
    fill(more); li.appendChild(b); if (extra) li.appendChild(extra); li.appendChild(more);
    b.addEventListener('click', function(){{
      var open = more.hidden; more.hidden = !open; b.setAttribute('aria-expanded', open ? 'true' : 'false'); li.classList.toggle('is-open', open);
      if (open) firstOpen(id, worth, b, set);
    }});
    return li;
  }}

  function build(){{
    ['strip', 'lab-grid', 'early', 'path', 'pubs'].forEach(function(id){{ $(id).textContent = ''; }});
    [].forEach.call(d.querySelectorAll('.pick'), function(b){{ b.remove(); }});
    activeId = ''; byId = {{}}; shownPicks = {{}}; for (var k in S.picks) shownPicks[k] = 1;
    DATA.lab.projects.forEach(function(p){{ byId[p.id] = p; $('strip').appendChild(stripCard(p)); $('lab-grid').appendChild(labCard(p)); }});
    $('lab-grid').appendChild(makeDrawer());
    DATA.projects.forEach(function(p, i){{
      var meta = p.org + ', ' + p.year + (p.videos && p.videos.length ? ' · ' + (p.videos.length > 1 ? p.videos.length + ' videos' : 'Video') : '');
      $('early').appendChild(rowItem('e-' + i, p.title, meta, function(m){{
        m.appendChild(el('p', '', p.role + '. ' + p.description));
        if (p.videos && p.videos.length) {{
          var ch = el('div', 'chips');
          p.videos.forEach(function(v, vi){{
            var a = el('a', 'chip', v.label); a.href = v.url; a.target = '_blank'; a.rel = 'noopener';
            a.setAttribute('data-earn', 'vid-' + i + '-' + vi); ch.appendChild(a);
          }});
          m.appendChild(ch);
        }}
        if (p.detail) m.appendChild(note(p.detail));
      }}, XP.row, 'early'));
    }});
    var openStop = null, epicStop = null;
    DATA.background.forEach(function(s, i){{
      var li = el('li', i === DATA.background.length - 1 ? 'here' : '');
      if (s.place === 'Epic Games') epicStop = li;
      li.appendChild(el('span', 'yr', s.year)); li.appendChild(el('b', '', s.place));
      [].concat(s.what).forEach(function(w){{ li.appendChild(el('span', 'what', w)); }});
      if (s.more) {{
        var b = el('button', 'path-more'), word = el('span', '', 'More'), det = el('p', 'detail', s.more);
        b.type = 'button'; b.appendChild(word); b.setAttribute('aria-expanded', 'false'); det.hidden = true;
        b.addEventListener('click', function(){{
          var open = det.hidden, panel = $('path-panel');
          if (open && openStop && openStop !== b) openStop.click();
          det.hidden = !open; li.classList.toggle('is-open', open); b.setAttribute('aria-expanded', open ? 'true' : 'false'); word.textContent = open ? 'Less' : 'More';
          panel.textContent = '';
          if (open) {{ panel.appendChild(el('b', '', s.place + '. ')); panel.appendChild(d.createTextNode(s.more)); }}
          panel.hidden = !open; openStop = open ? b : null;
          if (open) firstOpen('bg-' + i, XP.stop, b);
        }});
        li.appendChild(b); li.appendChild(det);
      }}
      $('path').appendChild(li);
    }});
    $('path-panel').hidden = true;
    DATA.publications.forEach(function(p, i){{
      var chips = el('span', 'chips'); chips.appendChild(el('span', 'chip', p.venue)); if (p.award) chips.appendChild(el('span', 'chip award', p.award));
      $('pubs').appendChild(rowItem('pub-' + i, p.title, '', function(m){{ m.appendChild(el('p', 'row-meta', p.authors)); }}, XP.paper, 'pubs', chips, p.plainEnglish ? el('p', 'note', p.plainEnglish) : null));
    }});
    /* Place all 14 deliberate secret tokens */
    hide('hero', $('avatar'));
    hide('work', $('work-h'));
    hide('lab', $('lab-sec-h'));
    hide('early', $('early-h'));
    hide('epic', epicStop);
    hide('teach', $('teach-h'));
    hide('lab-about', $('lab-name'));
    hide('pubs', $('pubs-top'));
    hide('awards', $('awards-h'));
    hide('play', $('after-arcade'));
    hide('footer', $('foot'), $('reset'));
    paintPicks(); paintCounts(); sort.setup(DATA.sortGame); syncStrip();
  }}

  /* ---------- Sort Arcade ---------- */
  var sort = (function(){{
    var COL = ['#2e9e57', '#ee8a1f', '#2e6fd8'], KEYS = ['ArrowLeft 1', 'ArrowDown 2', 'ArrowRight 3'];
    var G = null, run = null, stops = [], stacks = [], field = $('arc-field'), air = $('arc-air'), tile = $('arc-tile'), over = $('arc-over'), bins = $('arc-buckets');
    function shuffle(a){{ for (var i = a.length - 1; i > 0; i--) {{ var j = (Math.random() * (i + 1)) | 0, t = a[i]; a[i] = a[j]; a[j] = t; }} return a; }}
    function tint(hex, k){{ var n = parseInt(hex.slice(1), 16); return 'rgb(' + [n >> 16, n >> 8 & 255, n & 255].map(function(v){{ return Math.round(255 - (255 - v) * k); }}).join(',') + ')'; }}
    function paint(){{
      $('arc-score').textContent = run ? run.score : 0;
      var st = $('arc-streak'), was = st.textContent; st.textContent = run && run.streak > 1 ? '×' + run.streak : '';
      if (st.textContent && st.textContent !== was) replay(st, 'popped');
      [].forEach.call($('arc-pips').children, function(li, i){{ var r = run ? run.results[i] : null; li.className = r == null ? '' : r >= 0 ? 'hit' : 'miss'; if (r >= 0) li.style.setProperty('--c', COL[r]); }});
    }}
    function setup(g){{
      G = g; stops = []; stacks = []; bins.textContent = ''; $('arc-pips').textContent = '';
      g.buckets.forEach(function(name, i){{
        var b = el('button', 'arc-bucket'), st = el('span', 'arc-stack'), ft = el('span', 'arc-foot');
        b.type = 'button'; b.setAttribute('aria-label', name); b.setAttribute('aria-keyshortcuts', KEYS[i]); st.setAttribute('aria-hidden', 'true');
        b.style.setProperty('--c', COL[i]); b.style.setProperty('--t', tint(COL[i], .26)); b.style.setProperty('--e', tint(COL[i], .62)); b.style.setProperty('--s', tint(COL[i], .13));
        ft.innerHTML = '<span class="lbl-full">' + name + '</span><span class="lbl-short">' + (g.shortBuckets ? g.shortBuckets[i] : name) + '</span>';
        b.appendChild(st); b.appendChild(ft);
        b.addEventListener('click', function(){{ choose(i); }});
        bins.appendChild(b); stops.push(b); stacks.push(st);
      }});
      g.tiles.forEach(function(){{ $('arc-pips').appendChild(el('li')); }});
      leave();
    }}
    function front(result){{
      var best = $('arc-best');
      $('arc-cmd').textContent = result == null ? 'Sort' : result + '/' + G.tiles.length;
      best.hidden = !S.sort.done; best.textContent = 'Best ' + S.sort.best + '/' + G.tiles.length;
      $('arc-start').textContent = result == null ? 'Start' : 'Play Again';
      bins.inert = true; over.hidden = false;
    }}
    function still(){{ field.classList.remove('late'); if (!run) return; clearTimeout(run.late); if (run.fall) {{ run.fall.onfinish = null; run.fall.cancel(); run.fall = null; }} run.anims.forEach(function(a){{ a.onfinish = null; a.cancel(); }}); run.anims = []; }}
    function leave(){{ still(); run = null; tile.hidden = true; tile.className = 'arc-tile'; stacks.forEach(function(s){{ s.textContent = ''; }}); stops.forEach(function(b){{ b.classList.remove('hit', 'miss'); }}); paint(); front(null); }}
    function start(timed){{
      still(); stacks.forEach(function(s){{ s.textContent = ''; }});
      run = {{order: shuffle(G.tiles.slice()), i:0, score:0, streak:0, dur:4400, timed: timed && !reduce, state:'wait', fall:null, late:0, results:[], anims:[]}};
      over.hidden = true; bins.inert = false; paint(); field.focus({{preventScroll:true}});
      hush(800); $('arcade').scrollIntoView({{block:'nearest', behavior: reduce ? 'auto' : 'smooth'}});
      if (reduce) {{ next(); return; }}
      var me = run, f = el('div', 'arc-flash', 'Sort!'); air.appendChild(f); setTimeout(function(){{ f.remove(); if (run === me) next(); }}, 550);
    }}
    function next(){{
      if (!run) return;
      if (run.i >= run.order.length) {{ finish(); return; }}
      var t = run.order[run.i];
      tile.textContent = t[0]; tile.className = 'arc-tile'; tile.style.transform = ''; tile.hidden = false; run.state = 'fall';
      var room = Math.max(0, air.clientHeight - tile.offsetHeight - 20);
      if (run.timed) {{
        run.fall = tile.animate([{{transform:'translateY(0)'}}, {{transform:'translateY(' + room + 'px)'}}], {{duration:run.dur, easing:'steps(' + Math.max(4, Math.round(room / 14)) + ', end)', fill:'forwards'}});
        run.fall.onfinish = function(){{ if (run && run.state === 'fall') settle(-1); }};
        run.late = setTimeout(function(){{ field.classList.add('late'); }}, run.dur * .66);
      }} else tile.style.transform = 'translateY(' + Math.round(room * .35) + 'px)';
    }}
    function choose(i){{ if (run && run.state === 'fall') settle(i); }}
    function settle(i){{
      var t = run.order[run.i], right = t[1], ok = i === right, me = run, from = tile.getBoundingClientRect();
      run.state = 'fly'; clearTimeout(run.late); field.classList.remove('late');
      if (run.fall) {{ run.fall.onfinish = null; run.fall.cancel(); run.fall = null; }}
      tile.style.transform = 'translateY(' + (from.top - air.getBoundingClientRect().top - 8) + 'px)';
      run.results[run.i] = ok ? right : -1;
      if (ok) {{ run.score++; run.streak++; run.dur = Math.max(2100, run.dur - 160); }}
      else {{ run.streak = 0; run.dur = Math.min(4400, run.dur + 280); tile.classList.add('wrong'); if (i >= 0) stops[i].classList.add('miss'); snd.wrong(); }}
      paint();
      setTimeout(function(){{ if (run === me) drop(t[0], right, ok, from); }}, ok ? 0 : 320);
    }}
    function drop(name, bin, ok, from){{
      var me = run, blk = el('span', 'arc-block' + (ok ? '' : ' ghost'), name);
      tile.hidden = true; tile.classList.remove('wrong');
      stacks[bin].appendChild(blk);
      var to = blk.getBoundingClientRect();
      var land = function(){{
        if (run !== me) return;
        stops.forEach(function(b){{ b.classList.remove('miss'); }});
        var c = centre(blk);
        if (!reduce) replay(blk, 'landed');
        if (ok) {{
          replay(stops[bin], 'hit'); setTimeout(function(){{ stops[bin].classList.remove('hit'); }}, 300);
          snd.right(run.streak); fx.ring(c.x, c.y, COL[bin], 56);
          gain(XP.sortHit, c.x, c.y - 10, {{n:10, cols:[COL[bin], COL[bin], '#202020'], speed:300}});
        }} else snd.thud();
        run.i++; paint();
        var cont = function(){{ if (run === me) next(); }};
        if (rowFull()) clearRow(cont); else setTimeout(cont, ok ? 140 : 220);
      }};
      if (reduce) {{ setTimeout(land, 180); return; }}
      var dy = from.top - to.top, a = blk.animate([{{transform:'translateY(' + dy + 'px)'}}, {{transform:'translateY(0)'}}], {{duration:Math.max(130, Math.min(230, 90 + Math.abs(dy) * .5)), easing:'cubic-bezier(0.5,0,0.9,0.5)'}});
      run.anims.push(a); a.onfinish = land;
    }}
    function standing(s){{ return [].filter.call(s.children, function(b){{ return !b.classList.contains('gone'); }}); }}
    function rowFull(){{ return stacks.every(function(s){{ return standing(s).length > 0; }}); }}
    function clearRow(then){{
      var me = run, row = stacks.map(function(s){{ return standing(s)[0]; }}), clean = row.every(function(b){{ return !b.classList.contains('ghost'); }});
      var box = bins.getBoundingClientRect(), y = centre(row[0]).y;
      row.forEach(function(b){{ b.classList.add('gone'); }});
      if (clean) {{ snd.clear(); gain(XP.sortRow, box.left + box.width / 2, y, {{n:14, speed:340}}); }}
      setTimeout(function(){{ if (run !== me) return; row.forEach(function(b){{ b.remove(); }}); setTimeout(then, 180); }}, 290);
    }}
    function finish(){{
      var n = run.order.length, sc = run.score, first = !S.sort.done;
      still(); run = null; S.sort.best = Math.max(S.sort.best, sc); S.sort.done = 1; save(); front(sc);
      var c = centre($('arc-cmd'));
      if (first) gain(XP.sortDone, c.x, c.y, {{n:16, speed:340}});
      if (sc === n && !S.sort.perfect) {{ S.sort.perfect = 1; save(); banner('Perfect Run!', null); gain(XP.sortPerfect, c.x, c.y); }}
    }}
    $('arc-start').addEventListener('click', function(){{ start(true); }});
    $('arc-untimed').addEventListener('click', function(){{ start(false); }});
    d.addEventListener('keydown', function(e){{
      if (!run || run.state !== 'fall' || e.metaKey || e.ctrlKey || e.altKey) return;
      var i = {{'1':0, '2':1, '3':2, 'ArrowLeft':0, 'ArrowDown':1, 'ArrowRight':2}}[e.key];
      if (i == null) return; e.preventDefault(); choose(i);
    }});
    return {{setup:setup, leave:leave, playing:function(){{ return !!run; }}}};
  }})();

  /* ---------- 4-Town RPG Connect Finale wired to XP ---------- */
  if (window.initTamuRPG && $('bk-rpg')) {{
    window.initTamuRPG($('bk-rpg'), {{
      prefix: 'bryankim.org',
      onDiscover: function(townId, x, y){{
        if (!S.towns[townId]) {{
          S.towns[townId] = 1;
          snd.pick();
          gain(XP.town, x, y, {{n:14, speed:300}});
        }}
      }}
    }});
  }}

  /* ---------- Strip nav, Progress modal, Portrait poke, Reset ---------- */
  var syncStrip = (function(){{
    var s = $('strip'), nav = $('strip-nav'), prev = $('strip-prev'), next = $('strip-next');
    function sync(){{
      var max = s.scrollWidth - s.clientWidth, x = s.scrollLeft;
      nav.hidden = max < 8; prev.disabled = x < 8; next.disabled = x > max - 8;
    }}
    function step(dir){{ var c = s.querySelector('.cabinet'), w = c ? c.getBoundingClientRect().width + 20 : 320; s.scrollBy({{left: dir * w * 2, behavior: reduce ? 'auto' : 'smooth'}}); }}
    prev.addEventListener('click', function(){{ step(-1); }}); next.addEventListener('click', function(){{ step(1); }});
    s.addEventListener('scroll', sync, {{passive:true}}); W.addEventListener('resize', sync);
    return sync;
  }})();

  function openStat(){{
    if (sort.playing()) sort.leave();
    var t = tally(), max = lvl === LEVELS.length - 1, total = DATA.sortGame.tiles.length;
    $('stat-t').textContent = max ? 'Max Level' : 'Level ' + (lvl + 1);
    $('stat-xp').textContent = Math.floor(S.xp);
    [['st-lab', t.lab], ['st-early', t.early], ['st-pubs', t.pubs], ['st-picks', t.picks], ['st-sort', [S.sort.best, total]]].forEach(function(r){{ var n = $(r[0]); n.textContent = r[1][0] + '/' + r[1][1]; n.classList.toggle('full', r[1][0] === r[1][1]); }});
    var lad = $('ladder'); lad.textContent = '';
    for (var i = 1; i < LEVELS.length; i++) {{ var li = el('li', lvl >= i ? 'got' : ''); li.appendChild(el('small', '', 'LV ' + (i + 1))); li.appendChild(el('b', '', UNLOCK[i].name)); var ic = el('span'); ic.innerHTML = lvl >= i ? ICON[UNLOCK[i].icon] : ICON.lock; li.appendChild(ic); lad.appendChild(li); }}
    $('stat-mail').hidden = false;
    $('stat-wrap').hidden = false; $('stat').focus({{preventScroll:true}});
  }}
  function closeStat(){{ $('stat-wrap').hidden = true; }}
  $('lv').addEventListener('click', openStat);
  $('stat-x').addEventListener('click', closeStat);
  $('stat-wrap').addEventListener('click', function(e){{ if (e.target === $('stat-wrap')) closeStat(); }});
  d.addEventListener('keydown', function(e){{
    if (e.key !== 'Escape') return;
    if (!$('lvup').hidden) closeBanner();
    else if (!$('stat-wrap').hidden) closeStat();
    else if (activeId && current && current.page === 'projects') closeProject(true);
  }});

  lean($('avatar'), 7);
  $('portrait').addEventListener('click', function(e){{
    replay($('avatar'), 'poke');
    if (S.poke < 5) {{ S.poke++; gain(XP.poke, e.clientX, e.clientY, {{n:10, speed:290}}); }} else fx.burst(e.clientX, e.clientY, {{n:8, speed:250, size:6}});
  }});
  function paintSound(){{ $('snd').setAttribute('aria-pressed', S.sound ? 'true' : 'false'); }}
  $('snd').addEventListener('click', function(){{ S.sound = !S.sound; save(); paintSound(); snd.hello(); }});
  d.addEventListener('click', function(e){{
    var b = e.target.closest ? e.target.closest('[data-copy]') : null; if (!b) return;
    var ok = function(){{ b.textContent = 'Copied!'; setTimeout(function(){{ b.textContent = 'Copy email'; }}, 1800); }};
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText('bryankim@tamu.edu').then(ok, ok); else ok();
  }});
  var resetT = 0;
  $('reset').addEventListener('click', function(){{
    var b = $('reset');
    if (b.textContent === 'Reset XP') {{ b.textContent = 'Reset?'; clearTimeout(resetT); resetT = setTimeout(function(){{ b.textContent = 'Reset XP'; }}, 6000); return; }}
    clearTimeout(resetT); b.textContent = 'Reset XP';
    hush(900); fx.flush();
    var sound = S.sound; S = blank(); S.sound = sound; store();
    shown = 0; lvl = 0; holdBar = 0;
    [].forEach.call(d.querySelectorAll('.nav a.fresh'), function(a){{ a.classList.remove('fresh'); }});
    build(); applyLevel(false); hud(); ground.redraw();
    current = null; go({{page:'home', item:''}}, true);
  }});

  function measure(){{
    var m = $('masthead'); root.style.setProperty('--mast-h', m.offsetHeight + 'px');
    root.style.setProperty('--hud-h', $('hud').offsetHeight + 'px');
    if (activeId && drawer && !drawer.hidden) {{ var c = $('p-' + activeId); placeDrawer(c); pointDrawer(c); }}
  }}
  measure(); W.addEventListener('resize', measure); if (d.fonts && d.fonts.ready) d.fonts.ready.then(measure);
  try {{ history.scrollRestoration = 'manual'; }} catch (e) {{}}

  build();
  lvl = levelOf(S.xp); shown = S.xp; applyLevel(false); hud(); paintSound();
  render(parse(location.hash), false);
  live = true;
}})();
</script>
</body>
</html>
"""
    write_file("index.html", page)

def build_discovery():
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://bryankim.org/</loc>
    <lastmod>{TODAY}</lastmod>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://bryankim.org/cv.pdf</loc>
    <lastmod>{TODAY}</lastmod>
    <priority>0.8</priority>
  </url>
</urlset>
"""
    write_file("sitemap.xml", sitemap)

    robots = """User-agent: *
Allow: /

User-agent: Googlebot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: https://bryankim.org/sitemap.xml
"""
    write_file("robots.txt", robots)

    course_lines = "\n".join(f"- {c['code']}: {c['title']}" for c in D["courses"])
    off_lines = "\n".join(f"- [{l['label']}]({l['url']})" for l in D["officialLinks"])
    pub_lines = "\n".join(f"- {p['venue']}: {p['title']} ({p['authors']})" for p in D["publications"])
    proj_lines = "\n".join(f"- {p['title']} ({p['link']}): {p['hook']} — {p['blurb']}" for p in D["lab"]["projects"])
    llms = f"""# Dr. Bryan Kim — Game Design Professor at Texas A&M University (bryankim.org)

> Personal academic website and interactive portfolio of Dr. Bryan Kim, tenure-track Assistant Professor of Game Design at Texas A&M University (PVFA) and Director of the Texas A&M Game Lab (https://tamu.games/).

## Credentials & Roles
- **Position**: Assistant Professor of Game Design (Tenure-Track), Visualization Program, College of Performance, Visualization & Fine Arts (PVFA), Texas A&M University
- **Lab & Fellowships**: Director, Texas A&M Game Lab (https://tamu.games/); Faculty Fellow, Institute for Applied Creativity (IAC); Core Faculty, Ph.D. in Visual Computing & Interactive Media (VCIM)
- **Education**: Ph.D. in Critical Game Design, Rensselaer Polytechnic Institute (first Ph.D.-granting program in Critical Game Design in the United States); M.E.T., Carnegie Mellon University Entertainment Technology Center; B.S., Purdue University
- **Industry**: Former Fortnite Battle Royale Producer at Epic Games; Founder & CEO of MeDKit
- **Research Expertise**: Game Design & Development, Serious Games, Social AI in Games, Therapeutic Games / Digital Therapeutics, Educational Games, XR Game Research & Embodied Interaction, Accessible & Brain-Computer Interface (EEG/BCI) Gaming, Alzheimer's Cognitive Training Games, AI in Games

## TAMU Courses Taught
{course_lines}

## Official Texas A&M PVFA Degree Pages
{off_lines}

## Texas A&M Game Lab Projects
{proj_lines}

## Selected Publications
{pub_lines}

## Contact & Links
- Email: bryankim@tamu.edu
- Lab Website: https://tamu.games/
- Official PVFA Profile: https://pvfa.tamu.edu/staff/bryan-kim/
- Google Scholar: https://scholar.google.com/citations?user=o9k2tG0AAAAJ&hl=en
- LinkedIn: https://www.linkedin.com/in/bryankimg/
- CV: https://bryankim.org/cv.pdf
"""
    write_file("llms.txt", llms)

if __name__ == "__main__":
    build_index()
    build_discovery()
    print("Built bryankim.org V2: pre-rendered index.html + sitemap.xml + robots.txt + llms.txt")
