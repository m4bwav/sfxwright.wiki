"""Replay every `$ ` transcript line in the wiki pages against this repo's sfx.py and report differences.

usage: wiki-verify.py WIKI_DIR WORK_DIR [--out FILE]
All pages share one folder, in PAGES order. No host is reachable (SFX_COMFY_URLS points at a dead port). Exit 1 when any output differs.
--rewrite puts the new output into the pages.
"""
import os, re, shutil, subprocess, sys
from pathlib import Path
repo = Path(os.environ.get("SFX_REPO") or Path(__file__).resolve().parents[2] / "sfxwright"); scripts = repo / "skills/sfxwright/scripts"
wiki, work = Path(sys.argv[1]), Path(sys.argv[2])
out_file = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
PAGES = ["Getting-Started", "Sound-List-Format", "Home", "Workflows", "Commands", "Checks-and-Flags", "Errors-and-Edge-Cases", "Routes-and-Synth-Recipes", "Rights-and-Shipping"]
os.environ["SFX_COMFY_URLS"] = "http://127.0.0.1:9"
BASH = shutil.which("bash")
SETUP = r'''
S="python sfx.py"
$S synth creak --out creak.wav; $S synth modal --param material=wood --out wood.wav; cp wood.wav hit.wav
$S synth wind --out bed.wav; $S loop bed.wav bed_loop.wav --crossfade 1.5
$S synth footstep --out step.wav
mkdir -p s r; for i in 1 2 3 4 5; do $S synth modal --seed $i --out s/hit_0$i.wav; done
$S edit s/hit_01.wav quiet.wav --op gain --value -12
for x in shaker modal footstep click switch beep wind fire explosion whoosh creak retro; do $S synth $x --out r/$x.wav; done
$S degrade wood.wav bad_click.wav --fault click; $S degrade wood.wav bad_dc.wav --fault dc; $S degrade wood.wav bad_clip.wav --fault clip; $S degrade wood.wav bad_pad.wav --fault pad
$S init film.json --project p --use film --commercial no --frame-rate 24; $S add film.json door --event slam --kind one-shot --length 0.1 --at 2.5; $S register film.json door hit.wav
$S synth modal --out proc.wav; $S init clear.json --project c --use game --commercial yes; $S add clear.json w --event w --kind one-shot --length 0.4; $S register clear.json w proc.wav
for f in found by sa nd mystery m; do cp wood.wav $f.wav; rm -f $f.wav.sfx.json; done
'''

# Unprinted setup run just before the Nth use of a command on a page, for state the page describes in prose.
NOFF = 'export PATH0="$PATH"; export PATH="$(echo "$PATH" | tr : "\\n" | grep -vi ffmpeg | paste -sd:)"; mkdir -p .noff; '
RIGHTS_LIST = """rm -f sounds.json; $S init sounds.json --project demo --use game --commercial yes
for i in a b c d e; do $S add sounds.json $i --event $i --kind one-shot --length 0.4; done
$S synth modal --out own.wav; $S register sounds.json a own.wav
"""
PRE = {
 ("Getting-Started", "python sfx.py doctor", 2): NOFF,
 ("Getting-Started", "python sfx.py init sounds.json --project demo --use game --commercial yes", 1): 'export PATH="$PATH0"; ',
 ("Rights-and-Shipping", "python sfx.py library found.wav --licence whatever", 1): 'S="python sfx.py"; cp wood.wav nc.wav; rm -f found.wav.sfx.json',
 ("Rights-and-Shipping", "python sfx.py ship sounds.json", 1): 'S="python sfx.py"; ' + RIGHTS_LIST,
 ("Rights-and-Shipping", "python sfx.py ship mix.json", 1): """S="python sfx.py"; $S library nc.wav --licence cc-by-nc --author "C. Person" --title NC; cp wood.wav pack.wav; $S library pack.wav --licence sonniss-gdc --library Sonniss --title Pack
$S init mix.json --project m --use game --commercial yes; for i in n:nc k:pack s:sa; do $S add mix.json ${i%%:*} --event x --kind one-shot --length 0.4; $S register mix.json ${i%%:*} ${i##*:}.wav; done""",
 ("Rights-and-Shipping", "python sfx.py register sounds.json e mystery.wav", 1): """S="python sfx.py"; rm -f mystery.wav.sfx.json; $S register sounds.json b found.wav; $S register sounds.json c by.wav; $S register sounds.json d nc.wav""",
 ("Rights-and-Shipping", "python sfx.py ship sounds.json", 2): 'printf x >> own.wav',
}
def clean(s): return s.replace("\r\n", "\n").rstrip()
fx = work / "_fixture"
if work.exists(): shutil.rmtree(work)
fx.mkdir(parents=True)
for f in scripts.glob("*.py"): shutil.copy(f, fx)
REWRITE = "--rewrite" in sys.argv
subprocess.run([BASH, "-c", SETUP], cwd=fx, capture_output=True)
diffs, total, log = 0, 0, []
for page in PAGES:
    d = fx
    lines = (wiki / f"{page}.md").read_text(encoding="utf-8").split("\n")
    steps, cur, fence = [], None, False
    for i, l in enumerate(lines):
        if l.startswith("```"):
            fence = not fence; cur = None; continue
        if fence and l.startswith("$ "):
            cur = {"line": i + 1, "cmd": l[2:], "want": []}; steps.append(cur)
        elif fence and cur is not None: cur["want"].append(l)
    sh = ["__rc=0"]
    seen = {}
    for n, s in enumerate(steps):
        seen[s["cmd"]] = seen.get(s["cmd"], 0) + 1
        sh.append("{ " + (PRE.get((page, s["cmd"], seen[s["cmd"]])) or ":") + "\n} >/dev/null 2>&1")
        c = s["cmd"].replace("echo $?", "echo $__rc")
        sh += [f"echo '@@@{n}'", f"{{ {c} ; }} 2>&1; __t=$?", "" if "__rc" in c else "__rc=$__t"]
    r = subprocess.run([BASH, "-c", "\n".join(sh)], cwd=d, capture_output=True, text=True, encoding="utf-8", errors="replace")
    got = re.split(r"^@@@\d+\n", r.stdout.replace("\r\n", "\n"), flags=re.M)[1:]
    for s, g in zip(steps, got):
        total += 1; want = clean("\n".join(s["want"])); g = clean(g)
        log.append(f"### {page}:{s['line']} $ {s['cmd']}\n{g}\n")
        if want != g:
            diffs += 1
            if REWRITE: s["got"] = g
            print(f"DIFF {page}:{s['line']} $ {s['cmd'][:110]}\n  want: {want[:420]}\n  got:  {g[:420]}")
    if REWRITE:
        for s in reversed(steps):
            if "got" in s: lines[s["line"]:s["line"] + len(s["want"])] = s["got"].split("\n")
        (wiki / f"{page}.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
print(f"{total} commands, {diffs} differ")
if out_file: out_file.write_text("\n".join(log), encoding="utf-8", newline="\n")
sys.exit(1 if diffs else 0)
