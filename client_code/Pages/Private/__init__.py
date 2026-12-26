import json

from anvil import *
from anvil.js import window

from ._anvil_designer import PrivateTemplate
from ... import bm, state

HERE = {"results": "check results", "lights": "the warning lights you ticked", "wo": "your appointment page", "adhd.dump": "a list from the overwhelm reset",
        "adhd.parked": "things you parked for later", "adhd.times": "your time log", "adhd.menu": "your dopamine menu", "adhd.door": "your door list"}
THERE = [("gauges", "daily reading"), ("scans", "saved check result"), ("plan", "plan item"), ("journal", "worksheet"), ("feedback", "message to us"), ("error_log", "error report")]


class Private(PrivateTemplate):
    """#private: what is stored about this person right now, read from the browser and the server (never from a
    promise), the choice to keep things on this device, and one tap that erases both."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.live(self.now_here)
        self.done.visible = False
        self.foot_line.visible = not state.me()
        self._draw()

    def _draw(self):
        kept, tab = json.loads(str(window.BM.storedKeys()))
        names = [HERE.get(k, k) for k in kept + [k for k in tab if k not in kept] if self._filled(k)]
        self.keep_box.checked = bool(window.BM.keeping())
        self.now_here.text = ("In this browser: %s." % self._join(names)) if names else "In this browser: nothing about you."
        rows = state.call("my_storage") if state.me() else None
        if rows is None:
            self.now_there.text = "On our server: nothing about you. You are not signed in."
            self._there = 0
        else:
            self._there = sum(rows.values())
            parts = [state.plural(rows[k], label) for k, label in THERE if rows.get(k)]
            self.now_there.text = "On our server: your email address and name" + (", and " + self._join(parts) if parts else ", nothing else") + "."
        self.erase_button.enabled = bool(names or self._there)

    @staticmethod
    def _filled(key):
        return bm.store(key) not in (None, "", [], {})

    @staticmethod
    def _join(names):
        return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]

    @handle("keep_box", "change")
    def keep_box_change(self, **event_args):
        window.BM.setKeeping(self.keep_box.checked)
        self._draw()

    @handle("erase_button", "click")
    def erase_button_click(self, **event_args):
        if not confirm("Everything you entered in this browser%s will be gone for good.%s" % (
                " and in your logbook" if state.me() else "", " Your account stays." if state.me() else ""),
                title="Erase everything?", buttons=[("Keep it", False), ("Erase everything", True)], role="app-dialog"):
            return
        if state.me() and state.call("erase_everything") is None:
            return
        left = int(window.BM.eraseHere())
        after = state.call("my_storage") if state.me() else None
        self._draw()
        gone = left == 0 and (after is None or not any(after.values()))
        self.done.text = "Done. We looked again and nothing is left." if gone else "Something could not be erased. Please try once more, or write to us."
        self.done.visible = True
