"""Shorten technique titles over 60 characters and repoint every [[link]] (distilled/lessons.md).

Checks: each new title is at most 60 characters, ends with a full stop, and is unique (also against titles
not renamed); every [[...]] that named an old title (matched as build.py does: case and spacing ignored,
trailing full stop dropped) now names the new one; no title over 60 characters is left.
Run: python3 -I distilled/tighten/rename_titles.py [--write]
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
LM = ROOT / "distilled/lessons.md"
MD = LM.read_text()

R = {
    "Map how your sources relate, and check the person making the claim.": "Map how your sources relate and who makes the claim.",
    "Strip a statement down to its core claim before you check it.": "Strip a statement down to its core claim.",
    "Look for evidence from the time, and report it if there is none.": "Look for evidence from the time, and say if there is none.",
    "Check the official weather record for the claimed date and place.": "Check the official weather record for the date and place.",
    "Check dramatic explosion claims against how explosives behave.": "Check explosion claims against how explosives behave.",
    "Convert a platform's upload time to the time where the event happened.": "Convert upload times to the time where the event happened.",
    "Expect real footage to be called fake, and show your working.": "Expect real footage to be called fake; show your working.",
    "Follow the wrong image matches for clues, then browse the candidate's own collection.": "Follow wrong image matches for clues.",
    "When image matching fails, describe it in words, then search the category.": "When image matching fails, describe the image in words.",
    "Search for other people's photos taken from the angle you need.": "Find other people's photos taken from the angle you need.",
    "Before you geolocate an image, check that it has hard anchors.": "Before geolocating an image, check it has hard anchors.",
    "Read unfamiliar scripts and symbols with recognition tools, then confirm with people.": "Read unfamiliar scripts and symbols with recognition tools.",
    "When software counts things in imagery, check its count against what you see.": "Check a software count of objects against what you see.",
    "Get a TikTok video's exact upload time and view count from the page source.": "Get a TikTok video's exact upload time from the page source.",
    "Search video for moving things, processes and places you can't reach.": "Search video for moving things and places you can't reach.",
    "Check suspected AI product images against each other and the listing.": "Check suspected AI product images against each other.",
    "Identify explosive ordnance from images, and never go near it.": "Identify ordnance from images, and never go near it.",
    "Read a weapon's markings, then trace it through arms-trade records.": "Read a weapon's markings, then trace it in trade records.",
    "Judge a fighter's affiliation from several features, never one.": "Judge a fighter's side from several features, never one.",
    "Collect every readable piece of text, then search the rarest one in quotes.": "Collect all readable text, then search the rarest in quotes.",
    "List the candidate spots, then check each one against every clue.": "List candidate spots, then check each against every clue.",
    "Identify unlabelled sites with crowd-sourced maps and entrance signs.": "Identify unlabelled sites with crowd-sourced maps and signs.",
    "Use historical and dated imagery to find when something changed.": "Use dated imagery to find when something changed.",
    "Check a satellite image's claimed date against dated imagery.": "Check a satellite image's date against dated imagery.",
    "Work out the date and time from shadows, and expect two answers.": "Work out date and time from shadows; expect two answers.",
    "Get the time from the ratio of shadow length to object height.": "Get the time from shadow length divided by object height.",
    "Check 3D models and map reconstructions against an independent source.": "Check 3D models against an independent source.",
    "Place photos in a 3D model of the scene by working out where each camera stood.": "Fit photos into a 3D model by locating each camera.",
    "Use aircraft crossing a live feed to narrow its location, but don't probe on the ground.": "Locate a webcam from passing aircraft; don't probe on site.",
    "Limit book search by date to test when a phrase or idea existed.": "Limit book search by date to see when a phrase existed.",
    "Test an attribution against where the person is known to have been.": "Check an attribution against the person's known movements.",
    "Check a domain's ownership history, not only its archived pages.": "Check a domain's ownership history, not just its old pages.",
    "To collect at scale, name the operation, find a tool, and test it on a small sample.": "To collect at scale, find a tool and test it on a sample.",
    "Hash each file when you collect it, and check the hash again later.": "Hash each file when you collect it, and recheck it later.",
    "Describe each saved item so that someone else can find and understand it later.": "Describe each saved item so others can use it later.",
    "Ask which office is required to keep the record, then search for that office.": "Find the office required to keep the record, and search it.",
    "Learn the industry's or agency's term of art, then pair it with a place.": "Pair an industry's term of art with a place.",
    "Search printed identifiers to reach the registry, then read every field.": "Search printed identifiers, then read every registry field.",
    "Expect a structured database and full-text search to disagree.": "Expect a structured database and text search to disagree.",
    "Before searching a name, list its variants: formal forms, aliases, scripts and OCR errors.": "Before searching a name, list all its variants.",
    "Look for what links leaders to the events, not only footage of the events.": "Look for what links leaders to the events.",
    "Search ad libraries to see who pays for ads and who they target.": "Search ad libraries for who pays and whom ads target.",
    "Where the internet is censored, search domestic platforms and archive at once.": "Where the internet is censored, search domestic platforms.",
    "Trace land and property through the assessor, then find who owns the owner.": "Trace property through the assessor, then the owner's owner.",
    "Trace a component from the system down to the firm that made it.": "Trace a component down to the firm that made it.",
    "Follow cryptocurrency donations to the exchange that handled them.": "Follow crypto donations to the exchange that handled them.",
    "Find copies of a fake site through shared technical fingerprints.": "Find copies of a fake site by shared technical fingerprints.",
    "Trace suspicious infrastructure through public records, and never use the lure.": "Trace suspicious infrastructure, and never use the lure.",
    "Track aircraft by serial number and registration, then rule out the routine.": "Track aircraft by their lasting IDs, then rule out routine.",
    "Identify a ship by its IMO number, then follow its AIS track.": "Identify a ship by its IMO number, then follow its track.",
    "When you cannot visit a port, rebuild its traffic from what the port and its workers post.": "Rebuild a port's traffic from what its staff post.",
    "Find an active community that knows the subject, and read before you post.": "Find a community that knows the topic; read before posting.",
    "Search in the language and on the country domain of the place.": "Search in the place's language and on its country domain.",
    "Compare perspectives by running one query across named outlets.": "Compare outlets by running one query on each.",
    "Search a platform's own search differently from a web engine.": "Use a platform's own search differently from a web engine.",
    "Log where and how you searched, and rerun the decisive queries.": "Log how you searched, and rerun the decisive queries.",
    "Ask specific questions about images, and draw the conclusions yourself.": "Ask AI specific questions about images, and decide yourself.",
    "Use a language model to narrow a geolocation, never to finish it.": "Use AI to narrow a geolocation, never to finish it.",
    "Open every citation and check that it exists, is the right item, and supports the claim.": "Open every citation and check it supports the claim.",
    "Judge the quality of each cited source, and watch for circular sourcing.": "Judge each cited source, and watch for circular sourcing.",
    "Run the same prompt through several AI tools and put the answers in a table.": "Compare several AI tools' answers to one prompt in a table.",
    "Before a new tool joins your workflow, find out who built it and what it can see.": "Before adopting a tool, learn who built it and what it sees.",
    "Test software instructions yourself, and keep case material out of chatbots.": "Test software how-tos yourself; keep cases out of chatbots.",
    "Decide for each task whether AI may help, and stop when you can't check the result.": "Decide for each task whether AI may help.",
    "Work out why a search is hard before you choose what to do next.": "Work out why a search is hard before choosing what next.",
    "Test a correlation against a contrasting case before calling it a cause.": "Test a correlation against a contrasting case.",
    "Join datasets on a unique key, and trace one bad record from start to finish.": "Join datasets on a unique key, and trace one bad record.",
    "Tag every verified item from one shared list, so the team can compare them.": "Tag every verified item from one shared list.",
    "Estimate deaths from the records they leave when official figures are doubtful.": "Estimate deaths from the records they leave.",
    "Keep a list of your sources, with the reason for each, and prune it.": "Keep a pruned list of your sources, with a reason for each.",
    "For long inquiries, write a memo on where your conclusion stands.": "In long inquiries, write down where your conclusion stands.",
    "Compare search paths with a second researcher, and correct openly.": "Compare search paths with a colleague, and correct openly.",
    "Learn to recognise sexual violence in material, and handle it lawfully.": "Recognise sexual violence in material; handle it lawfully.",
    "Plan your opsec from a threat model, and keep your work and personal identities apart.": "Plan opsec from a threat model; keep identities apart.",
    "Weigh a research identity against platform rules and honesty.": "Weigh a research identity against the rules and honesty.",
    "Keep your own phone, accounts and habits out of the research.": "Keep your own phone and accounts out of the research.",
    "Know what your tools reveal, and check that public material is lawful to use.": "Know what your tools reveal, and use material lawfully.",
    "Check a suspicious pop-up, message or invitation before you act on it.": "Check a suspicious pop-up or message before acting on it.",
    "Prepare for attacks on you and your team once your work is public.": "Prepare for attacks once your work is public.",
}
norm = lambda s: re.sub(r"\s+", " ", s.strip().rstrip(".").strip()).lower()
titles = re.findall(r"(?m)^\*\*(.+?)\*\* ", MD)
assert all(t in titles for t in R), [t for t in R if t not in titles]
final = [R.get(t, t) for t in titles]
assert len({norm(t) for t in final}) == len(final), "duplicate title after renaming"
for o, n in R.items():
    assert len(n) <= 60 and n.endswith("."), n
left = [t for t in final if len(t) > 60]
assert not left, left

NEW = MD
for o, n in R.items():
    assert NEW.count("**%s** " % o) == 1, o
    NEW = NEW.replace("**%s** " % o, "**%s** " % n)
RN = {norm(o): n.rstrip(".") for o, n in R.items()}
cnt = [0]


def relink(m):
    raw = m.group(1)
    if raw.lower().startswith("case:") or norm(raw) not in RN:
        return m.group(0)
    cnt[0] += 1
    return "[[%s]]" % RN[norm(raw)]


NEW = re.sub(r"\[\[([^\[\]]+)\]\]", relink, NEW)
for raw in re.findall(r"\[\[([^\[\]]+)\]\]", NEW):
    assert raw.lower().startswith("case:") or norm(raw) in {norm(t) for t in final}, raw
url = r"\((https?://[^)\s]+)\)"
assert re.findall(url, MD) == re.findall(url, NEW)
print("renamed %d titles, repointed %d links; longest title now %d characters" % (len(R), cnt[0], max(map(len, final))))
if "--write" in sys.argv:
    LM.write_text(NEW)
    print("wrote", LM)
