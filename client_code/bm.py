"""Brain Mechanic's content and engines for the Python side (wraps theme/assets/bm-data.js + bm-engine.js).

    bm.meta()                  STATUS, SYSTEMS, LIGHTS, FACTORY_GROUPS, TOOL_CATS, BREATHS, PATTERN_BANDS (+ by-id dicts)
    bm.items(kind)             every condition / pattern / tool / scan with the fields cards need (cached)
    bm.by_id(kind)             {id: item} for those;  bm.one(kind, id) = the whole item (cached), or None
    bm.card(kind, item, ...)   the dict an Items.Card shows;  bm.cards(kind, ids) for a list of ids (unknown ids skipped)
    bm.search(q)               ranked [{type, id, score}] (the JavaScript lookup engine: stems, synonyms, typos)
    bm.rank_lights(on)         warning-light ids -> ranked [{id, hits, of}]
    bm.local_results() ...     check results kept in this browser (same key as the JavaScript version)
    bm.install_host()          lets the JavaScript widgets call the server, show toasts and the account dialog
    bm.merge_results(...)      results from this browser + the logbook, same run never twice; bm.history(scan_id, extra)
    bm.mileage(rows)           first / previous / latest of one check + when it's due again (Mileage log)
    bm.wait_route()            BM.WAIT: the waiting-room route (#waiting)
    bm.glovebox(rows)          the safety plan as a 1080x1920 lock-screen PNG, drawn and downloaded in this browser
Kinds: "conditions", "patterns", "tools", "scans". JSON crosses the bridge, so Python always gets real dicts.
"""
import json
import math

import anvil
import anvil.server
from anvil.js import window

from . import state

_c: dict = {}
KIND_PAGE = {"conditions": "manual", "patterns": "factory", "tools": "toolbox", "scans": "scan"}


def _engine():
    return window.BM.json


def meta():
    if "meta" not in _c:
        m = json.loads(_engine().meta())
        m["systemById"] = {s["id"]: s for s in m["SYSTEMS"]}
        m["lightById"] = {l[0]: {"id": l[0], "label": l[1], "sys": l[2], "crisis": len(l) > 3 and l[3] == "crisis"}
                          for l in m["LIGHTS"]}
        m["groupById"] = {g["id"]: g for g in m["FACTORY_GROUPS"]}
        m["catById"] = {c["id"]: c for c in m["TOOL_CATS"]}
        _c["meta"] = m
    return _c["meta"]


def items(kind):
    if kind not in _c:
        _c[kind] = json.loads(_engine().cards(kind))
    return _c[kind]


def by_id(kind):
    key = kind + ".by"
    if key not in _c:
        _c[key] = {o["id"]: o for o in items(kind)}
    return _c[key]


def one(kind, ident):
    key = kind + ":" + str(ident)
    if key not in _c:
        _c[key] = json.loads(_engine().one(kind, str(ident or "")))
    return _c[key]


def adhd():
    if "adhd" not in _c:
        _c["adhd"] = json.loads(_engine().adhd())
    return _c["adhd"]


def wait_route():
    if "wait" not in _c:
        _c["wait"] = json.loads(_engine().wait())
    return _c["wait"]


def search(q):
    return json.loads(_engine().search(q))


def rank_lights(on):
    return json.loads(_engine().rank(json.dumps(list(on))))


def scan_items(scan_id):
    return json.loads(_engine().items(scan_id))


def score(scan_id, answers, gate):
    return json.loads(_engine().score(scan_id, json.dumps(answers), gate))


def flags_now(scan_id, answers):
    """Which answers given so far ask for help: crisis, abuse, doctor (the same rules the score uses)."""
    return json.loads(_engine().flags(scan_id, json.dumps(answers)))


def href(kind, ident):
    return "#%s/%s" % (KIND_PAGE[kind], ident)


# ---------------------------------------------------------------- cards (Items.Card)
def tool_icon(t):
    w = t.get("w") or ""
    if t.get("ic"):
        return t["ic"]
    if w.startswith("breath"):
        return "wind"
    if w.startswith("timer"):
        return "clock"
    if w == "sheet":
        return "clipboard"
    return "wrench"


