from anvil import *
import anvil.js
from anvil.js import window

from ._anvil_designer import LandingTemplate
from ... import bm, state

# The app's video on the Addanapp YouTube channel (APP_MAKER/youtube/manifest.json), shown in the Watch section.
YT_VIDEO = "u2A2M6fWvww"
# The step-by-step how-to video (APP_MAKER/youtube/watch_both.py), the second frame in the Watch section.
YT_HOWTO = "ZdTpL0uKcfU"
FAQ = [
    ("Is this a diagnosis?", "No. Nobody here is a doctor. Checks show which “warning lights” your answers switch on, so you can decide whether to see a professional. Only a qualified person who meets you can diagnose anything."),
    ("Where does the information come from?", "From official pages such as the WHO, NIMH and the NHS, and from published research. Every page names its sources, and says whether something is a recognised diagnosis or a popular idea. No professional has reviewed the pages yet, and each page says so."),
    ("Who can see what I write?", "Nobody but you. Without an account, your answers are gone when you close the tab, unless you ask to keep them on this device. One tap erases everything."),
    ("What if I’m in crisis?", "Press “Help now” at the top of any page. It shows the free crisis lines for your country. If you might act on thoughts of harming yourself, call your local emergency number now."),
]


class Landing(LandingTemplate):
    """#landing: one question ("What's the noise?") beside a small brass engine to calm, three quiet ways in, four folded
    answers and the two videos. Keep it this short: people come here on a bad day."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.set_control_attr(self.ask_box, "aria-label", "What’s the noise? Say it in your own words")
        state.set_control_attr(self.ask_box, "type", "search")
        self.faq_panel.items = [{"h": q, "ps": [a], "help": "crisis" in q} for q, a in FAQ]
        self._mounted = False
        self.dom_nodes["yt_cover"].addEventListener("click", anvil.js.report_exceptions(self._play))
        self.dom_nodes["yt_cover_howto"].addEventListener("click", anvil.js.report_exceptions(self._play_howto))

    def _play(self, event):
        """Swap the video's cover for YouTube's player (privacy-enhanced); nothing loads from YouTube before this click."""
        self.dom_nodes["yt_frame"].innerHTML = (
            '<iframe src="https://www.youtube-nocookie.com/embed/' + YT_VIDEO + '?autoplay=1&rel=0&playsinline=1" '
            'title="Brain Mechanic video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen '
            'referrerpolicy="strict-origin-when-cross-origin"></iframe>')

    def _play_howto(self, event):
        """Swap the how-to video's cover for YouTube's player (privacy-enhanced); nothing loads from YouTube before this click."""
        self.dom_nodes["yt_frame_howto"].innerHTML = (
            '<iframe src="https://www.youtube-nocookie.com/embed/' + YT_HOWTO + '?autoplay=1&rel=0&playsinline=1" '
            'title="Brain Mechanic how-to video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen '
            'referrerpolicy="strict-origin-when-cross-origin"></iframe>')

    @handle("", "show")
    def form_show(self, **event_args):
        engine = getattr(window, "BMEngine", None)
        if engine and not self._mounted:
            self._mounted = True
            engine.mount(self.dom_nodes["machine"])

    @handle("ask_box", "pressed_enter")
    def ask_box_pressed_enter(self, **event_args):
        self.ask_button_click()

    @handle("ask_button", "click")
    def ask_button_click(self, **event_args):
        bm.open_search((self.ask_box.text or "").strip())
