import datetime
import json

from anvil import *
from anvil.js import window

from ._anvil_designer import AdminTemplate
from ... import bm, state, trust

TABS = ["overview", "reviews", "lines", "readers", "usage", "feedback", "users", "demo"]
LOOK_AGAIN = 90  # days after which a help line should be opened again


class Admin(AdminTemplate):
    """#admin/<tab>: overview numbers (counts only: admins never see logbook contents), the review desk, when each help line was last checked, what readers said, usage of each check, the old feedback inbox, users (admin / active switches) and the demo data.
    Each tab is its own address, so the browser's back button works."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        self.tab = args[0] if args and args[0] in TABS else "overview"
        self._filter = "new"
        parts = {"reviews": self.reviews_part, "lines": self.lines_part, "readers": self.readers_part, "overview": self.overview_part, "usage": self.usage_part, "feedback": self.feedback_part,
                 "users": self.users_part, "demo": self.demo_part}
        tabs = {"reviews": self.tab_reviews, "lines": self.tab_lines, "readers": self.tab_readers, "overview": self.tab_overview, "usage": self.tab_usage, "feedback": self.tab_feedback,
                "users": self.tab_users, "demo": self.tab_demo}
        for name in TABS:
            parts[name].visible = name == self.tab
            tabs[name].classes["on"] = name == self.tab
        self.feedback_panel.add_event_handler("x-changed", self._feedback_changed)
        self.reviews_panel.add_event_handler("x-changed", lambda **e: self._reviews())
        self.readers_panel.add_event_handler("x-changed", lambda **e: self._readers())
        getattr(self, "_" + self.tab)()

    # ---- overview
    def _overview(self):
        d = state.call("admin_overview")
        self.s_users.text, self.s_admins.text = str(d["users"]), str(d["admins"])
        self.s_admins_label.text = "admin" if d["admins"] == 1 else "admins"
        self.s_feedback.text = str(d["feedback_new"])
        self.s_scans.text, self.s_gauges.text = str(d["scans"]), str(d["gauges"])
        self.s_plan.text, self.s_journal.text = str(d["plan"]), str(d["journal"])
        self.demo_line.text = "Demo data is %s (%d demo people). Manage it in the Demo data tab." % (
            d["demo"]["state"], d["demo"]["counts"].get("users", 0))

    # ---- reviews: only a real, licensed person, for one version of one page
    def _reviews(self):
        trust.forget_reviews()
        self._pages = {(k, lang): t for k, t, lang in trust.pages()}
        self.r_page.items = [("%s%s (#%s)" % (t, ", in French" if lang == "fr" else "", ("fr/" if lang == "fr" else "") + k), "%s|%s" % (lang, k)) for (k, lang), t in self._pages.items()]
        rows, good = [], set()
        for r in state.call("admin_reviews") or []:
            now = r["version"] == trust.version(r["page"], r["lang"])
            stands = not r["withdrawn"]
            if stands and now:
                good.add((r["page"], r["lang"]))
            rows.append({"id": r["id"], "title": self._pages.get((r["page"], r["lang"]), r["page"]) + (", in French" if r["lang"] == "fr" else ""), "stands": stands,
                         "who": "%s, %s, licence %s (%s), %s" % (r["name"], r["profession"], r["licence"], r["body"], r["on"]),
                         "state": "Withdrawn" if not stands else "Shown on the page" if now else "The text changed since: no longer shown. Ask for a new review."})
        self.reviews_panel.items = rows
        self.reviews_line.text = "%d of %d pages carry a review of their current text." % (len(good), len(self._pages))

    @handle("r_save", "click")
    def r_save_click(self, **event_args):
        lang, _, page = str(self.r_page.selected_value or "|").partition("|")
        d = {"page": page, "lang": lang, "version": trust.version(page, lang) if page else "", "name": self.r_name.text, "profession": self.r_profession.text,
             "licence": self.r_licence.text, "body": self.r_body.text, "on": str(self.r_on.date or ""), "confirmed": bool(self.r_confirm.checked)}
        if state.call("review_add", d) is not None:
            state.toast("The page now shows this review", "ok")
            self.r_confirm.checked = False
            self._reviews()

    # ---- help lines
    def _lines(self):
        extra = state.call("help_extra") or {}
        window.BMHelp.setDates(json.dumps(extra.get("dates") or {}))
        today, rows = datetime.date.today(), []
        for i in json.loads(window.BMHelp.list()):
            y, m, d = (int(x) for x in i["checked"].split("-"))
            i["old"] = (today - datetime.date(y, m, d)).days > LOOK_AGAIN
            rows.append(i)
        rows.sort(key=lambda i: i["checked"])
        self.lines_panel.items = rows
        old = len([i for i in rows if i["old"]])
        self.lines_line.text = "%d lines. %s" % (len(rows), "%d were last checked more than %d days ago." % (old, LOOK_AGAIN) if old else "All checked in the last %d days." % LOOK_AGAIN)

    # ---- readers
    def _readers(self):
        d: dict = state.call("admin_reader_notes") or {"rows": [], "pages": [], "new": 0}
        say = lambda ok, a, b: a if ok else b
        self.readers_panel.items = [{"id": r["id"], "line": r["line"], "status": r["status"],
                                     "head": "#%s%s: %s, %s (%s)" % ("fr/" if r["lang"] == "fr" else "", r["page"], say(r["kind"], "kind", "not quite kind"), say(r["clear"], "clear", "not quite clear"), r["created"][:10])}
                                    for r in d["rows"]]
        self.readers_line.text = "%s, %d new." % (state.plural(len(d["rows"]), "note"), d["new"]) if d["rows"] else "Nobody has written yet."
        self.worst_panel.items = bm.lis(["#%s%s: kind %d of %d, clear %d of %d" % ("fr/" if p["lang"] == "fr" else "", p["page"], p["kind"], p["n"], p["clear"], p["n"]) for p in d["pages"][:8]])

    # ---- usage
    def _usage(self):
        d = state.call("admin_usage")
        scans = bm.by_id("scans")
        self.usage_panel.items = [{"head": True, "name": "Check", "month": "Runs " + d["month"], "all": "Runs all time", "saved": "Saved", "demo": "Demo"}] + \
            [{"name": scans.get(r["scan_id"], {}).get("n", r["scan_id"]), "month": r["month"], "all": r["all"], "saved": r["saved"], "demo": r["demo"]}
             for r in d["rows"]]

    # ---- feedback
    def _feedback(self):
        d = state.call("list_feedback", None)
        self._fb = d
        items = [i for i in d["items"] if self._filter == "all" or i["status"] == self._filter]
        self.feedback_panel.items = items
        self.no_feedback.visible = not items
        labels = {"new": "New", "read": "Read", "done": "Done", "all": "All"}
        for key, el in (("new", self.f_new), ("read", self.f_read), ("done", self.f_done), ("all", self.f_all)):
            n = len(d["items"]) if key == "all" else d["counts"].get(key, 0)
            el.text = "%s (%d)" % (labels[key], n)
            el.role = ["seg", "on"] if key == self._filter else ["seg"]

    def _set_filter(self, value):
        self._filter = value
        self._feedback()

    @handle("f_new", "click")
    def f_new_click(self, **event_args):
        self._set_filter("new")

    @handle("f_read", "click")
    def f_read_click(self, **event_args):
        self._set_filter("read")

    @handle("f_done", "click")
    def f_done_click(self, **event_args):
        self._set_filter("done")

    @handle("f_all", "click")
    def f_all_click(self, **event_args):
        self._set_filter("all")

    def _feedback_changed(self, **event_args):
        self._feedback()

    # ---- users
    def _users(self, query=None):
        d = state.call("list_users", query or None)
        self.users_panel.items = d["users"]
        self.users_count.text = state.plural(d["total"], "person", "people")

    @handle("search_box", "pressed_enter")
    def search_box_pressed_enter(self, **event_args):
        self._users(self.search_box.text)

    @handle("search_button", "click")
    def search_button_click(self, **event_args):
        self._users(self.search_box.text)

    # ---- demo data
    def _demo(self):
        d = state.call("admin_overview")["demo"]
        counts = ", ".join("%s %s" % (v, k) for k, v in d["counts"].items())
        self.demo_status.text = "Status: %s · %s" % (d["state"], counts)
        self.demo_load_button.text = "Reload demo data" if d["state"] == "loaded" else "Load demo data"

    @handle("demo_load_button", "click")
    def demo_load_button_click(self, **event_args):
        if confirm("Demo people and content are added (any old demo rows are replaced).", title="Load the demo data?",
                   buttons=[("Cancel", False), ("Load", True)], role="app-dialog"):
            if state.call("demo_load"):
                state.toast("Done", "ok")
                self._demo()

    @handle("demo_remove_button", "click")
    def demo_remove_button_click(self, **event_args):
        if confirm("Every demo row is deleted. Real data stays.", title="Remove the demo data?",
                   buttons=[("Cancel", False), ("Remove", True)], role="app-dialog"):
            if state.call("demo_remove"):
                state.toast("Done", "ok")
                self._demo()