def card(kind, o, level=None, level_cls=None, foot=None, line=None):
    m = meta()
    d = {"kind": kind[:-1], "href": href(kind, o["id"]), "title": o.get("n") or "", "icon": "sparkle", "code": "",
         "b1": "", "b1cls": "", "b1title": "", "b2": "", "line": "", "foot": "", "level": level or "", "level_cls": level_cls or ""}
    if kind == "conditions":
        sysd = m["systemById"].get(o.get("sys")) or {}
        st = m["STATUS"].get(o.get("st")) or m["STATUS"]["concept"]
        d.update(icon=sysd.get("icon") or "sparkle", code=o.get("code") or "", b1=st[0], b1cls=o.get("st") or "",
                 b1title=st[1], line=o.get("line") or "", foot=sysd.get("name") or "")
    elif kind == "patterns":
        g = m["groupById"].get(o.get("grp")) or {}
        d.update(icon="factory", code="FS · " + (g.get("name") or ""), line=o.get("voice") or "")
    elif kind == "tools":
        cat = m["catById"].get(o.get("cat")) or {}
        d.update(icon=tool_icon(o), code=cat.get("name") or "", b1=o.get("time") or "", line=o.get("line") or "")
    else:
        k = o.get("kind")
        label, cls = ("Published screener", "dx") if k == "validated" else ("Pattern check", "") if k == "pattern" else ("Childhood", "occ")
        cond = by_id("conditions").get(o.get("cond")) or {}
        d.update(icon="scan", b1=label, b1cls=cls, b2=o.get("time") or "", line=cond.get("line") or "")
    if foot is not None:
        d["foot"] = foot
    if line is not None:
        d["line"] = line
    return d


def cards(kind, ids):
    b = by_id(kind)
    return [card(kind, b[i]) for i in (ids or []) if i in b]


def rows(kind, ids):
    """Quiet link rows (Items.Row) for a list of ids: the name, and one honest word about it."""
    b, out = by_id(kind), []
    for i in ids or []:
        o = b.get(i)
        if o:
            sub = meta()["STATUS"].get(o.get("st"), [""])[0] if kind == "conditions" else o.get("time") or ""
            out.append({"href": href(kind, i), "title": o.get("n") or "", "sub": sub})
    return out


# What a person typed into "What's the noise?": in memory only, never in the address or in storage.
def ask(words):
    _c["asked"] = str(words or "")[:200]


def asked():
    return _c.get("asked") or ""


def open_search(words):
    from . import router
    ask(words)
    router.go("manual", "find") if words else router.go("manual")


def chip(kind, o):
    """A small link chip (Items.Chip): code + name."""
    code = o.get("code") if kind == "conditions" else "FS" if kind == "patterns" else ""
    return {"href": href(kind, o["id"]), "code": code or "", "text": o.get("n") or "", "icon": "" if code else "wrench"}


def lis(texts, bold=None):
    """Plain list items (Items.Li) from strings, or from [bold, text] pairs."""
    out = []
    for t in texts or []:
        if isinstance(t, (list, tuple)):
            out.append({"b": t[0], "text": t[1]})
        else:
            out.append({"b": bold or "", "text": t})
    return out


# ---------------------------------------------------------------- what this browser keeps (theme/assets/bm-quiet.js decides where)
# Only until the tab closes, unless the person said "keep it on this device" (Components.KeepLine, #private).
def store(key, default=None):
    """A value under brainmechanic.<key> (JSON), like the JavaScript UI.store."""
    raw = str(window.BM.stored(key) or "")
    return json.loads(raw) if raw else default


def store_set(key, value):
    window.BM.storeSet(key, json.dumps(value))


def forget(key):
    window.BM.storeDel(key)


def local_results():
    rows = store("results", [])
    return rows if isinstance(rows, list) else []


