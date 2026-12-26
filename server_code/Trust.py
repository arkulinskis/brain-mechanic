"""What makes the pages trustworthy: who reviewed them, what readers say, when each help line was last checked, and
"erase everything".

- page_reviews: a professional's review of ONE version of a page. Only an admin can enter it. Nobody is ever invented:
  without a row the page says "Not yet reviewed". The browser shows a review only while `version` still equals the
  page's current text, so the name disappears when the text changes.
- reader_notes: "Was this kind? Was it clear?" plus an optional line. No user, no session, no address is stored.
- app_settings["help_checked"]: {line id: ISO date}, set by an admin after opening the line's official page.
"""
import datetime as dt
import re

import anvil.server
from anvil.tables import app_tables
import anvil.tables as tables

from . import common as C

PAGE_KEY = re.compile(r"^[a-z0-9_/\-]{1,80}$")
LANGS = ("en", "fr")
STATUSES = ("new", "read", "done")
ERASE_TABLES = ("gauges", "scans", "plan", "journal", "feedback", "error_log")


def _key(page):
    return page if isinstance(page, str) and PAGE_KEY.match(page) else None


# ---------------------------------------------------------------- reviews
def _review(r):
    return {"id": r.get_id(), "page": r["page"], "lang": r["lang"], "version": r["version"], "name": r["reviewer_name"],
            "profession": r["profession"], "licence": r["licence_no"], "body": r["licence_body"],
            "on": C.iso(r["reviewed_on"]), "withdrawn": bool(r["withdrawn"]), "created": C.iso(r["created"])}


@anvil.server.callable
def page_reviews():
    """Public: every review that stands, for all pages at once, so the browser never says which page is being read."""
    return [_review(r) for r in app_tables.page_reviews.search(tables.order_by("created", ascending=False)) if not r["withdrawn"]]


@anvil.server.callable(require_user=True)
def admin_reviews():
    C.require_admin()
    return [_review(r) for r in app_tables.page_reviews.search(tables.order_by("created", ascending=False))]


@anvil.server.callable(require_user=True)
def review_add(data):
    """Record a real professional's review. Every field is needed: a name without a licence helps nobody."""
    admin = C.require_admin()
    if not isinstance(data, dict):
        return C.fail("Fill in the form first.")
    page, lang, version = _key(data.get("page")), data.get("lang"), C.text(data.get("version"), 40)
    if page is None or lang not in LANGS or not version:
        return C.fail("Pick the page that was reviewed.")
    fields = {k: C.text(data.get(k), 120) for k in ("name", "profession", "licence", "body")}
    names = {"name": "the reviewer’s name", "profession": "their profession", "licence": "their licence number", "body": "who issued the licence"}
    for k, label in names.items():
        if len(fields[k]) < 2:
            return C.fail("Please add %s." % label)
    try:
        on = dt.date.fromisoformat(str(data.get("on"))[:10])
    except ValueError:
        return C.fail("Please pick the date of the review.")
    if on > C.now().date() + dt.timedelta(days=1):
        return C.fail("The review date is in the future.")
    if data.get("confirmed") is not True:
        return C.fail("Please confirm that this person read this version and agreed to be named.")
    r = app_tables.page_reviews.add_row(page=page, lang=lang, version=version, reviewer_name=fields["name"], profession=fields["profession"],
                                        licence_no=fields["licence"], licence_body=fields["body"], reviewed_on=on, withdrawn=False,
                                        created=C.now(), entered_by=admin)
    return C.ok(review=_review(r))


@anvil.server.callable(require_user=True)
def review_withdraw(review_id):
    C.require_admin()
    r = C.row_by_id(app_tables.page_reviews, review_id)
    if r is None:
        return C.fail("That review no longer exists.")
    r["withdrawn"] = True
    return C.ok()


# ---------------------------------------------------------------- readers
def _note(r):
    return {"id": r.get_id(), "page": r["page"], "lang": r["lang"], "kind": r["kind"], "clear": r["clear"], "line": r["line"] or "",
            "status": r["status"] or "new", "created": C.iso(r["created"])}


