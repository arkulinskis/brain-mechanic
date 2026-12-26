from anvil import *

from ._anvil_designer import DiagnoseTemplate
from ... import bm, state


class Diagnose(DiagnoseTemplate):
    """#diagnose: the warning lights, folded by system. Three manual pages that share the lights show underneath
    (BM.rankLights). A crisis light opens Help now, at once, and keeps a help box on the page while it is on."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        lights = bm.meta()["lightById"]
        self.on = [i for i in (bm.store("lights", []) or []) if i in lights]
        state.live(self.out_title)
        self._board()
        self._draw()
        self.foot.show("diagnose")

    def _board(self):
        m = bm.meta()
        self.groups = {}
        rows = []
        for s in m["SYSTEMS"]:
            ls = [l for l in m["LIGHTS"] if l[2] == s["id"]]
            if ls:
                rows.append({"id": s["id"], "title": s["name"], "open": any(l[0] in self.on for l in ls), "host": self,
                             "lamps": [{"id": l[0], "label": l[1], "crisis": len(l) > 3 and l[3] == "crisis", "on": l[0] in self.on, "host": self} for l in ls]})
        self.board_panel.items = rows

    def toggle_light(self, ident, on):
        light = bm.meta()["lightById"][ident]
        self.on = [i for i in self.on if i != ident] + ([ident] if on else [])
        lights = bm.meta()["lightById"]
        self.groups[light["sys"]].count(len([i for i in self.on if lights[i]["sys"] == light["sys"]]))
        self._draw()
        if on and light["crisis"]:
            bm.crisis()

    def _draw(self):
        bm.store_set("lights", self.on) if self.on else bm.forget("lights")
        lights = bm.meta()["lightById"]
        self.crisis_box.visible = any(lights[i]["crisis"] for i in self.on)
        ranked = [r["id"] for r in bm.rank_lights(self.on)[:3]] if self.on else []
        self.out_box.visible = bool(self.on)
        self.out_title.text = "%s on. These pages talk about them" % state.plural(len(self.on), "light") if self.on else ""
        self.matches_panel.items = bm.rows("conditions", ranked)
        self.keep_line.refresh()

    @handle("clear_button", "click")
    def clear_button_click(self, **event_args):
        self.on = []
        self._board()
        self._draw()

    def help_click(self, event):
        bm.crisis()