def add_local(r):
    rows = [x for x in local_results() if x.get("id") != r["id"]]
    store_set("results", ([r] + rows)[:40])


def clear_local():
    forget("results")


def iso_now():
    return str(window.eval("new Date().toISOString()"))


def local_date():
    return str(window.eval("(function(){var d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');})()"))


def fmt_date(iso):
    """'12 Nov 2026' from an ISO date or time."""
    if not iso:
        return ""
    y, mo, d = str(iso)[:10].split("-")
    return "%d %s %s" % (int(d), state.MONTHS[int(mo) - 1], y)


# ---------------------------------------------------------------- Mileage log: the same check over time
def _ms(iso):
    try:
        t = float(window.Date.parse(str(iso or "")))
    except Exception:
        return None
    return None if t != t else t  # NaN = not a date


def merge_results(*lists):
    """Check results from several places (this browser, the logbook), oldest first, each run once: the same check
    within 2 seconds is the same run (a result saved to the logbook is also kept in the browser). Each row gets _t (ms)."""
    out = []
    for rows in lists:
        for r in rows or []:
            if not isinstance(r, dict) or not r.get("scan_id"):
                continue
            t = _ms(r.get("taken"))
            if t is None or r.get("score") is None:
                continue
            if any(o["scan_id"] == r["scan_id"] and abs(o["_t"] - t) < 2000 for o in out):
                continue
            row = dict(r)
            row["_t"] = t
            out.append(row)
    out.sort(key=lambda row: row["_t"])
    return out


def by_scan(rows):
    """{scan_id: [results oldest first]} from merge_results rows."""
    out = {}
    for r in rows:
        out.setdefault(r["scan_id"], []).append(r)
    return out


def history(scan_id, extra=None):
    return [r for r in merge_results(local_results(), extra) if r["scan_id"] == scan_id]


def recheck_days(scan_id):
    """Days between runs (bm-data.js `recheck`): 14 for the two-week screeners, 0 = never (childhood), else 30."""
    v = (by_id("scans").get(scan_id) or {}).get("recheck")
    return 30 if v is None else int(v)


def score_text(r):
    return ("%s %s" % (_num(r.get("score")), r.get("label") or "")).strip()


def _num(v):
    try:
        f = float(v)
    except Exception:
        return str(v)
    return str(int(f)) if f == int(f) else str(round(f, 1))


def mileage(rows):
    """Summary of one check's results (oldest first): first, prev, latest, count, due (bool), due_in (days),
    next_date (ISO), days (re-check rhythm), points (for Components.Spark), change (latest minus previous)."""
    if not rows:
        return None
    last, first = rows[-1], rows[0]
    prev = rows[-2] if len(rows) > 1 else None
    days = recheck_days(last["scan_id"])
    age = (float(window.Date.now()) - last["_t"]) / 864e5
    due = days > 0 and age >= days
    due_in = int(math.ceil(days - age)) if days > 0 and not due else 0
    next_date = str(window.eval("new Date(%d).toISOString()" % int(last["_t"] + days * 864e5))) if days > 0 else ""
    change = None
    if prev is not None:
        try:
            change = float(last.get("score")) - float(prev.get("score"))
        except Exception:
            change = None
    pts = [{"v": r.get("score"), "max": r.get("max") or 0, "date": fmt_date(r.get("taken"))} for r in rows[-10:]]
    return {"first": first, "prev": prev, "last": last, "count": len(rows), "due": due, "due_in": due_in,
            "next_date": next_date, "days": days, "points": pts, "change": change}


def due_text(m):
    """'Re-check due', 'Re-check in 5 days (1 Dec)' or '' (a check about the past)."""
    if not m or m["days"] <= 0:
        return ""
    if m["due"]:
        return "Re-check due"
    return "Re-check in %s (%s)" % (state.plural(m["due_in"], "day"), fmt_date(m["next_date"]))


