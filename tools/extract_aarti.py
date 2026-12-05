"""Turn the Nityanemavali आरत्या wikitext into data/aarti/*.json.

The poem wording, verse numbers and refrain markers are kept as printed.
Wiki markup, page headers and the chapter's own index numbers are removed.
A hyphen that exists only because a word was broken at the end of a printed
line is joined back onto that word. Line breaks in the JSON are the caesuras
already marked in the text (| and dandas); they are not a new reading.

Run from the repo root:  python3 tools/extract_aarti.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data", "aarti", "nityanemavali-aartya.wikitext")
OUT = os.path.join(ROOT, "data", "aarti")

DIG = "०१२३४५६७८९"
def dn(n):
    return "".join(DIG[int(c)] for c in str(n))

VNUM = re.compile(
    r"॥\s*[०-९]+\s*॥|।।\s*[०-९]+\s*।।|\|\|\s*[०-९]+\s*\|\|"
    r"|।\|[०-९]+।।|॥\s*[०-९]+।।|।।\s*[०-९]+\s*॥"
)

META = [
    ("aarti-dasbodha", "जय जया दासबोधा", "दासबोध", "mr", ["जय जया दासबोधा"]),
    ("aarti-sukhasahita", "सुखसहिता दुःख रहिता", "सुखसहिता", "mr", ["सुखसहिता", "दुःख रहिता"]),
    ("aarti-panchaprana", "पंचप्राणवेंब आरति माडीरि", "पंचप्राण", "kn", ["पंचप्राणवेंब", "आरति माडीरि"]),
    ("aarti-sajjan", "आरती करा हो सज्जन", "सज्जन", "mr", ["आरती करा", "हो सज्जन"]),
    ("aarti-dnyanaraja", "आरति ज्ञानराजा", "ज्ञानराजा", "mr", ["आरति ज्ञानराजा"]),
    ("aarti-karpura", "कर्पूरारति एत्ति बेळगिरि", "कर्पूरारति", "kn", ["कर्पूरारति", "एत्ति बेळगिरि"]),
    ("aarti-kadasiddha", "जय जय काडसिद्धा", "काडसिद्धा", "kn", ["जय जय काडसिद्धा"]),
    ("aarti-maduve", "जय जय जय जय आरति माडुवे", "आरति माडुवे", "kn", ["जय जय जय जय", "आरति माडुवे"]),
    ("aarti-jyoti", "ज्योति बेळगुतदे", "ज्योति", "kn", ["ज्योति बेळगुतदे"]),
    ("aarti-namo", "नमो नमो एंबे", "नमो नमो", "kn", ["नमो नमो एंबे"]),
    ("aarti-mahalinga", "मंगलं महालिंग", "महालिंग", "kn", ["मंगलं महालिंग"]),
    ("aarti-sadgururaya", "जयदेव जयदेव जय सद्गुरुराया", "सद्गुरुराया", "mr", ["जयदेव जयदेव", "जय सद्गुरुराया"]),
    ("aarti-sadgururama", "जयदेव जयदेव जयसद्गुरु रामा", "सद्गुरु रामा", "mr", ["जयदेव जयदेव", "जयसद्गुरु रामा"]),
    ("aarti-gurudeva", "जय जय श्रीगुरुदेवा", "श्रीगुरुदेवा", "mr", ["जय जय श्रीगुरुदेवा"]),
    ("aarti-kabir", "ऐसी आरति त्रिभुवन तारै", "कबीर", "hi", ["ऐसी आरति", "त्रिभुवन तारै"]),
]
LANG = {"mr": "मराठी", "kn": "कन्नड", "hi": "हिंदी"}

SOURCE = {
    "site": "mr.wikisource.org",
    "page": "नित्यनेमावली/आरत्या",
    "rev_id": 225096,
    "url": "https://mr.wikisource.org/w/index.php?oldid=225096",
    "chapter_url": "https://mr.wikisource.org/wiki/नित्यनेमावली/आरत्या",
    "credit": "विकिस्रोत योगदानकर्ते (Wikisource contributors). नित्यनेमावली, संपादक R. D. Ranade, Academy of Comparative Philosophy and Religion, Belagavi, 1987",
    "license": "CC BY-SA 4.0",
    "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
}


def clean(raw):
    raw = raw.split("===== पान:नित्यनेमावली.pdf/९३")[0]

    def pull_index(m):
        marks = re.findall(r"\{\{center\|\([०-९]+\)\}\}", m.group(0))
        return ("\n@@A@@\n" * len(marks)) if marks else ""

    raw = re.sub(r"<noinclude>.*?</noinclude>", pull_index, raw, flags=re.S)
    raw = re.sub(r"^=====.*$", " ", raw, flags=re.M)
    for _ in range(4):
        nxt = re.sub(r"\{\{(?:xx-larger|xxx-larger)\|(.*?)\}\}", r"\1", raw)
        if nxt == raw:
            break
        raw = nxt

    def center_sub(m):
        inner = re.sub(r"</?poem>", "", m.group(1))
        inner = inner.replace("'''", "").replace("''", "").replace("<br>", "\n").replace("<br/>", "\n")
        t = inner.strip()
        if t in ("आरत्या", "शेजारती"):
            return "\n@@A@@\n"
        if re.fullmatch(r"\([०-९]+\)", t):
            return "\n@@A@@\n"
        if re.fullmatch(r"[०-९]+", t):
            n = int(t.translate(str.maketrans(DIG, "0123456789")))
            return "\n@@A@@\n" if n < 40 else "\n"
        lead = re.match(r"^\([०-९]+\)\s*(.*)$", t, flags=re.S)
        if lead:
            rest = re.sub(r"\s+", " ", lead.group(1)).strip()
            return "\n@@A@@\n" + (("@@NOTE@@" + rest + "@@ENDNOTE@@\n") if rest else "")
        return "\n@@NOTE@@" + re.sub(r"\s+", " ", t).strip() + "@@ENDNOTE@@\n"

    raw = re.sub(r"\{\{center\|(.*?)\}\}", center_sub, raw, flags=re.S)
    raw = raw.replace("{{Block center|", "\n").replace("<poem>", "\n").replace("</poem>", "\n")
    raw = raw.replace("{{gap}}", "").replace("{{nop}}", "").replace("}}", "")
    # a hyphen only because the word was broken at the end of a line
    raw = re.sub(r"[ \t]+-\s*\n\s*", "-", raw)
    raw = re.sub(r"-\s*\n\s*", "-", raw)

    parts, carry = [], ""
    for p in re.split(r"@@A@@", raw):
        note, body, carry = take_part(p, carry)
        body = re.sub(r"[ \t]*\n[ \t]*", " ", body)
        body = re.sub(r"[ ]{2,}", " ", body).strip()
        if re.fullmatch(r"\([०-९]+\)", note or ""):
            note = ""
        if body or note:
            parts.append((note, body))
    if carry:
        sys.exit("note left after the last aarti: " + carry)
    return parts


def take_part(p, carry):
    if "@@NOTE@@" not in p:
        return carry, p, ""
    idx = p.find("@@NOTE@@")
    notes = re.findall(r"@@NOTE@@(.*?)@@ENDNOTE@@", p, flags=re.S)
    note = " ".join(re.sub(r"\s+", " ", n).strip() for n in notes)
    before = p[:idx]
    after = p[idx:]
    after = re.sub(r"@@NOTE@@.*?@@ENDNOTE@@", " ", after, flags=re.S)
    if re.sub(r"\s+", "", re.sub(r"@@NOTE@@.*?@@ENDNOTE@@", "", before, flags=re.S)):
        # the note sits after this aarti, so it heads the next one
        return carry, before, note
    return ((carry + " " + note).strip(), after, "")


def is_num(tok):
    return VNUM.fullmatch(tok) is not None


def pada(s):
    """Break at caesuras. Verse-number markers stay on the line they close."""
    prot, kinds = [], []

    def keep(kind):
        def repl(m):
            prot.append(m.group(0))
            kinds.append(kind)
            return f"⟦{len(prot) - 1}⟧"
        return repl

    t = s
    for p in (
        r"\|\|ध्रु०\|\|", r"\|\|ध्रु\|\|", r"\|\|धृ\|\|", r"॥\s*ध्रु\s*॥", r"॥धृ॥",
        r"॥प\.।।", r"॥\s*प\.\s*॥", r"\|\|\s*प\.\|\|", r"।।\s*ध्रु०\s*।।", r"\|\|ध्रु०\s*॥",
    ):
        t = re.sub(p, keep("break"), t)
    t = VNUM.sub(keep("num"), t)
    for p in (r"।।", r"॥", r"\|\|"):
        t = re.sub(p, keep("break"), t)
    toks = re.findall(r"⟦\d+⟧|\||।|[^⟦|।]+", t)
    lines, line = [], ""

    def flush():
        nonlocal line
        if line.strip():
            lines.append(line.strip())
        line = ""

    for i, tok in enumerate(toks):
        m = re.fullmatch(r"⟦(\d+)⟧", tok)
        if m:
            orig = prot[int(m.group(1))]
            line += orig
            rest = "".join(toks[i + 1:])
            if kinds[int(m.group(1))] == "break" and rest.strip():
                flush()
        elif tok in ("|", "।"):
            line += tok
            flush()
        else:
            line += tok
    flush()
    joined = re.sub(r"\s+", " ", " ".join(lines)).strip()
    plain = re.sub(r"\s+", " ", s).strip()
    if joined != plain:
        return [plain]
    return lines


def split_body(body):
    verses, pos = [], 0
    for m in VNUM.finditer(body):
        verses.append(body[pos:m.end()].strip())
        pos = m.end()
    tail = body[pos:].strip()
    return verses, tail


def letters(s):
    return re.sub(r"\s+", "", s)


def main():
    raw = open(SRC, encoding="utf-8").read()
    parts = clean(raw)
    if len(parts) != 15:
        sys.exit(f"expected 15 aartis, got {len(parts)}")
    # independent check: every non-space character of the cleaned poems is still here
    corpus = "".join(letters(n) + letters(b) for n, b in parts)
    # and nothing but whitespace was invented relative to the wikitext's poem characters
    expect = expected_letters(raw)
    if corpus != expect:
        import difflib
        sm = difflib.SequenceMatcher(a=expect, b=corpus)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            print(tag, repr(expect[max(0, i1 - 20):i2 + 20]), "=>", repr(corpus[max(0, j1 - 20):j2 + 20]))
            break
        sys.exit("cleaned text does not match the wikitext")
    if re.search(r"[\u0C80-\u0CFF]", corpus):
        sys.exit("unexpected Kannada-script characters; a Kannada font file is required")

    os.makedirs(OUT, exist_ok=True)
    for i, ((note, body), meta) in enumerate(zip(parts, META), 1):
        tid, title, short, lang, cover = meta
        verses, tail = split_body(body)
        nums = []
        for m in VNUM.finditer(body):
            nums.append(int(re.search(r"[०-९]+", m.group(0)).group(0).translate(str.maketrans(DIG, "0123456789"))))
        if nums != list(range(1, len(nums) + 1)):
            sys.exit(f"{tid}: verse numbers {nums}")
        doc = {
            "schema": 2,
            "id": tid,
            "kind": "aarti",
            "title": title,
            "short": short,
            "subtitle": LANG[lang],
            "lang": lang,
            "source": SOURCE,
            "licenses": {
                "text": "CC BY-SA 4.0 — नित्यनेमावली (संपादक R. D. Ranade, Academy of Comparative Philosophy and Religion, Belagavi, 1987), मराठी विकिस्रोतावरील पाठ. विकि-मार्कअप साफ केला आहे; शब्द, अंक व ध्रु जसेच्या तसे आहेत.",
            },
            "markup_note": "Wiki markup, page headers and the chapter index were removed. Wording, verse numbers and refrain markers are as printed. Kannada aartis are in Devanagari in this edition.",
            "front": ([{"id": "note", "kind": "prose", "devanagari": note}] if note else []),
            "verses": [
                {"text_id": tid, "n": n, "devanagari": "\n".join(pada(v))}
                for n, v in enumerate(verses, 1)
            ],
            "back": ([{"id": "close", "kind": "prose", "devanagari": "\n".join(pada(tail))}] if tail else []),
            "corrections": [],
            "sources": {
                "NITYA": {
                    "name": "नित्यनेमावली, संपादक R. D. Ranade, Academy of Comparative Philosophy and Religion, Belagavi, 1987 — मराठी विकिस्रोत, आरत्या (आवृत्ती 225096, मूळ आधार)",
                    "url": SOURCE["url"],
                }
            },
        }
        for v in doc["verses"]:
            if dn(v["n"]) not in v["devanagari"]:
                sys.exit(f"{tid} verse {v['n']} lost its number")
        path = os.path.join(OUT, f"{i:02d}-{tid}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print(f"{i:02d} {tid} {lang} verses={len(verses)} note={bool(note)} tail={bool(tail)} -> {os.path.basename(path)}")
    print("ok", len(parts))


def expected_letters(raw):
    """Poem characters only, so the check does not depend on clean()."""
    raw = raw.split("===== पान:नित्यनेमावली.pdf/९३")[0]
    raw = re.sub(r"<noinclude>.*?</noinclude>", "", raw, flags=re.S)
    raw = re.sub(r"^=====.*$", "", raw, flags=re.M)
    for _ in range(4):
        nxt = re.sub(r"\{\{(?:xx-larger|xxx-larger)\|(.*?)\}\}", r"\1", raw)
        if nxt == raw:
            break
        raw = nxt

    def center_sub(m):
        inner = re.sub(r"</?poem>", "", m.group(1))
        inner = inner.replace("'''", "").replace("''", "").replace("<br>", "\n")
        t = inner.strip()
        if t in ("आरत्या", "शेजारती"):
            return ""
        if re.fullmatch(r"\([०-९]+\)", t) or re.fullmatch(r"[०-९]+", t):
            return ""
        lead = re.match(r"^\([०-९]+\)\s*(.*)$", t, flags=re.S)
        if lead:
            return lead.group(1)
        return t

    raw = re.sub(r"\{\{center\|(.*?)\}\}", center_sub, raw, flags=re.S)
    raw = raw.replace("{{Block center|", "").replace("<poem>", "").replace("</poem>", "")
    raw = raw.replace("{{gap}}", "").replace("{{nop}}", "").replace("}}", "")
    raw = re.sub(r"[ \t]+-\s*\n\s*", "-", raw)
    raw = re.sub(r"-\s*\n\s*", "-", raw)
    return letters(raw)


if __name__ == "__main__":
    main()
