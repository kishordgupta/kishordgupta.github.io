from pathlib import Path
import re

ROOT = Path('.')


def add_style_override(path: Path, css: str, marker: str) -> None:
    text = path.read_text(encoding='utf-8')
    if marker not in text:
        if '</style>' not in text:
            raise SystemExit(f'No style block found in {path}')
        text = text.replace('</style>', css + '\n  </style>', 1)
    path.write_text(text, encoding='utf-8')


def add_utility_bar(path: Path) -> None:
    text = path.read_text(encoding='utf-8')
    if 'class="cau-utility"' not in text:
        utility = '''\n  <div class="cau-utility" role="note">\n    <div class="container">\n      <span>Personal faculty website</span>\n      <a href="https://www.cau.edu/" target="_blank" rel="noopener">Affiliated with Clark Atlanta University</a>\n    </div>\n  </div>'''
        text = text.replace('<body>', '<body>' + utility, 1)
    path.write_text(text, encoding='utf-8')


def add_disclaimer(path: Path, class_name: str) -> None:
    text = path.read_text(encoding='utf-8')
    disclaimer = 'Personal faculty website; not an official Clark Atlanta University publication.'
    if disclaimer not in text:
        pattern = rf'(<div class="{re.escape(class_name)}">)(.*?)(</div>)'
        replacement = rf'\1\2<br><span class="personal-disclaimer">{disclaimer}</span>\3'
        text, count = re.subn(pattern, replacement, text, count=1, flags=re.DOTALL)
        if count != 1:
            raise SystemExit(f'Could not add disclaimer to {path}')
    path.write_text(text, encoding='utf-8')


