import anvil.server
from anvil import *

from ._anvil_designer import PageFootTemplate
from ... import bm, state, trust

T = {
    "en": {"ask": "Was this page kind and clear?", "kind": "Was it kind?", "clear": "Was it clear?", "yes": "Yes", "no": "Not quite",
           "warn": "A person reads this later. Nobody answers here. Please leave out names and anything about your health.",
           "line": "One line, if you like", "send": "Add the line", "thanks": "Thank you. A person will read it.", "added": "Added. Thank you.", "help": "Need someone now? Help now"},
    "fr": {"ask": "Cette page était-elle bienveillante et claire?", "kind": "Bienveillante?", "clear": "Claire?", "yes": "Oui", "no": "Pas tout à fait",
           "warn": "Une personne lira ceci plus tard. Personne ne répond ici. N’écrivez pas de noms ni rien sur votre santé.",
           "line": "Une ligne, si vous voulez", "send": "Ajouter la ligne", "thanks": "Merci. Une personne le lira.", "added": "Ajouté. Merci.", "help": "Besoin de quelqu’un maintenant? Aide"},
}


class PageFoot(PageFootTemplate):
    """The quiet end of a page: who reviewed it (or, honestly, that nobody has yet), its sources, and "Was this kind?
    Was it clear?" in two taps and an optional line. show(page_key, lang) draws it; the words are in trust.py."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self._page, self._lang, self._a = "", "en", {}

    def show(self, page, lang="en"):
        self._page, self._lang, self._a = page, lang, {}
        t = T[lang]
        for name in ("ask", "kind", "clear", "warn"):
            getattr(self, "t_" + name).text = t[name]
        for b, k in ((self.dom_nodes["kind_yes"], "yes"), (self.dom_nodes["kind_no"], "no"), (self.dom_nodes["clear_yes"], "yes"), (self.dom_nodes["clear_no"], "no")):
            b.textContent = t[k]
        self.dom_nodes["help_link"].textContent = t["help"]
        self.line_box.placeholder = t["line"]
        state.set_control_attr(self.line_box, "aria-label", t["line"])
        state.set_control_attr(self.line_box, "maxlength", 300)
        self.send_button.text = t["send"]
        self.line_part.visible = False
        self.thanks.text = ""
        state.live(self.thanks)
        self._review()
        self.review_timer.interval = 0.4  # reviews arrive after the page is up (one list for all pages, once)

    def _review(self):
        self.review.text = trust.review_line(self._page, self._lang)
        src = trust.sources(self._page, self._lang)
        self.sources_box.visible = bool(src)
        self.sources_cap.text = "Sources : " if self._lang == "fr" else "Sources: "
        self.sources_panel.items = [{"href": u, "text": n + ("; " if k < len(src) - 1 else ".")} for k, (n, u) in enumerate(src)]

    @handle("review_timer", "tick")
    def review_timer_tick(self, **event_args):
        self.review_timer.interval = 0
        if trust.load_reviews():
            self.review.text = trust.review_line(self._page, self._lang)

    def tap(self, event):
        el = event.currentTarget
        what, value = str(el.getAttribute("data-what")), str(el.getAttribute("data-value")) == "1"
        if self._a.get("sent"):
            return
        self._a[what] = value
        for a, b, w in ((self.dom_nodes["kind_yes"], self.dom_nodes["kind_no"], "kind"), (self.dom_nodes["clear_yes"], self.dom_nodes["clear_no"], "clear")):
            if w in self._a:
                a.setAttribute("aria-pressed", "true" if self._a[w] else "false")
                b.setAttribute("aria-pressed", "false" if self._a[w] else "true")
        if "kind" in self._a and "clear" in self._a:
            self._a["sent"] = True
            r = state.call("reader_note", self._page, self._lang, self._a["kind"], self._a["clear"])
            if r is None:
                self._a = {}
                return
            self.thanks.text = T[self._lang]["thanks"]
            self.line_part.visible = True

    @handle("send_button", "click")
    def send_button_click(self, **event_args):
        line = (self.line_box.text or "").strip()
        if line and state.call("reader_line", line) is not None:
            self.thanks.text = T[self._lang]["added"]
            self.line_part.visible = False

    def help_click(self, event):
        bm.crisis()