def change_text(m):
    """'Last time (3 Nov): 14 Moderate → today 9 Mild'."""
    if not m or not m["prev"]:
        return ""
    last, prev = m["last"], m["prev"]
    when = "today" if str(last.get("taken") or "")[:10] == str(window.eval("new Date().toISOString()"))[:10] else fmt_date(last.get("taken"))
    return "Last time (%s): %s → %s %s" % (fmt_date(prev.get("taken")), score_text(prev), when, score_text(last))


def spark_label(scan_name, m):
    pts = m["points"] if m else []
    return "%s, %s: %s" % (scan_name, state.plural(len(pts), "result"), ", ".join("%s on %s" % (_num(p["v"]), p["date"]) for p in pts))


# ---------------------------------------------------------------- the Glovebox card
def glovebox(rows, title="My safety plan"):
    """rows = [[label, text], ...] (filled-in safety-plan boxes). Draws the lock-screen picture and downloads it.
    Nothing leaves the browser. Returns True when the download started."""
    footer = ["In danger? Call your local emergency number", "findahelpline.com · free helplines in more than 175 countries"]
    try:
        return bool(window.BM.gloveboxCard(title, json.dumps(rows), json.dumps(footer)))
    except Exception:
        return False


def safety_rows(data):
    """[[label, text]] from saved or typed safety-plan values {field: text}, in the worksheet's order."""
    fields = (one("tools", "safety_plan") or {}).get("fields") or []
    out = []
    for f in fields:
        v = str(data.get(f[0]) or "").strip()
        if v:
            out.append([f[1], v])
    return out


# ---------------------------------------------------------------- the account pitch, plan button, crisis dialog
def ask_account(why=""):
    """'Keep a logbook' dialog for guests (sign in / create an account)."""
    from .Dialogs.AskAccount import AskAccount
    from . import router
    router.remember_after(window.location.hash)
    alert(AskAccount(why=why), buttons=[], role="app-dialog")


def alert(*a, **k):
    return anvil.alert(*a, **k)


def crisis():
    """Open "Help now" (theme/assets/bm-help.js). It needs nothing from Anvil or the server."""
    window.BMHelp.open()


def _help_extra():
    """What "Help now" adds after its numbers are on the screen: a member's own newest safety plan, and later dates on
    which the owner checked a line. JSON text; "{}" when there is nothing or the server can't be reached."""
    try:
        r = anvil.server.call_s("help_extra")
        out = {"dates": r.get("dates") or {}}
        plan = r.get("plan")
        if plan:
            out["plan"] = safety_rows(plan.get("data") or {})
            out["saved"] = fmt_date(plan.get("created"))
        return json.dumps(out)
    except Exception:
        return "{}"


def add_to_plan(kind, ref):
    """Returns True when it's in the plan now (guests get the account pitch and False)."""
    if not state.me():
        ask_account("Add this to your repair plan to keep track of what you’re working on.")
        return False
    r = state.call("plan_add", kind, ref)
    if r is None:
        return False
    state.toast("Already in your repair plan" if r.get("existed") else "Added to your repair plan", "ok")
    return True


# ---------------------------------------------------------------- the bridge the JavaScript widgets use
def _host_api(fn, args_json):
    try:
        r = anvil.server.call(fn, *json.loads(args_json or "[]"))
    except Exception as e:
        return json.dumps({"error": "Something went wrong. Please try again." if not str(e) else str(e)})
    if isinstance(r, dict) and r.get("ok") is False:
        return json.dumps({"error": r.get("error") or "That didn’t work."})
    return json.dumps({"result": r})


def _host_toast(msg, kind):
    state.toast(msg, kind or None)


def _host_confirm(opts_json):
    o = json.loads(opts_json or "{}")
    return anvil.confirm(o.get("text") or "", title=o.get("title") or "Are you sure?",
                         buttons=[("Cancel", False), (o.get("ok") or "OK", True)])


def _host_me():
    return bool(state.me())


def install_host():
    h = window.BM.host
    h.api = _host_api
    h.toast = _host_toast
    h.confirm = _host_confirm
    h.me = _host_me
    h.askAccount = ask_account
    window.BMHelp.host.extra = _help_extra
