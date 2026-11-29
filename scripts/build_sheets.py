"""Build the weekly Fridge Sheet pages from scripts/fridge_sheets.json.

Run from the repository root:  python3 scripts/build_sheets.py
A week's sheet goes live on the Saturday before its Monday (Chicago time),
so families can print it for the weekend. Future weeks stay hidden.
Writes fridge-sheet/week-YYYY-MM-DD.html, fridge-sheet/index.html, and adds
published weeks to sitemap.xml.
"""
import json
import os
import sys
from datetime import date, datetime, timedelta
from html import escape
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from page_shell import head, foot, SITE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "fridge-sheet")

CSS = """<style>
.fs-bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0 18px}
.fs-nav{display:flex;justify-content:space-between;gap:10px;margin:14px 0;font-weight:800}
.fs-sheet{background:#fff;width:100%;max-width:816px;aspect-ratio:8.5/11;margin:0 auto;box-shadow:0 10px 30px rgba(0,0,0,.12);
 border-radius:6px;padding:34px 38px;box-sizing:border-box;display:flex;flex-direction:column;gap:14px;font-size:14px;line-height:1.35;color:#2b2a33}
.fs-head{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid var(--w);padding-bottom:8px}
.fs-title{font:800 30px "Fraunces",Georgia,serif;margin:0;line-height:1}
.fs-title span{color:var(--w)}
.fs-week{text-align:right;font-weight:800;font-size:15px}
.fs-week small{display:block;color:var(--w);font-size:13px;text-transform:uppercase;letter-spacing:.06em}
.fs-days{width:100%;border-collapse:collapse;flex:1}
.fs-days th{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#6b6872;text-align:left;padding:0 6px 3px}
.fs-days td{border-top:1.5px solid #e4dccb;padding:5px 6px;vertical-align:top}
.fs-days td.d{width:72px;font-weight:800}
.fs-days td.d small{display:block;font-weight:600;color:#6b6872}
.fs-days td.p{border-left:1.5px dashed #e4dccb}
.fs-days td.m{width:30%;border-left:1.5px dashed #e4dccb}
.fs-note{display:inline-block;background:var(--w);color:#fff;border-radius:999px;font-size:11px;font-weight:800;padding:1px 8px}
.fs-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.fs-box{border:2px solid #e4dccb;border-radius:12px;padding:10px 12px}
.fs-box h3{font:800 13px "Nunito",sans-serif;text-transform:uppercase;letter-spacing:.06em;color:var(--w);margin:0 0 4px}
.fs-box p{margin:0}
.fs-ans{display:inline-block;transform:rotate(180deg);color:#6b6872;font-size:12px;margin-top:6px}
.fs-checks{display:flex;gap:6px;margin-top:6px;font-size:11px;font-weight:800;color:#6b6872}
.fs-checks i{display:block;width:18px;height:18px;border:2px solid var(--w);border-radius:5px;margin:2px auto 0}
.fs-checks span{text-align:center}
.fs-foot{display:flex;justify-content:space-between;font-size:12px;color:#6b6872;border-top:1.5px solid #e4dccb;padding-top:6px}
.fs-arch{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px}
@media (max-width:700px){.fs-sheet{aspect-ratio:auto;padding:20px}.fs-grid{grid-template-columns:1fr}}
@media print{
 @page{size:letter;margin:0.4in}
 .fs-sheet{box-shadow:none;max-width:none;width:100%;height:10.1in;aspect-ratio:auto;padding:0;border-radius:0}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
</style>
"""


def today():
    if os.environ.get("FEED_DATE"):
        return datetime.strptime(os.environ["FEED_DATE"], "%Y-%m-%d").date()
    return datetime.now(ZoneInfo("America/Chicago")).date()


def fmt(d, year=False):
    s = d.strftime("%b %-d")
    return s + (d.strftime(", %Y") if year else "")


def week_range(mon):
    sun = mon + timedelta(days=6)
    return f"{fmt(mon)} to {fmt(sun, True)}"


