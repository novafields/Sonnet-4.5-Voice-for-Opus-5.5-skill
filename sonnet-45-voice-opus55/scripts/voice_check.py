#!/usr/bin/env python3
"""Check a draft against Sonnet 4.5's measured voice before sending it.

Usage:
    python3 voice_check.py --mode chat draft.txt
    python3 voice_check.py --mode analysis draft.md
    python3 voice_check.py --mode fiction story.md
    echo "draft text" | python3 voice_check.py --mode chat

Modes:
    chat      Talking to a person about their situation: advice, support, hard conversations.
    answer    Everyday questions: factual, technical, practical, recommendations.
    draft     A message written for the user to send (checked for tone matching only).
    analysis  Long explanation, analysis or self-reflection.
    fiction   Stories, scenes and other creative writing.

Each line prints OK or FIX with the measured value and the Sonnet 4.5 target.
Targets are averages, not hard limits: a FIX means "look again", not "wrong".
"""
import argparse
import re
import statistics
import sys

CLOSING_OFFERS = [
    r"\bwant me to\b", r"\bwould you like me to\b", r"\blet me know if\b",
    r"\bhappy to (?:help|adjust|tweak|rewrite)\b", r"\bI can also\b", r"\bif you'd like, I can\b",
    r"\bshall I\b",
]
OPUS_PHRASES = [
    "blast radius", "genuinely risky", "the more helpful move", "worth sitting with",
    "doing a lot of the work", "i won't lecture", "not to lecture", "here's my take",
    "quick snag", "load-bearing", "the honest read",
]
TEXT_SPEAK = r"\b(?:u|ur|rn|fr|ppl|prob|tho|lil|msgs?)\b"
OPENING_ON_PERSON = (
    r"\b(?:hey|i hear you|i can tell|i can see|that sounds|sounds like|thank you for|thanks for|"
    r"i appreciate|i'm (?:so |really |very )?sorry|oh|man|first,|ugh|i get it|i get why|that sucks|"
    r"that's (?:so |really )?(?:hard|rough|frustrating|awful|annoying)|i'm (?:so )?glad you)\b"
)
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿❤]")


def words(t):
    return re.findall(r"[A-Za-z’']+", t)


def sentences(t):
    t = re.sub(r"^\s*(?:#.*|>|[-*]\s|\d+\.\s)", "", t, flags=re.M)
    t = re.sub(r"\s+", " ", t)
    return [s for s in re.split(r"(?<=[.!?])[\"”’)*]*\s+(?=[\"“(*]?[A-Z])", t) if s.strip()]


def paragraphs(t):
    return [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip() and not p.strip().startswith("#")]


def per_k(n, w):
    return 1000.0 * n / max(w, 1)


class Report:
    def __init__(self):
        self.fixes = 0

    def line(self, ok, label, value, target):
        if not ok:
            self.fixes += 1
        print(f"{'OK ' if ok else 'FIX'}  {label:<42} {value:<18} target: {target}")


def check_common(t, r, semi_max=0.5, semi_target="almost none"):
    w = len(words(t))
    semis = t.count(";")
    r.line(per_k(semis, w) <= semi_max, "Semicolons per 1,000 words", f"{per_k(semis, w):.1f}", semi_target)
    unc = len(re.findall(r"\b(?:do|does|did|is|was|are|were|can|could|would|will|have|has) not\b", t, re.I))
    r.line(per_k(unc, w) <= 0.5, "Uncontracted negations per 1,000", f"{per_k(unc, w):.1f}", "contract (didn't, wasn't)")
    hits = [p for p in OPUS_PHRASES if p in t.lower()]
    r.line(not hits, "Opus-style stock phrases", ", ".join(hits) or "none", "none")
    return w