index_css = r'''

    /* CAU_BRAND_THEME_V1 */
    :root {
      --bg: #f4f4f2;
      --surface: #ffffff;
      --surface-soft: #eceeed;
      --text: #171717;
      --muted: #5c6267;
      --line: #d4d6d7;
      --navy: #000000;
      --navy-2: #333F48;
      --accent: #C8102E;
      --accent-soft: #f9e7ea;
      --teal: #333F48;
      --shadow: 0 14px 34px rgba(0, 0, 0, .10);
      --radius: 3px;
    }

    body {
      color: var(--text);
      background: var(--bg);
      font-family: "Gill Sans", "Gill Sans MT", Calibri, Arial, sans-serif;
    }
    h1, h2, h3, .brand-mark, .grant-card::before, .project-number, .book-title {
      font-family: Baskerville, "Baskerville Old Face", "Palatino Linotype", Georgia, serif;
    }
    .cau-utility {
      color: #fff;
      background: var(--accent);
      font-size: .72rem;
      font-weight: 800;
      letter-spacing: .11em;
      text-transform: uppercase;
    }
    .cau-utility .container {
      min-height: 32px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
    }
    .cau-utility a { color: #fff; text-decoration: none; }
    .cau-utility a:hover, .cau-utility a:focus-visible { text-decoration: underline; text-underline-offset: 3px; }

    header {
      background: rgba(0, 0, 0, .97);
      border-top: 0;
      border-bottom: 1px solid #4c4c4c;
      backdrop-filter: blur(14px);
    }
    .nav-wrap { min-height: 78px; }
    .brand { letter-spacing: .01em; }
    .brand-mark {
      width: 44px;
      height: 44px;
      color: #fff;
      background: var(--accent);
      border: 2px solid #fff;
      border-radius: 0;
      box-shadow: 6px 6px 0 #333F48;
      font-weight: 700;
    }
    .brand small { color: #d6d8d9; }
    nav a {
      color: #fff;
      border-radius: 0;
      letter-spacing: .025em;
    }
    nav a:hover, nav a:focus-visible {
      color: #fff;
      background: var(--accent);
    }
    .menu-btn {
      color: #fff;
      background: transparent;
      border: 1px solid #fff;
      border-radius: 0;
    }

    .hero {
      color: #fff;
      background: linear-gradient(112deg, #000 0%, #000 59%, #333F48 59%, #333F48 100%);
      border-bottom: 8px solid var(--accent);
      padding: 96px 0 88px;
    }
    .hero::before {
      content: "";
      position: absolute;
      top: 0;
      right: 11%;
      width: 150px;
      height: 100%;
      background: rgba(200, 16, 46, .23);
      transform: skewX(-12deg);
      transform-origin: top;
      pointer-events: none;
    }
    .hero::after {
      opacity: .22;
      background-image: linear-gradient(rgba(255,255,255,.05) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.05) 1px, transparent 1px);
      background-size: 48px 48px;
    }
    .eyebrow {
      width: fit-content;
      margin-bottom: 22px;
      padding: 8px 12px;
      color: #fff;
      background: var(--accent);
      letter-spacing: .12em;
    }
    .eyebrow::before { display: none; }
    h1 { font-weight: 700; letter-spacing: -.02em; }
    .hero-location, .hero-copy { color: #e2e4e5; }
    .btn {
      border-radius: 0;
      font-size: .82rem;
      letter-spacing: .055em;
      text-transform: uppercase;
    }
    .btn-primary { color: #fff; background: var(--accent); }
    .btn-primary:hover { background: #9f0d25; }
    .btn-secondary { color: #fff; border-color: #fff; background: transparent; }
    .btn-secondary:hover { background: #333F48; }
    .hero-panel {
      color: #000;
      background: rgba(255,255,255,.98);
      border: 0;
      border-top: 10px solid var(--accent);
      border-radius: 0;
      box-shadow: 18px 18px 0 rgba(0,0,0,.28);
      backdrop-filter: none;
    }
    .hero-portrait {
      border: 5px solid var(--accent);
      border-radius: 0;
      box-shadow: 10px 10px 0 #333F48;
    }
    .hero-panel h2 { color: #000; font-family: Baskerville, "Baskerville Old Face", Georgia, serif; }
    .focus-item { color: #333F48; }
    .focus-item::before {
      background: var(--accent);
      border-radius: 0;
      box-shadow: none;
    }
    .mini-stat {
      border-top: 4px solid var(--accent);
      border-radius: 0;
      background: #333F48;
    }
    .mini-stat span { color: #e2e4e5; }

    main section { border-bottom: 1px solid var(--line); }
    main section:nth-child(even) { background: #fff; }
    .section-head { position: relative; padding-top: 19px; }
    .section-head::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      width: 82px;
      height: 6px;
      background: var(--accent);
    }
    .kicker { color: var(--accent); }
    h2 { color: #000; font-weight: 700; }
    .card,
    .timeline-item,
    .project,
    .opportunity {
      border-radius: 0;
    }
    .card {
      border: 1px solid var(--line);
      border-top: 5px solid var(--accent);
      box-shadow: 8px 8px 0 rgba(51,63,72,.08);
    }
    .card h3, .timeline-item h3, .project h3 { color: #000; }
    .tag {
      color: #fff;
      background: var(--accent);
      border-radius: 0;
    }
    .degree .year, .timeline-meta, .grant-card::before { color: var(--accent); }
    .timeline::before { background: var(--accent); }
    .timeline-item::before {
      background: var(--accent);
      border-radius: 0;
      box-shadow: 0 0 0 1px var(--accent);
    }
    .grant-card .amount { color: #000; }
    .project { border-left: 7px solid var(--accent); box-shadow: 8px 8px 0 rgba(51,63,72,.08); }
    .project-number {
      color: #fff;
      background: var(--accent);
      border-radius: 0;
      box-shadow: 6px 6px 0 #333F48;
    }
    .pill {
      color: #333F48;
      background: #f0f1f1;
      border: 1px solid #c7c9ca;
      border-radius: 0;
    }
    .publication-card a, .service-item a { color: var(--accent); }
    .teaching-summary {
      color: #3e1119;
      background: var(--accent-soft);
      border-left-color: var(--accent);
      border-radius: 0;
    }
    .opportunity {
      color: #fff;
      background: #000;
      border: 0;
      border-top: 8px solid var(--accent);
      box-shadow: 10px 10px 0 #333F48;
    }
    .opportunity .tag { color: #fff; background: var(--accent); }
    .service-label { color: var(--accent); }

    footer {
      color: #d9dbdc;
      background: #000;
      border-top: 8px solid var(--accent);
    }
    footer a { color: #fff; text-decoration-color: var(--accent); text-underline-offset: 3px; }
    .personal-disclaimer { display: inline-block; margin-top: 7px; color: #fff; font-weight: 700; }

    @media (max-width: 1040px) {
      nav { background: #000; border: 1px solid #5d5d5d; border-top: 5px solid var(--accent); border-radius: 0; }
    }
    @media (max-width: 720px) {
      .cau-utility .container { min-height: 42px; align-items: flex-start; flex-direction: column; gap: 1px; padding-block: 7px; }
      .hero::before { right: -45px; width: 110px; }
      .hero-panel { box-shadow: 10px 10px 0 rgba(0,0,0,.28); }
    }
'''