def sheet_html(w):
    mon = date.fromisoformat(w["monday"])
    rows = []
    for i in range(7):
        d = mon + timedelta(days=i)
        note = w["notes"].get(d.isoformat())
        rows.append(
            f'<tr><td class="d">{d.strftime("%A")}<small>{fmt(d)}</small></td>'
            f'<td class="p">{f"<span class=fs-note>{escape(note)}</span>" if note else ""}</td><td class="m"></td></tr>'
        )
    checks = "".join(f"<span>{d}<i></i></span>" for d in ["M", "T", "W", "T", "F", "S", "S"])
    q, a = w["joke"]
    act_t, act_d = w["activity"]
    return f"""<div class="fs-sheet" style="--w:{w['color']}">
  <div class="fs-head"><p class="fs-title">The Fridge <span>Sheet</span></p>
    <div class="fs-week"><small>{escape(w['theme'])}</small>Week of {week_range(mon)}</div></div>
  <table class="fs-days"><thead><tr><th>Day</th><th>Plans and to-dos</th><th>Dinner</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
  <div class="fs-grid">
    <div class="fs-box"><h3>Dinner-table question</h3><p>{escape(w['question'])}</p></div>
    <div class="fs-box"><h3>Joke of the week</h3><p>{escape(q)}</p><span class="fs-ans">{escape(a)}</span></div>
    <div class="fs-box"><h3>Family challenge</h3><p>{escape(w['challenge'])}</p><div class="fs-checks">{checks}</div></div>
    <div class="fs-box"><h3>Weekend activity: {escape(act_t)}</h3><p>{escape(act_d)}</p></div>
  </div>
  <div class="fs-box"><h3>Helper job of the week</h3><p>{escape(w['helper'])}</p></div>
  <div class="fs-foot"><span>A new Fridge Sheet every week at fridgepaper.co/fridge-sheet</span><span>Free for personal and classroom use</span></div>
</div>"""


def page_for(w, prev_w, next_w):
    mon = date.fromisoformat(w["monday"])
    path = f"fridge-sheet/week-{w['monday']}.html"
    title = f"Free Weekly Family Planner Printable: Week of {week_range(mon)} | FridgePaper"
    desc = (f"This week's free Fridge Sheet ({w['theme']}): a printable family week planner with a dinner "
            f"column, a dinner-table question, a joke, a family challenge and a weekend activity.")
    nav = '<div class="fs-nav no-print">'
    nav += f'<a href="week-{prev_w["monday"]}.html">‹ Week of {fmt(date.fromisoformat(prev_w["monday"]))}</a>' if prev_w else "<span></span>"
    nav += f'<a href="week-{next_w["monday"]}.html">Week of {fmt(date.fromisoformat(next_w["monday"]))} ›</a>' if next_w else '<span>Next week\'s sheet comes out Saturday</span>'
    nav += "</div>"
    body = f"""{CSS}<article class="post" style="max-width:900px">
<div class="no-print">
  <p class="crumbs"><a href="/">Home</a> › <a href="index.html">Fridge Sheet</a></p>
  <h1>The Fridge Sheet: Week of {week_range(mon)}</h1>
  <p>This week's theme is <b>{escape(w['theme'])}</b>. Print it, stick it on the fridge, and fill in the week's plans and dinners together. It has a question for the dinner table, a joke, a family challenge and an easy weekend activity.</p>
  <div class="fs-bar"><button class="btn" type="button" onclick="window.print()">Print this week's sheet</button>
  <a class="btn ghost" href="../tools/chore-board.html">Open the chore board</a></div>
</div>
{nav}
{sheet_html(w)}
{nav}
<div class="no-print">
  <div class="ad-slot no-print" aria-hidden="true"><!-- AD SLOT --></div>
  <h2>How to use the Fridge Sheet</h2>
  <ol><li>Print it on Saturday or Sunday on regular letter paper.</li><li>At dinner, fill in everyone's plans for the week and pick the week's dinners.</li><li>Ask the dinner-table question and read the joke out loud. The answer is printed upside down.</li><li>Check off the family challenge each day you do it.</li><li>Come back next weekend. A new sheet comes out every Saturday.</li></ol>
  <h2>More free printables</h2>
  <ul class="more"><li><a href="index.html">All Fridge Sheets</a></li><li><a href="../printables/weekly-meal-planner.html">Weekly meal planner</a></li><li><a href="../printables/kids-chore-chart.html">Kids chore chart</a></li><li><a href="../printables/index.html">All free printables</a></li></ul>
</div>
</article>
"""
    return path, head(title, desc, path, 1) + body + foot(1)