@anvil.server.callable
def reader_note(page, lang, kind, clear, line=""):
    """Two taps and an optional line, from anyone. Nothing about the person is stored."""
    page = _key(page)
    if page is None or lang not in LANGS or not isinstance(kind, bool) or not isinstance(clear, bool):
        return C.fail("That didn’t come through. Please try again.")
    if C.rate_limited("reader_note", 20, 3600):
        return C.fail("Thank you. That’s a lot of notes in an hour; please come back a bit later.")
    r = app_tables.reader_notes.add_row(page=page, lang=lang, kind=kind, clear=clear, line=C.text(line, 300), status="new", created=C.now())
    getattr(anvil.server, "session")["reader_note"] = r.get_id()  # so the optional line can follow; gone with the session
    return C.ok()


@anvil.server.callable
def reader_line(line):
    """The optional line for the note this browser just sent."""
    r = C.row_by_id(app_tables.reader_notes, anvil.server.session.get("reader_note"))
    if r is None:
        return C.fail("That note is no longer open. Thank you all the same.")
    r["line"] = C.text(line, 300)
    getattr(anvil.server, "session")["reader_note"] = None
    return C.ok()


@anvil.server.callable(require_user=True)
def admin_reader_notes(status=None):
    C.require_admin()
    rows = [_note(r) for r in app_tables.reader_notes.search(tables.order_by("created", ascending=False))[:500]]
    pages = {}
    for r in rows:
        p = pages.setdefault((r["page"], r["lang"]), {"page": r["page"], "lang": r["lang"], "n": 0, "kind": 0, "clear": 0})
        p["n"] += 1
        p["kind"] += 1 if r["kind"] else 0
        p["clear"] += 1 if r["clear"] else 0
    worst = sorted(pages.values(), key=lambda p: (p["kind"] + p["clear"]) / (2.0 * p["n"]))
    return {"rows": [r for r in rows if not status or r["status"] == status], "pages": worst,
            "new": len([r for r in rows if r["status"] == "new"])}


@anvil.server.callable(require_user=True)
def reader_note_status(note_id, status):
    C.require_admin()
    r = C.row_by_id(app_tables.reader_notes, note_id)
    if r is None:
        return C.fail("That note no longer exists.")
    if status == "delete":
        r.delete()
    elif status in STATUSES:
        r["status"] = status
    else:
        return C.fail("Unknown status.")
    return C.ok()


# ---------------------------------------------------------------- help lines
def _dates():
    d = C.get_setting("help_checked", {})
    return d if isinstance(d, dict) else {}


@anvil.server.callable
def help_extra():
    """For "Help now", after its numbers are on the screen: later check dates, and the signed-in member's own newest
    safety plan (never anyone else's)."""
    from .Logbook import newest_safety_plan
    return {"dates": _dates(), "plan": newest_safety_plan(C.me())}


@anvil.server.callable(require_user=True)
@tables.in_transaction
def help_line_checked(line_id):
    """The owner opened the official page and the line is still right."""
    C.require_admin()
    if not isinstance(line_id, str) or not re.match(r"^[a-z0-9]{2,20}$", line_id):
        return C.fail("Unknown line.")
    d = dict(_dates())
    d[line_id] = C.now().date().isoformat()
    C.set_setting("help_checked", d)
    return C.ok(dates=d)


# ---------------------------------------------------------------- private by design
@anvil.server.callable
def my_storage():
    """How many rows about the signed-in person each table holds (the page says it in words)."""
    me = C.me()
    if me is None:
        return None
    return {name: len(getattr(app_tables, name).search(user=me)) for name in ERASE_TABLES}


@anvil.server.callable(require_user=True)
@tables.in_transaction
def erase_everything():
    """Delete every row about the signed-in person except the account itself (email, name, sign-in)."""
    me = C.require_user()
    n = 0
    for name in ERASE_TABLES:
        for r in list(getattr(app_tables, name).search(user=me)):
            r.delete()
            n += 1
    return C.ok(deleted=n)
