"""Apply distilled/witness_library/PLAN.md to distilled/lessons.md, with corrections from checking the PDFs.
Run: python3 -I apply_witness.py /home/user/search-guide/distilled/lessons.md
"""
import re, sys, pathlib

P = pathlib.Path(sys.argv[1])
md = P.read_text()
LIB = "https://library.witness.org/product/"

def cite(title, year, pages, slug):
    pg = "" if not pages else (", p. %s" % pages if re.fullmatch(r"\d+", pages) else ", pp. %s" % pages)
    return "[%s, %s%s](%s%s/)" % (title, year, pg, LIB, slug)

ARCH = lambda p: cite("Archiving Video for Human Rights", 2026, p, "archiving-video-for-human-rights")
FG = lambda p: cite("Video as Evidence Field Guide: Compiled Sections", 2016, p, "video-as-evidence-compiled-sections")
NEPAL = lambda p: cite("Five lessons from the Nepal floods, as AI worsens audio-visual truth in climate disasters", 2026, p,
                       "five-lessons-from-the-nepal-floods-as-ai-worsens-audio-visual-truth-in-climate-disasters")

LINK = r"\[[^\[\]]+\]\([^)\s]+\)"

def line_of(title):
    pat = re.compile(r"^\*\*" + re.escape(title) + r"\*\*.*$", re.M)
    m = list(pat.finditer(md))
    assert len(m) == 1, (title, len(m))
    return m[0]

def split_line(line):
    """-> body, see, cites"""
    m = re.search(r"((?:%s)(?:; %s)*)$" % (LINK, LINK), line)
    assert m, line[:80]
    head, cites = line[:m.start()].rstrip(), m.group(1)
    i = head.rfind(" See: [[")
    if i >= 0:
        return head[:i], head[i:], cites
    return head, "", cites

def edit_technique(title, append=None, see_add=None, cites_add=None):
    global md
    m = line_of(title if title[-1] in "?." else title + ".")
    body, see, cites = split_line(m.group(0))
    if append:
        body = body + " " + append
    if see_add:
        if see:
            assert see.endswith("."), see
            see = see[:-1] + "; " + see_add + "."
        else:
            see = " See: " + see_add + "."
    if cites_add:
        cites = cites + "; " + cites_add
    new = body + see + " " + cites
    md = md[:m.start()] + new + md[m.end():]

def insert_after_sentence(title, sentence, text):
    global md
    m = line_of(title if title[-1] in "?." else title + ".")
    line = m.group(0)
    assert line.count(sentence) == 1, (title, sentence)
    line = line.replace(sentence, sentence + " " + text)
    md = md[:m.start()] + line + md[m.end():]

def new_technique_after(title, text):
    global md
    m = line_of(title if title[-1] in "?." else title + ".")
    md = md[:m.end()] + "\n\n" + text + md[m.end():]

def chapter_span(name):
    s = md.index("\n## " + name + "\n")
    e = md.find("\n## ", s + 5)
    return s, (e if e >= 0 else len(md))

def add_tool_note(chapter, note):
    global md
    s, e = chapter_span(chapter)
    t = md.index("### Tool notes (dated)", s)
    assert t < e
    block = md[t:e]
    body = block.rstrip("\n")
    md = md[:t] + body + "\n" + note + block[len(body):] + md[e:]

def add_case_after(case_title, text):
    global md
    i = md.index("- **Case: " + case_title + "**")
    j = md.index("\n\n", i)
    md = md[:j] + "\n\n" + text + md[j:]


JG = lambda p: cite("Evaluating digital open source imagery: A guide for judges and fact-finders", 2024, p, "assessing-digital-open-source-imagery-a-guide-for-judges-and-fact-finders")
INTRO = "a 2024 guide for judges and fact-finders, written by Alexa Koenig and twelve co-authors and published in WITNESS's library,"

edit_technique("Show your methods and authors if a report may go to court",
    append="The court's side of this is set out in " + INTRO + " which lists what to look for in an investigator's report. "
    "Did the investigator follow the Berkeley Protocol? Did they state the biases and limits they knew of, and try to offset them? "
    "Did they test other explanations? Did their findings stay within their expertise, and did they consult experts on the subject or people who know the place where needed? "
    "If the source's language differs from the report's, was the translation checked? "
    "Answer each of these questions in your report.",
    cites_add=JG("14–15"))

edit_technique("Find the first uploader, not the aggregator",
    append="A 2024 guide for judges and fact-finders, written by Alexa Koenig and twelve co-authors and published in WITNESS's library, names four roles to keep apart when you assess a source: the creator, who recorded the content; the uploader, who posted it online; the sharer, who passed it on online or in group chats; and the compiler or editor, who joined clips together or changed them. One person may hold several roles. "
    "A platform's \"verified\" badge refers to the account holder, not the content. "
    "To judge an anonymous account, look at its behaviour: whether it posts regularly about the conflict or cause, whether its posts fit what is known, and whether it shows a political leaning. "
    "A source you cannot identify is not for that reason unreliable, and an account that posts only once can still post something credible. "
    "The guide's example is a 2018 video of the killing of two women and two children in Cameroon, whose verification led to the conviction of soldiers.",
    cites_add=JG("19–20"))

edit_technique("Check the file's details before searching the image",
    append="Different metadata viewers can show different dates. In an example from " + INTRO + " the University of Essex's Digital Verification Unit checked a video of an event at the Lekki Tollgate in Nigeria. "
    "Microsoft File Explorer showed a creation date of 30 November 2021, which was when the file was copied to the computer. The InVID toolkit showed 26 October 2020, the time of recording. "
    "The guide also notes that surveillance cameras' clocks are set by hand, so their times can be wrong.",
    cites_add=JG("16–17"))

edit_technique("Log how you searched, and rerun the decisive queries",
    append="Rerun a reverse image search before you rely on it finding nothing. A 2024 guide for judges and fact-finders, published in WITNESS's library, notes that a reverse search that found no matches during an investigation may find some later, for example by the time of a trial, because search engines keep adding content and each indexes different material.",
    cites_add=JG("21"))

edit_technique("Treat manipulation detectors as weak evidence",
    append="Two more points come from " + INTRO.rstrip(",") + ". Knowing when an item was made tells you which tools for generating or editing media existed at that time. "
    "And edited or fake content can still be evidence. Its date may matter, a propaganda video shows what its makers wanted to say, and either may bear on intent. Keep it, label it and weigh it with care.",
    cites_add=JG("14"))

P.write_text(md)
print("ok")
