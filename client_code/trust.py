"""Who reviewed a page, its sources and its fingerprint.

    trust.pages()                 [(key, title, lang)] every page a professional can review
    trust.version(key, lang)      fingerprint of the page's current text (BM.hash)
    trust.review_line(key, lang)  the honest line at the foot of a page
    trust.sources(key)            [[name, url]]
A review counts only while its version equals the current fingerprint: change a sentence and the name is gone.
Nobody has reviewed anything until an admin enters a real person in Admin > Reviews.
"""
import json

import anvil.server
from anvil.js import window

from . import bm, content

_c: dict = {"reviews": None}
FACTS_CHECKED = "2026-11-01"  # the manual, patterns and tools (bm-data.js)
MONTHS = {"en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
          "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]}
KIND = {"manual": "conditions", "factory": "patterns", "toolbox": "tools", "scan": "scans"}
WHOLE = {"adhd": "The ADHD page", "waiting": "While you wait for care", "diagnose": "Which lights are on?"}


def date(iso, lang="en"):
    y, m, d = str(iso)[:10].split("-")
    return "%d %s %s" % (int(d), MONTHS[lang][int(m) - 1], y)


def _data(key, lang):
    if lang == "fr":
        from . import content_fr
        return content_fr.page(key)
    head, _, rest = key.partition("/")
    if key in WHOLE:
        words = bm.adhd() if key == "adhd" else bm.wait_route() if key == "waiting" else {"lights": bm.meta()["LIGHTS"]}
        return dict(words, title=WHOLE[key])
    if head in KIND:
        return bm.one(KIND[head], rest)
    return {"mixups": content.MIXUPS, "care": content.CARE}.get(head, {}).get(rest) or {"affordable": content.AFFORDABLE, "help": content.HELP}.get(key)


def version(key, lang="en"):
    d = _data(key, lang)
    return str(window.BM.hash(json.dumps(d, sort_keys=True, ensure_ascii=False))) if d else ""


def title(key, lang="en"):
    d = _data(key, lang) or {}
    return d.get("title") or d.get("n") or key


def pages():
    from . import content_fr
    keys = ["manual/" + c["id"] for c in bm.items("conditions")] + ["mixups/" + k for k in content.MIXUPS] + ["care/" + k for k in content.CARE] + ["affordable", "help"]
    keys += ["factory/" + p["id"] for p in bm.items("patterns")] + ["toolbox/" + t["id"] for t in bm.items("tools")]
    keys += ["scan/" + c["id"] for c in bm.items("scans")] + list(WHOLE)
    return [(k, title(k), "en") for k in keys] + [(k, title(k, "fr"), "fr") for k in content_fr.keys()]


def sources(key, lang="en"):
    if lang == "fr":
        return (_data(key, "fr") or {}).get("sources") or []
    head, _, rest = key.partition("/")
    if head == "manual":
        return content.SOURCES.get(rest) or []
    if head == "mixups":  # the same few institutes for both sides: say which page is about what
        d = _data(key, "en") or {}
        about = {s[1]: (bm.by_id("conditions").get(i) or {}).get("n", "") for i in d.get("ids") or [] for s in content.SOURCES.get(i) or []}
        return [[n + (" on " + about[u] if about.get(u) else ""), u] for n, u in d.get("sources") or []]
    return (_data(key, "en") or {}).get("sources") or []


def load_reviews():
    """Every standing review, once per visit (so the server never learns which page is open). False = nothing new."""
    if _c["reviews"] is not None:
        return False
    try:
        _c["reviews"] = anvil.server.call_s("page_reviews")
    except Exception:
        return False  # the honest "not yet reviewed" line stays; asked again on the next page
    return bool(_c["reviews"])


def forget_reviews():
    _c["reviews"] = None


def review_line(key, lang="en"):
    v = version(key, lang)
    checked = date(content.CHECKED if key.split("/")[0] in ("mixups", "care", "affordable", "help") or lang == "fr" else FACTS_CHECKED, lang)
    for r in _c["reviews"] or []:
        if r["page"] == key and r["lang"] == lang and r["version"] == v:
            if lang == "fr":
                return "Révisé par %s, %s, permis %s (%s), le %s." % (r["name"], r["profession"], r["licence"], r["body"], date(r["on"], lang))
            return "Reviewed by %s, %s, licence %s (%s), on %s." % (r["name"], r["profession"], r["licence"], r["body"], date(r["on"]))
    if lang == "fr":
        return "Traduit, pas encore révisé par une personne professionnelle francophone. Dernière vérification des faits : %s." % checked
    return "Not yet reviewed by a professional. Facts last checked on %s." % checked