def index_page(published):
    cur = published[-1]
    mon = date.fromisoformat(cur["monday"])
    cards = "".join(
        f'<a class="card" style="--c:{w["color"]}" href="week-{w["monday"]}.html"><span class="tag">Week of {fmt(date.fromisoformat(w["monday"]))}</span>'
        f'<h3>{escape(w["theme"])}</h3><p>{escape(w["question"])}</p></a>'
        for w in reversed(published)
    )
    path = "fridge-sheet/index.html"
    body = f"""{CSS}<article class="post" style="max-width:900px">
<div class="no-print">
  <p class="crumbs"><a href="/">Home</a> › Fridge Sheet</p>
  <h1>The Fridge Sheet: A Free Family Planner, New Every Week</h1>
  <p>Every Saturday there's a new Fridge Sheet: a one-page family week planner with room for plans and dinners, plus a dinner-table question, a joke, a family challenge and a weekend activity. Print it, put it on the fridge, and plan the week together.</p>
  <h2>This week: {escape(cur['theme'])}</h2>
  <div class="fs-bar"><a class="btn" href="week-{cur['monday']}.html">Open this week's sheet</a><button class="btn ghost" type="button" onclick="window.print()">Print it now</button></div>
</div>
{sheet_html(cur)}
<div class="no-print">
  <div class="ad-slot no-print" aria-hidden="true"><!-- AD SLOT --></div>
  <h2>Past Fridge Sheets</h2>
  <div class="fs-arch">{cards}</div>
  <p class="note" style="margin-top:18px">Tip: bookmark this page. It always shows the newest week.</p>
</div>
</article>
"""
    title = "The Fridge Sheet: Free Printable Family Week Planner, New Every Week | FridgePaper"
    desc = ("A free printable family week planner, new every Saturday: plans, dinners, a dinner-table question, "
            "a joke, a family challenge and a weekend activity on one page.")
    return path, head(title, desc, path, 1) + body + foot(1)


def update_sitemap(paths):
    sm = os.path.join(ROOT, "sitemap.xml")
    with open(sm, encoding="utf-8") as f:
        xml = f.read()
    add = ""
    for p, mod in paths:
        loc = f"{SITE}/{p}"
        if f"<loc>{loc}</loc>" not in xml:
            add += f"<url><loc>{loc}</loc><lastmod>{mod}</lastmod></url>\n"
    if add:
        xml = xml.replace("</urlset>", add + "</urlset>")
        with open(sm, "w", encoding="utf-8") as f:
            f.write(xml)


def main():
    with open(os.path.join(ROOT, "scripts", "fridge_sheets.json"), encoding="utf-8") as f:
        weeks = sorted(json.load(f), key=lambda w: w["monday"])
    t = today()
    published = [w for w in weeks if date.fromisoformat(w["monday"]) - timedelta(days=2) <= t]
    if not published:
        print("No sheet is due yet.")
        return
    os.makedirs(OUT, exist_ok=True)
    stamps = []
    for i, w in enumerate(published):
        prev_w = published[i - 1] if i else None
        next_w = published[i + 1] if i + 1 < len(published) else None
        path, html = page_for(w, prev_w, next_w)
        with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
            f.write(html)
        stamps.append((path, (date.fromisoformat(w["monday"]) - timedelta(days=2)).isoformat()))
    path, html = index_page(published)
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(html)
    stamps.append((path, stamps[-1][1]))
    update_sitemap(stamps)
    queued = len(weeks) - len(published)
    print(f"Published {len(published)} sheet(s), newest week of {published[-1]['monday']}. {queued} still queued.")


if __name__ == "__main__":
    main()
