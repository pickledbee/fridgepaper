# FridgePaper notes

## Pinterest pins

Pins reach Pinterest automatically through RSS feeds, one feed per board, in feeds/.
Pinterest is connected to each feed (Pinterest settings, Import content, Auto-publish).

To add a new pin:
1. Put a 1000 x 1500 PNG in pins/.
2. Add an entry to pins.json with image, board, title, description, link, and optionally date (YYYY-MM-DD).
3. Run: python3 scripts/build_feeds.py
4. Commit pins/, pins.json and feeds/ together.

There are two pin styles. The first style has a serif headline over a colored top band. The second style (files ending -2.png) is made by scripts/make_pins_v2.py from scripts/pins_v2.json, using headless Chrome and the Fredoka fonts: either the on-fridge photo with a colored headline panel, or a numbered tip list. A third style (files ending -3.png, data in scripts/pins_v3.json, run "python3 scripts/make_pins_v2.py pins_v3.json") is a zoomed, tilted close-up of a printable under a big headline. For each new batch, use a different layout or crop than the last pin for the same page.
Pins are released slowly, about 3 a day. A pin whose date is later than today (Chicago time) stays out of the feeds until that day. A GitHub Actions workflow (.github/workflows/daily-pins.yml) runs every morning, rebuilds the feeds with scripts/build_feeds.py, and commits them if they changed. When you add new pins, give them dates after the last date already queued in pins.json, 3 per day, and send seasonal pins out before their season.
Give every pins.json entry a date, so that the pubDate of existing pins never changes when "updated" changes.

Keep each pin's image file name unchanged after it is published. The file name is the item's guid, so renaming it makes Pinterest post it again.
A pin for a new board name creates a new feed file, and that feed must be connected in Pinterest by hand.

The p:domain_verify meta tag in index.html is the Pinterest website claim. Leave it in place.

## Return-visit features

Family Chore Board (tools/chore-board.html): a daily chore app saved in the browser (localStorage key fp-chore-board-v1). Its page is built by scripts/build_pages.py from scripts/parts/chore-board.body.html; edit the part file, then rebuild. scripts/page_shell.py holds the shared head, menu and footer for generated pages.

The Fridge Sheet (fridge-sheet/): a free one-page family week planner, one per week. Weeks are written in scripts/fridge_sheets.json (monday, theme, color, notes for special days, question, joke, challenge, activity, helper). Each week goes live on the Saturday before its Monday, when the daily workflow runs scripts/build_sheets.py, which also adds it to sitemap.xml. Keep at least 4 future weeks queued. When asked to "make more pins", also check the Fridge Sheet queue, add more weeks if fewer than 4 are left, and double-check any holiday dates you add.

Calculators remember their numbers and keep a saved history (assets/calc-history.js). The chore chart maker saves a chart for each child (localStorage key fp-chore-charts). Printable pages have a "Print these next" block made by scripts/add_print_next.py; rerun it after adding a printable, with the new page added to its lists.
