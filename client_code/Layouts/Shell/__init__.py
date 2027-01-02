import datetime

from anvil import *
import anvil.js
from anvil.js import window

from ._anvil_designer import ShellTemplate
from ... import auth, router, state

THEMES = ["auto", "light", "dark"]


class Shell(ShellTemplate):
    """The frame around every page: header (the menu is public: the manual needs no account), one line that says
    nobody here is a doctor, the account menu, the footer, and the phone tab bar (four pages + More) for everyone.
    The "Help now" button is not here: theme/assets/bm-help.js draws it, so it works before and without Anvil. Pages use it with <anvil-form layout="Brain_Mechanic.Layouts.Shell">.

    Anvil keeps ONE Shell while pages come and go, so everything that depends on who is signed in or which page is
    open is drawn in refresh(), which router.show() calls after every page change. Never only in __init__."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.copyright_label.text = "© %d Brain Mechanic" % datetime.date.today().year
        self._outside = anvil.js.report_exceptions(self._close_menu_outside)
        self._keys = anvil.js.report_exceptions(self._key)
        self.refresh("")

    def refresh(self, page):
        me = state.me()
        self.classes.update({"signed-in": bool(me), "signed-out": not me})
        node = anvil.js.get_dom_node(self)
        for c in str(node.className).split():
            if c.startswith("page-"):
                node.classList.remove(c)
        node.classList.add("page-" + (page or "none"))
        self.member_actions.visible = bool(me)
        self.guest_actions.visible = not me and page != "auth"
        french = str(window.location.hash).startswith("#fr")
        self.dom_nodes["plaque_b"].textContent = "Personne ici n’est médecin." if french else "Nobody here is a doctor."
        self.dom_nodes["plaque_t"].textContent = "Pour mieux se comprendre, jamais un avis médical." if french else "For self-reflection, never medical advice."
        for n in ("plaque_b", "plaque_t"):
            self.dom_nodes[n].setAttribute("lang", "fr" if french else "en")
        self.menu.visible = False
        self.sheet.visible = False
        state.set_attr(self.brand, "href", "#landing")  # signed in too: the icon always opens the landing page
        nav = router.nav_for(me)
        self.nav_panel.items = [{"page": p, "label": label, "icon": icon, "on": p == page} for p, label, icon, _ in nav]
        tabs = router.TABS_MEMBER if me else router.TABS_GUEST
        self.tab_panel.items = [{"page": p, "label": label, "icon": icon, "on": p == page} for p, label, icon, _ in nav if p in tabs]
        self.sheet_panel.items = [{"page": p, "label": label, "icon": icon, "on": p == page} for p, label, icon, _ in nav + router.SHEET if p not in tabs]
        self.more_button.classes["on"] = page not in tabs and page != "landing"
        self.sheet_profile.visible = bool(me)
        self.sheet_admin.visible = bool(me and me.get("is_admin"))
        self.sheet_signin.visible = not me
        if me:
            self.avatar_button.text = state.initials(me.get("name"))
            self.menu_name.text = me.get("name") or ""
            self.menu_email.text = me.get("email") or ""
            self.admin_link.visible = bool(me.get("is_admin"))
        self._show_theme()

    # ---- account menu + More sheet
    @handle("avatar_button", "click")
    def avatar_button_click(self, **event_args):
        self.menu.visible = not self.menu.visible

    def more_click(self, event):
        self.sheet.visible = not self.sheet.visible
        state.set_attr(self.more_button, "aria-expanded", "true" if self.sheet.visible else "false")

    def _close_menu_outside(self, event):
        t = event.target
        if self.menu.visible and not t.closest(".anvil-role-avatar, .ui-menu .ui-seg"):
            self.menu.visible = False
        if self.sheet.visible and not t.closest(".ui-tabbar .more, .bm-sheet .ui-seg"):
            self.sheet.visible = False

    def _key(self, event):
        if getattr(event, "key", None) == "Escape":
            self.menu.visible = False
            self.sheet.visible = False

    @handle("", "show")
    def form_show(self, **event_args):
        window.document.addEventListener("click", self._outside, True)
        window.document.addEventListener("keydown", self._keys)

    @handle("", "hide")
    def form_hide(self, **event_args):
        window.document.removeEventListener("click", self._outside, True)
        window.document.removeEventListener("keydown", self._keys)

    def theme_click(self, event):
        state.set_theme(event.currentTarget.getAttribute("data-theme-set"))
        self._show_theme()

    def _show_theme(self):
        t = state.theme()
        for name, a, b in zip(THEMES, [self.theme_auto, self.theme_light, self.theme_dark],
                              [self.sheet_auto, self.sheet_light, self.sheet_dark]):
            a.classes["on"] = name == t
            b.classes["on"] = name == t

    def feedback_link(self, event):
        event.preventDefault()
        self.feedback_click(event)

    def feedback_click(self, event):
        self.menu.visible = False
        self.sheet.visible = False
        state.feedback()

    def sign_out_click(self, event):
        auth.sign_out()
        state.toast("Signed out. The chair will be here.")
        router.go("landing")