linkedin_css = r'''

    /* CAU_BRAND_THEME_V1 */
    :root {
      --bg: #f4f4f2;
      --surface: #ffffff;
      --surface-soft: #eceeed;
      --text: #171717;
      --muted: #5c6267;
      --line: #d4d6d7;
      --navy: #000000;
      --navy-2: #333F48;
      --accent: #C8102E;
      --accent-soft: #f9e7ea;
      --teal: #333F48;
      --linkedin: #C8102E;
      --shadow: 0 14px 34px rgba(0,0,0,.10);
      --radius: 3px;
    }
    body {
      color: var(--text);
      background: var(--bg);
      font-family: "Gill Sans", "Gill Sans MT", Calibri, Arial, sans-serif;
    }
    h1, h2, h3, .brand-mark { font-family: Baskerville, "Baskerville Old Face", "Palatino Linotype", Georgia, serif; }
    .cau-utility {
      color: #fff;
      background: var(--accent);
      font-size: .72rem;
      font-weight: 800;
      letter-spacing: .11em;
      text-transform: uppercase;
    }
    .cau-utility .container {
      min-height: 32px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
    }
    .cau-utility a { color: #fff; text-decoration: none; }
    .cau-utility a:hover, .cau-utility a:focus-visible { text-decoration: underline; text-underline-offset: 3px; }

    header.site-header {
      background: rgba(0,0,0,.97);
      border-bottom: 1px solid #4c4c4c;
    }
    .nav-wrap { min-height: 78px; }
    .brand-mark {
      width: 44px;
      height: 44px;
      color: #fff;
      background: var(--accent);
      border: 2px solid #fff;
      border-radius: 0;
      box-shadow: 6px 6px 0 #333F48;
    }
    .brand small { color: #d6d8d9; }
    nav a { color: #fff; border-radius: 0; letter-spacing: .025em; }
    nav a:hover, nav a:focus-visible, nav a[aria-current="page"] { color: #fff; background: var(--accent); }
    .menu-btn { border-radius: 0; border-color: #fff; }

    .hero {
      background: linear-gradient(112deg, #000 0%, #000 61%, #333F48 61%, #333F48 100%);
      border-bottom: 8px solid var(--accent);
    }
    .hero::before {
      content: "";
      position: absolute;
      top: 0;
      right: 12%;
      width: 145px;
      height: 100%;
      background: rgba(200,16,46,.23);
      transform: skewX(-12deg);
      pointer-events: none;
    }
    .eyebrow {
      width: fit-content;
      padding: 8px 12px;
      color: #fff;
      background: var(--accent);
    }
    .eyebrow::before { display: none; }
    h1 { font-weight: 700; letter-spacing: -.02em; }
    .btn { border-radius: 0; font-size: .82rem; letter-spacing: .055em; text-transform: uppercase; }
    .btn-primary { color: #fff; background: var(--accent); }
    .btn-primary:hover { background: #9f0d25; }
    .btn-secondary { color: #fff; border-color: #fff; background: transparent; }

    .section-head { position: relative; padding-top: 19px; }
    .section-head::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      width: 82px;
      height: 6px;
      background: var(--accent);
    }
    .kicker { color: var(--accent); }
    h2 { color: #000; font-weight: 700; }
    .linkedin-list::before { background: var(--accent); }
    .linkedin-post::before {
      background: var(--accent);
      border-radius: 0;
      box-shadow: 0 0 0 6px var(--bg), 0 0 0 7px var(--accent);
    }
    .linkedin-date { color: var(--accent); }
    .linkedin-content {
      border: 1px solid var(--line);
      border-top: 5px solid var(--accent);
      border-radius: 0;
      box-shadow: 8px 8px 0 rgba(51,63,72,.08);
    }
    .linkedin-content h3 { color: #000; }
    .linkedin-meta { color: #333F48; }
    .linkedin-badge { background: var(--accent); border-radius: 0; }
    .linkedin-link { color: var(--accent); }
    .source-note { border-left-color: var(--accent); border-radius: 0; }

    footer {
      color: #d9dbdc;
      background: #000;
      border-top: 8px solid var(--accent);
    }
    footer a { color: #fff; text-decoration-color: var(--accent); text-underline-offset: 3px; }
    .personal-disclaimer { display: inline-block; margin-top: 7px; color: #fff; font-weight: 700; }

    @media (max-width: 1040px) {
      nav { background: #000; border: 1px solid #5d5d5d; border-top: 5px solid var(--accent); border-radius: 0; }
    }
    @media (max-width: 720px) {
      .cau-utility .container { min-height: 42px; align-items: flex-start; flex-direction: column; gap: 1px; padding-block: 7px; }
      .hero::before { right: -45px; width: 110px; }
    }
'''

