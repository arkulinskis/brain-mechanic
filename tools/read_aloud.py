"""Record "Read it to me": a calm computer voice (Kokoro, on this PC) for the pages in PAGES.

    "C:/Program Files/Python311/python.exe" tools/read_aloud.py            record what changed since last time
    ... tools/read_aloud.py --check                                        only say which recordings are out of date

Writes theme/assets/read-<id>.mp3 (mono, 32 kbit/s) and theme/assets/bm-read.js: for each page the fingerprint of the
text (the same one trust.version gives in the app) and where each part starts. When a page's text changes, the app hides
the button until the page is recorded again. Then run tools/assets.py.
Parts match data-read="<part>" (Pages.Entry, Items.Fold) and data-line="<line>" (theme/assets/bm-help.js).
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "theme" / "assets"
PAGES = ["depression", "gad", "panic", "burnout", "insomnia", "adhd", "ptsd", "suicidal"]
VOICE, SPEED = "af_heart", 0.88
RATE, GAP = 24000, 0.9
HELP_LINES = ["ca988", "qcapp", "qc811", "us988", "uksam", "iesam", "lv116123"]  # the Help page reads these, slowly

NODE = r"""
const fs = require('fs'), A = process.argv[1], ids = JSON.parse(process.argv[2]), lines = JSON.parse(process.argv[3]);
const el = () => ({ style: {}, classList: { add() {} }, setAttribute() {}, addEventListener() {}, appendChild() {} });
global.window = global; global.addEventListener = () => {}; global.location = { hash: '' };
global.document = { addEventListener() {}, body: null, documentElement: el(), createElement: el };
const store = { getItem: () => null, setItem() {}, removeItem() {}, key: () => null, length: 0 };
Object.defineProperty(global, 'localStorage', { value: store, configurable: true }); Object.defineProperty(global, 'sessionStorage', { value: store, configurable: true });
global.UI = { store: {} };
for (const f of ['bm-help.js', 'bm-data.js']) (0, eval)(fs.readFileSync(A + '/' + f, 'utf8'));
window.BM = Object.assign(window.BM, {}); (0, eval)(fs.readFileSync(A + '/bm-quiet.js', 'utf8'));
const sorted = (o) => Array.isArray(o) ? o.map(sorted) : o && typeof o === 'object' ? Object.fromEntries(Object.keys(o).sort().map((k) => [k, sorted(o[k])])) : o;
const py = (o) => Array.isArray(o) ? '[' + o.map(py).join(', ') + ']' : o && typeof o === 'object' ? '{' + Object.keys(o).map((k) => JSON.stringify(k) + ': ' + py(o[k])).join(', ') + '}' : JSON.stringify(o);  // json.dumps' spacing
const out = { pages: {}, help: BMHelp.numbers(lines), helpV: BM.hash(BMHelp.numbers(lines)) };
for (const id of ids) { const c = BM.conditionById[id]; out.pages[id] = { c, v: BM.hash(py(sorted(c))) }; }
console.log(JSON.stringify(out));
"""


def say(s):
    for a, b in (("&", "and"), ("~20", "about twenty"), ("CBT-I", "C B T I"), ("“", ""), ("”", ""), ("4 am", "four a m"), ("6–8", "six to eight"), ("SSRIs", "S S R I medicines"), ("SSRI", "S S R I"), ("SNRI", "S N R I"), ("GP", "family doctor")):
        s = s.replace(a, b)
    return s


def entry(c):
    signs = c["signs"]
    parts = [("top", [c["n"] + ".", c["line"]])]
    if c["st"] == "urgent":
        parts[0][1].append("If this is you right now, please talk to someone today. Press Help now, the red button at the top of this page.")
    parts.append(("signs", ["What it can look like."] + [s + "." for s in signs[:4]]))
    if len(signs) > 4:
        parts.append(("more", [s + "." for s in signs[4:]]))
    parts += [("see", ["When to see a professional."] + [s.rstrip(".") + "." for s in c["see"]]),
              ("try", ["What you can try."] + c["diy"]), ("under", ["What is going on underneath.", c["under"]]), ("pro", ["What professionals do.", c["pro"]])]
    return parts


DIGITS = dict(zip("0123456789", "zero one two three four five six seven eight nine".split()))


def slowly(number):
    """'1 866 277-3553' -> groups of digits, each spoken alone, with a pause between groups."""
    groups = "".join(ch if ch.isdigit() else " " for ch in number).split()
    return ". ".join(", ".join(DIGITS[d] for d in g) for g in groups) + "."


def help_parts(js):
    where = {"ca988": "In Canada, call or text", "qcapp": "In Québec, call", "qc811": "In Québec, to talk to a psychosocial worker, call", "us988": "In the United States, call or text",
             "uksam": "In the United Kingdom, call Samaritans", "iesam": "In Ireland, call Samaritans", "lv116123": "In Latvia, call"}
    parts = [("lines", ["If you or someone else is in danger, call your local emergency number.", "You don't have to be bad enough to call. These lines answer day and night."])]
    for ident, numbers in json.loads(js):
        n = numbers.split(", ")[0].split(" ", 1)[1]
        parts.append((ident, [where[ident], slowly(n), "Once more.", slowly(n)]))
    parts.append(("lines", ["Every other country is on this page too."]))
    return parts


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    r = subprocess.run(["node", "-e", NODE, str(A), json.dumps(PAGES), json.dumps(HELP_LINES)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(r.stderr)
    d = json.loads(r.stdout)
    want = {i: (p["v"], entry(p["c"])) for i, p in d["pages"].items()}
    want["help"] = (d["helpV"], help_parts(d["help"]))
    js = A / "bm-read.js"
    text = js.read_text(encoding="utf-8")
    have = json.loads(text[text.index("BM.READ = ") + 10:].rstrip().rstrip(";"))
    todo = [i for i in want if have.get(i, {}).get("v") != want[i][0] or not (A / ("read-%s.mp3" % i)).exists()]
    print("to record:", ", ".join(todo) or "nothing")
    if "--check" in sys.argv or not todo:
        return
    import warnings
    warnings.filterwarnings("ignore")
    import numpy as np
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
    for ident in todo:
        v, parts = want[ident]
        out, t, at = [np.zeros(int(.3 * RATE), "float32")], [], .3
        for part, sentences in parts:
            t.append([round(at, 1), part])
            for s in sentences:
                for piece in pipe(say(s), voice=VOICE, speed=0.72 if ident == "help" else SPEED, split_pattern=r"\n+"):
                    a = piece.audio.numpy()
                    out += [a, np.zeros(int(.35 * RATE), "float32")]
                    at += len(a) / RATE + .35
            out.append(np.zeros(int(GAP * RATE), "float32"))
            at += GAP
        pcm = (np.clip(np.concatenate(out), -1, 1) * 32000).astype("<i2").tobytes()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-19:TP=-2", "-ar", str(RATE), "-b:a", "32k", str(A / ("read-%s.mp3" % ident))], input=pcm, check=True)
        have[ident] = {"v": v, "len": round(at), "t": t}
        print("%s: %d s, %d KB" % (ident, at, (A / ("read-%s.mp3" % ident)).stat().st_size // 1024))
        js.write_bytes(("/* Read it to me: written by tools/read_aloud.py. v = fingerprint of the text that was read, t = [second, part] */\nwindow.BM = window.BM || {}; BM.READ = "
                        + json.dumps({k: have[k] for k in want if k in have}, separators=(",", ":")) + ";\n").encode())


main()
