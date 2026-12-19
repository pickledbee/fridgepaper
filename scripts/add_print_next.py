"""Add (or refresh) the "Print these next" block on each printable page.

Run from the repository root:  python3 scripts/add_print_next.py
The block sits just before the Supplies section, between PRINT-NEXT markers,
so running it again replaces the old block instead of adding a second one.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ITEMS = {
    "kids-chore-chart": ("c-orange", "Kids Chore Chart", "A game-board chore chart for ages 4 to 12."),
    "toddler-chore-chart": ("c-orange", "Toddler Chore Chart", "Five picture chores for ages 2 to 4."),
    "teen-chore-chart": ("c-orange", "Teen Chore Chart", "Real jobs plus a money tracker for teens."),
    "summer-chore-chart": ("c-orange", "Before Screens Checklist", "Chores, reading and outside time before screens."),
    "winter-break-chore-chart": ("c-blue", "Winter Break Chore Chart", "A snowy game-board chart for the holidays."),
    "christmas-break-daily-schedule": ("c-red", "Christmas Break Schedule", "A daily rhythm plus boredom busters."),
    "new-year-family-goals": ("c-purple", "New Year Family Goals", "Set 2027 goals together as a family."),
    "weekly-meal-planner": ("c-green", "Weekly Meal Planner", "Every meal of the week on one page."),
    "grocery-list": ("c-green", "Grocery List", "Sorted by store section, with a budget box."),
    "monthly-budget-planner": ("c-teal", "Monthly Budget Planner", "Plan, spend and compare on one page."),
    "weekly-cleaning-schedule": ("c-red", "Weekly Cleaning Schedule", "One room a day, 15 minutes at a time."),
    "2027-calendar": ("c-red", "2027 Calendar", "Twelve colorful months with US holidays."),
    "homeschool-weekly-planner": ("c-green", "Homeschool Weekly Planner", "Six subjects, five days, one page."),
}

NEXT = {
    "kids-chore-chart": ["toddler-chore-chart", "teen-chore-chart", "winter-break-chore-chart"],
    "toddler-chore-chart": ["kids-chore-chart", "christmas-break-daily-schedule", "weekly-meal-planner"],
    "teen-chore-chart": ["kids-chore-chart", "monthly-budget-planner", "weekly-cleaning-schedule"],
    "summer-chore-chart": ["kids-chore-chart", "teen-chore-chart", "weekly-cleaning-schedule"],
    "winter-break-chore-chart": ["christmas-break-daily-schedule", "new-year-family-goals", "kids-chore-chart"],
    "christmas-break-daily-schedule": ["winter-break-chore-chart", "new-year-family-goals", "weekly-meal-planner"],
    "new-year-family-goals": ["2027-calendar", "monthly-budget-planner", "kids-chore-chart"],
    "weekly-meal-planner": ["grocery-list", "monthly-budget-planner", "weekly-cleaning-schedule"],
    "grocery-list": ["weekly-meal-planner", "monthly-budget-planner", "weekly-cleaning-schedule"],
    "monthly-budget-planner": ["grocery-list", "weekly-meal-planner", "new-year-family-goals"],
    "weekly-cleaning-schedule": ["kids-chore-chart", "weekly-meal-planner", "teen-chore-chart"],
    "2027-calendar": ["new-year-family-goals", "monthly-budget-planner", "weekly-meal-planner"],
    "homeschool-weekly-planner": ["kids-chore-chart", "2027-calendar", "christmas-break-daily-schedule"],
}

CHORE_PAGES = {"kids-chore-chart", "toddler-chore-chart", "teen-chore-chart", "summer-chore-chart", "winter-break-chore-chart"}

START, END = "<!-- PRINT-NEXT -->", "<!-- /PRINT-NEXT -->"


def card(cls, href, tag, title, text):
    return f'<a class="card {cls}" href="{href}"><span class="tag">{tag}</span><h3>{title}</h3><p>{text}</p></a>'


def block(page):
    cards = [card(ITEMS[n][0], f"{n}.html", "Printable", ITEMS[n][1], ITEMS[n][2]) for n in NEXT[page]]
    if page in CHORE_PAGES:
        cards.append(card("c-blue", "../tools/chore-board.html", "Free app", "Family Chore Board",
                          "Kids tap chores on a tablet, earn points and keep streaks."))
    cards.append(card("c-purple", "../fridge-sheet/index.html", "New every week", "This Week's Fridge Sheet",
                      "A free family week planner with a question, a joke and a challenge."))
    return (f'{START}<section class="list no-print"><h2>Print these next</h2><div class="cards">'
            + "".join(cards) + f"</div></section>{END}\n    ")


for page in NEXT:
    path = os.path.join(ROOT, "printables", page + ".html")
    with open(path, encoding="utf-8") as f:
        html = f.read()
    html = re.sub(re.escape(START) + ".*?" + re.escape(END) + r"\n\s*", "", html, flags=re.S)
    marker = '<section class="supplies no-print">'
    assert marker in html, page
    html = html.replace(marker, block(page) + marker, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("updated", page)