course_css = r'''

/* CAU_BRAND_THEME_V1 */
:root {
  --navy: #C8102E;
  --navy-deep: #333F48;
  --rule: #C8102E;
  --ink: #171717;
  --muted: #5c6267;
  --border: #9ba0a3;
  --row: #f3f3f1;
  --row-strong: #e6e8e8;
  --paper: #ffffff;
  --screen: #e4e5e5;
}
body {
  font-family: Baskerville, "Baskerville Old Face", "Palatino Linotype", Georgia, serif;
}
.screen-toolbar,
.running-head,
h2,
h3,
table,
button {
  font-family: "Gill Sans", "Gill Sans MT", Calibri, Arial, sans-serif;
}
.screen-toolbar {
  color: #fff;
  background: rgba(0,0,0,.98);
  border-top: 6px solid #C8102E;
  box-shadow: 0 3px 12px rgba(0,0,0,.28);
}
.screen-toolbar a {
  padding: 5px 7px;
  color: #fff;
  border-radius: 0;
}
.screen-toolbar a:hover,
.screen-toolbar a:focus {
  color: #fff;
  background: #C8102E;
  text-decoration: none;
}
.screen-toolbar button {
  color: #fff;
  border: 1px solid #fff;
  border-radius: 0;
}
.screen-toolbar button:hover,
.screen-toolbar button:focus { background: #C8102E; }
.page {
  border-top: 8px solid #C8102E;
  box-shadow: 10px 10px 0 rgba(51,63,72,.15);
}
.running-head {
  color: #000;
  border-bottom: 2px solid #C8102E;
  letter-spacing: .075em;
}
.course-title {
  color: #000;
  border-bottom: 4px solid #C8102E;
  font-family: Baskerville, "Baskerville Old Face", "Palatino Linotype", Georgia, serif;
}
.course-subtitle { color: #333F48; }
h2, h3 { color: #000; }
h2 {
  padding-left: 10px;
  border-left: 5px solid #C8102E;
}
a { color: #C8102E; }
thead th {
  color: #fff;
  background: #333F48;
  border-top: 3px solid #C8102E;
}
.metadata th {
  color: #C8102E;
  background: #eeeeec !important;
}
.page-footer { color: #C8102E; font-weight: 700; }
.submission-gate {
  padding: 8px 10px;
  color: #fff;
  background: #333F48;
  border-left: 6px solid #C8102E;
}
@media screen and (max-width: 900px) {
  .page { box-shadow: none; border-top-width: 6px; }
}
'''

index = ROOT / 'index.html'
linkedin = ROOT / 'linkedin.html'
course = ROOT / 'computer-vision-course.html'

for required in (index, linkedin, course):
    if not required.exists():
        raise SystemExit(f'Missing required file: {required}')

add_style_override(index, index_css, 'CAU_BRAND_THEME_V1')
add_style_override(linkedin, linkedin_css, 'CAU_BRAND_THEME_V1')
add_style_override(course, course_css, 'CAU_BRAND_THEME_V1')

add_utility_bar(index)
add_utility_bar(linkedin)
add_disclaimer(index, 'source-note')
add_disclaimer(linkedin, 'footer-note')

# Brand-color browser chrome.
for page in (index, linkedin):
    text = page.read_text(encoding='utf-8')
    text = text.replace('<meta name="theme-color" content="#091528">', '<meta name="theme-color" content="#C8102E">')
    page.write_text(text, encoding='utf-8')

course_text = course.read_text(encoding='utf-8')
if '<meta name="theme-color"' not in course_text:
    course_text = course_text.replace(
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n  <meta name="theme-color" content="#C8102E">',
        1,
    )
course_text = course_text.replace(
    '<div class="toolbar-title">Computer Vision Course Syllabus</div>',
    '<div class="toolbar-title">Clark Atlanta University · Computer Vision Course Syllabus</div>',
    1,
)
course.write_text(course_text, encoding='utf-8')

# Personal monogram favicon using CAU-inspired colors without reproducing the university logo.
favicon = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="KDG monogram">\n  <rect width="64" height="64" fill="#C8102E"/>\n  <rect x="6" y="6" width="52" height="52" fill="none" stroke="#ffffff" stroke-width="2"/>\n  <text x="32" y="39" text-anchor="middle" fill="#ffffff" font-family="Baskerville, Georgia, serif" font-size="22" font-weight="700">KDG</text>\n</svg>\n'''
(ROOT / 'favicon.svg').write_text(favicon, encoding='utf-8')

readme = ROOT / 'README.md'
if readme.exists():
    readme_text = readme.read_text(encoding='utf-8')
    if '## Visual theme' not in readme_text:
        readme_text += '''\n\n## Visual theme\n\nThe site uses a Clark Atlanta University-inspired visual system based on the official PMS 186 red (`#C8102E`), dark gray (`#333F48`), black, Baskerville, and Gill Sans. It is a personal faculty website and does not reproduce the official university logo or seal.\n'''
    readme.write_text(readme_text, encoding='utf-8')
