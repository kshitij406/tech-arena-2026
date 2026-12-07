"""Check a submission folder for development-dataset text (dev only).

Builds a corpus from our own game logs (gamelogs/games: event titles, situations,
chosen options, outcomes, remarks) and the keyword lists in tools/bot/bot.py, then
reports, for every text file under the target folder:

- FAIL: any 5-word sequence that also occurs in dev story or remark text, any event
  title, and any bot keyword or HR remark key of three or more words;
- info: 4-word sequences shared with dev text, and two-word bot keywords (usually
  ordinary English; read them).

Sequences that also occur in the official docs (vendor/techarena-career-sim/docs, e.g. action names) are allowed.

    python3 tools/devtext_scan.py [solution]      # exit 1 on any FAIL
"""

import ast
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORD = re.compile(r"[a-z']+")


def bot_keywords() -> set[str]:
    """Keyword tuples from bot.py, read statically (no import, no MCP dependency)."""
    out: set[str] = set()
    tree = ast.parse((REPO / "tools" / "bot" / "bot.py").read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in (
                "RISKY", "SOUND", "TIRING", "PASSIVE", "HR_LEVELS", "PERF_WARN"):
            for item in ast.literal_eval(node.value):
                out.add((item[0] if isinstance(item, tuple) else item).lower())
    return out


def dev_corpus() -> tuple[list[str], set[str]]:
    texts, titles = set(), set()
    for f in (REPO / "gamelogs" / "games").glob("*.json"):
        d = json.loads(f.read_text())
        for x in d.get("decisions", []):
            if x.get("phase") != "story":
                continue  # quarterly decisions carry only the published action names
            if x.get("title"):
                titles.add(x["title"].lower())
            for k in ("title", "situation", "chosen", "outcome"):
                if x.get(k):
                    texts.add(x[k].lower())
        for k in ("warnings", "talks", "incidents"):
            for x in d.get(k) or []:
                if isinstance(x, dict) and x.get("text"):
                    texts.add(x["text"].lower())
    return sorted(texts), titles


def ngrams(words: list[str], n: int) -> set[str]:
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


def main() -> int:
    target = REPO / (sys.argv[1] if len(sys.argv) > 1 else "solution")
    texts, titles = dev_corpus()
    if not texts:
        print("no game logs in gamelogs/games; cannot scan")
        return 2
    dev4, dev5 = set(), set()
    for t in texts:
        w = WORD.findall(t)
        dev4 |= ngrams(w, 4)
        dev5 |= ngrams(w, 5)
    public = WORD.findall(" ".join(f.read_text().lower() for f in (REPO / "vendor" / "techarena-career-sim" / "docs").glob("*.rst")))
    dev4 -= ngrams(public, 4)
    dev5 -= ngrams(public, 5)
    kws = bot_keywords()
    long_kw = {k for k in kws if len(k.split()) >= 3}
    short_kw = {k for k in kws if len(k.split()) == 2}
    fails = 0
    for f in sorted(target.rglob("*")):
        if not f.is_file() or f.suffix not in (".md", ".json", ".txt", ".yaml", ".py"):
            continue
        low = f.read_text(errors="replace").lower()
        w = WORD.findall(low)
        bad = sorted(ngrams(w, 5) & dev5)
        bad += [f"title: {t}" for t in titles if t in low]
        bad += [f"bot keyword: {k}" for k in long_kw if re.search(r"\b" + re.escape(k) + r"\b", low)]
        info = sorted(ngrams(w, 4) & dev4)
        info += [f"bot keyword: {k}" for k in short_kw if re.search(r"\b" + re.escape(k) + r"\b", low)]
        rel = f.relative_to(REPO)
        if bad:
            fails += len(bad)
            print(f"FAIL {rel}: {bad}")
        if info:
            print(f"info {rel}: {info}")
    print(f"scanned {target.relative_to(REPO)} against {len(texts)} dev texts, {len(titles)} titles: "
          f"{'FAIL ' + str(fails) if fails else 'clean'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