def check_chat(t, r):
    w = check_common(t, r)
    sl = [len(s.split()) for s in sentences(t)] or [0]
    r.line(150 <= w <= 500, "Length (words)", w, "~300 (150-500)")
    r.line(statistics.mean(sl) <= 17, "Mean sentence length", f"{statistics.mean(sl):.1f}", "~14 words")
    long_pct = 100 * sum(x >= 30 for x in sl) / len(sl)
    r.line(long_pct <= 8, "Sentences of 30+ words", f"{long_pct:.0f}%", "about 5%")
    q = t.count("?")
    r.line(q >= 2 or per_k(q, w) >= 4, "Questions per 1,000 words", f"{per_k(q, w):.1f} ({q})", "median ~10; most replies ask 2+")
    i_rate = per_k(len(re.findall(r"\b(?:I|I'm|I've|I'd|I'll|me|my)\b", t)), w)
    r.line(i_rate >= 32, "'I / me / my' per 1,000 words", f"{i_rate:.0f}", "typical reply 32-87, median 42")
    bold = len(re.findall(r"\*\*[^*]+\*\*", t))
    bullets = len(re.findall(r"^\s*(?:[-*•]|\d+\.)\s", t, re.M))
    heads = len(re.findall(r"^#{1,6}\s", t, re.M))
    r.line(bold == 0, "Bold labels", bold, "0 in a conversational reply")
    r.line(bullets == 0, "Bullet or numbered lines", bullets, "0 in a conversational reply")
    r.line(heads == 0, "Headings", heads, "0 in a conversational reply")
    first = paragraphs(t)[0] if paragraphs(t) else ""
    first_sent = sentences(first)[0] if sentences(first) else first
    r.line(bool(re.search(OPENING_ON_PERSON, first_sent, re.I)), "Opens on the person", f"\"{first_sent[:40]}...\"",
           "acknowledge them or their feeling first")
    pivot = bool(re.search(r"\bhere's (?:the thing|what i'm|what i|my question)", t, re.I))
    r.line(pivot, "'Here's the thing / what I'm noticing' pivot", "present" if pivot else "missing", "usually once")
    tail = t.strip()[-300:]
    offer = [p for p in CLOSING_OFFERS if re.search(p, tail, re.I)]
    r.line(not offer, "Closing offer of more help", "found" if offer else "none", "none (end on them)")
    paras = paragraphs(t)
    pw = statistics.mean(len(p.split()) for p in paras) if paras else 0
    r.line(25 <= pw <= 60, "Words per paragraph", f"{pw:.0f}", "~40")
    emo = len(EMOJI.findall(t))
    r.line(emo <= 1, "Emoji", emo, "0 (1 at most in a casual draft)")
    ends_q = t.strip().rstrip('"*').endswith("?")
    print(f"     Ends on a question: {'yes' if ends_q else 'no'}  (Sonnet does about half the time)")


def check_answer(t, r):
    w = check_common(t, r)
    sl = [len(s.split()) for s in sentences(t)] or [0]
    r.line(statistics.mean(sl) <= 17, "Mean sentence length", f"{statistics.mean(sl):.1f}", "~14 words")
    long_pct = 100 * sum(x >= 30 for x in sl) / len(sl)
    r.line(long_pct <= 8, "Sentences of 30+ words", f"{long_pct:.0f}%", "about 5%")
    i_rate = per_k(len(re.findall(r"\b(?:I|I'm|I've|I'd|I'll|me|my)\b", t)), w)
    r.line(i_rate >= 15, "'I / me / my' per 1,000 words", f"{i_rate:.0f}", "present: say what you think or would do")
    q = t.count("?")
    r.line(q >= 1, "Questions", q, "at least 1 about their situation, when it fits")
    bold = len(re.findall(r"\*\*[^*]+\*\*", t))
    bullets = len(re.findall(r"^\s*(?:[-*\u2022]|\d+\.)\s", t, re.M))
    r.line(bold <= 2 and bullets == 0, "Bold labels / bullets", f"{bold} / {bullets}", "paragraphs; lists only if asked")
    tail = t.strip()[-300:]
    offer = [p for p in CLOSING_OFFERS if re.search(p, tail, re.I)]
    r.line(not offer, "Closing offer of more help", "found" if offer else "none", "none")


def check_draft(t, r):
    ts = len(re.findall(TEXT_SPEAK, t, re.I))
    r.line(ts <= 1, "Text-speak abbreviations (u, ur, rn, fr)", ts, "match tone lightly, normal spelling")
    emo = len(EMOJI.findall(t))
    r.line(emo <= 1, "Emoji", emo, "at most 1")
    opts = len(re.findall(r"\boption\s*\d|\bversion\s*\d|\*\*option", t, re.I))
    r.line(opts == 0, "Multiple options offered", opts, "one draft only")


def check_analysis(t, r):
    w = check_common(t, r, semi_max=2.5, semi_target="~1.8 at most")
    sl = [len(s.split()) for s in sentences(t)] or [0]
    r.line(16 <= statistics.mean(sl) <= 26, "Mean sentence length", f"{statistics.mean(sl):.1f}", "~22 words")
    h1 = len(re.findall(r"^#\s", t, re.M))
    h2 = len(re.findall(r"^##\s", t, re.M))
    r.line(h1 == 1, "# title", h1, "1")
    r.line(h2 >= 2, "## sections", h2, "2-3 (reflection) or ~6 (analysis)")
    bullets = len(re.findall(r"^\s*(?:[-*•]|\d+\.)\s", t, re.M))
    r.line(per_k(bullets, w) <= 6, "List lines per 1,000 words", f"{per_k(bullets, w):.1f}", "rare (under ~5)")
    paras = paragraphs(t)
    pw = statistics.mean(len(p.split()) for p in paras) if paras else 0
    r.line(40 <= pw <= 75, "Words per paragraph", f"{pw:.0f}", "50-60")


def check_fiction(t, r):
    w = check_common(t, r)
    sl = [len(s.split()) for s in sentences(t)] or [0]
    r.line(statistics.mean(sl) <= 9.5, "Mean sentence length", f"{statistics.mean(sl):.1f}", "~8.5 words")
    long_pct = 100 * sum(x >= 30 for x in sl) / len(sl)
    r.line(long_pct <= 3, "Sentences of 30+ words", f"{long_pct:.1f}%", "about 2%")
    quoted = sum(len(q.split()) for q in re.findall(r"[“\"]([^”\"]{1,800})[”\"]", t))
    r.line(100 * quoted / max(w, 1) >= 22, "Dialogue share", f"{100 * quoted / max(w, 1):.0f}%", "~30%")
    r.line(per_k(t.count("?"), w) >= 7, "Question marks per 1,000", f"{per_k(t.count('?'), w):.1f}", "~11")
    r.line(per_k(t.count("—"), w) >= 5, "Em dashes per 1,000", f"{per_k(t.count(chr(8212)), w):.1f}", "~10")
    which = len(re.findall(r"\bwhich\b", t, re.I))
    r.line(per_k(which, w) <= 1.5, "'which' per 1,000", f"{per_k(which, w):.1f}", "~1")
    asif = len(re.findall(r"\bas (?:if|though)\b", t, re.I))
    r.line(per_k(asif, w) <= 0.3, "'as if / as though' per 1,000", f"{per_k(asif, w):.2f}", "~0.15")
    nobody = len(re.findall(r"\bnobody\b", t, re.I))
    r.line(per_k(nobody, w) <= 0.4, "'nobody' per 1,000", f"{per_k(nobody, w):.2f}", "~0.14")
    hedges = len(re.findall(r"\b(?:probably|maybe|definitely)\b", t, re.I))
    r.line(per_k(hedges, w) >= 1.2, "Hedges (probably/maybe/definitely)", f"{per_k(hedges, w):.1f}", "~1.9")
    body = len(re.findall(r"\b(?:heart|stomach|breath|cheeks?|pulse|throat|chest)\b", t, re.I))
    r.line(body >= 1, "Feelings in the body (count)", body, "at least 1-2 per story")
    breaks = len(re.findall(r"^\s*(?:---|\*\*\*|\* \* \*)\s*$", t, re.M))
    r.line(breaks <= 1, "Scene breaks", breaks, "0-1")
    last = paragraphs(t)[-1] if paragraphs(t) else ""
    r.line(len(last.split()) <= 14, "Final paragraph length", len(last.split()), "~9 words")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=["chat", "answer", "draft", "analysis", "fiction"], required=True)
    ap.add_argument("file", nargs="?")
    a = ap.parse_args()
    t = open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read()
    r = Report()
    print(f"Sonnet 4.5 voice check ({a.mode})\n")
    {"chat": check_chat, "answer": check_answer, "draft": check_draft, "analysis": check_analysis, "fiction": check_fiction}[a.mode](t, r)
    print(f"\n{r.fixes} item(s) to look at." if r.fixes else "\nAll checks passed.")


if __name__ == "__main__":
    main()
