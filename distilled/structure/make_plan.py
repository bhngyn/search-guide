"""Write distilled/structure/plan.json from the hand-made grouping below.

Titles are given by unique prefix and expanded against the current lessons.md, so a typo fails loudly.
Checks that every technique title appears exactly once. Run: python3 -I distilled/structure/make_plan.py
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
MD = (ROOT / "distilled/lessons.md").read_text()
TITLES = []
for sec in re.split(r"^## ", MD, flags=re.M)[1:]:
    if "### Techniques" not in sec:
        continue
    tech = sec.split("### Techniques", 1)[1].split("### Worked cases", 1)[0]
    TITLES += re.findall(r"^\*\*(.+?)\*\*", tech, flags=re.M)
assert len(TITLES) == 243, len(TITLES)

PLAN = [
    ("Verification & provenance", [
        ("Trace the source", [
            "Trace every claim back", "Find the first uploader", "Count independent origins",
            "Map how your sources relate", "Read laterally", "Rate the source and the information",
            "Check whether the source is satire", "Open the study behind", "Leave the suspected author"]),
        ("Check the claim", [
            "Verify the premise", "Strip a statement down", "Search for evidence against",
            "Look for evidence from the time", "When numbers disagree", "Test claims against physical",
            "Check the official weather record", "Check dramatic explosion claims", "Check AI output line by line"]),
        ("Check images, video and files", [
            "Check an image fully", "Separate a borrowed image", "Convert a platform's upload time",
            "A correct location does not prove", "Validate leaked files", "Test an analysis tool on dates"]),
        ("Prepare and report", [
            "Prepare your sources before a crisis", "Grade your confidence", "Expect real footage to be called fake"]),
    ]),
    ("Images & video", [
        ("Search for the image", [
            "Check the file's details before", "Undo edits and clean up", "Crop to the part other people",
            "Run the same image through several", "Add words to the image search", "Follow the wrong image matches",
            "When image matching fails", "Search for other people's photos taken", "Treat AI image identification",
            "Test authenticity: earliest copy"]),
        ("Read what is in the frame", [
            "Zoom to full resolution", "Before you geolocate an image", "Read unfamiliar scripts",
            "Trace a technical symbol", "Decode licence-plate", "Date a photo from things that change",
            "Narrow the date with dated comparison", "Measure using a known object", "When software counts things"]),
        ("Video and audio", [
            "Gather every video of an event", "Get a TikTok video's", "Search video for moving things",
            "Search transcripts", "Listen to a video's sound"]),
        ("Synthetic and manipulated media", [
            "Read content credentials", "Flip between near-duplicates", "Treat manipulation detectors",
            "Treat an AI-image detector", "Look for the real footage a deepfake", "Check suspect audio twice",
            "Check suspected AI product images"]),
        ("Weapons, uniforms and symbols", [
            "Identify explosive ordnance", "Read a weapon's markings", "Identify a drone from the screen",
            "Judge a fighter's affiliation", "Read a symbol in context"]),
    ]),
    ("Geolocation & maps", [
        ("Read the clues", [
            "Collect every readable piece", "Treat EXIF GPS", "Place a photo through what the photographer",
            "Use the plants and animals", "Drop a pin"]),
        ("Narrow down the place", [
            "Narrow the search area by reasoning", "List the candidate spots", "Search the map for combinations",
            "Grid a large search area", "Search with big details", "Work out which way the camera faced",
            "Sketch the scene", "Identify unlabelled sites", "Match the ridgeline"]),
        ("Satellite and historical imagery", [
            "Never rely on one imagery provider", "Choose satellite imagery", "Look at more than true colour",
            "Use historical and dated imagery", "Step through historical imagery", "Check a satellite image's claimed date",
            "Explain patterns on the ground", "Read activity heat maps"]),
        ("Sun and shadow", [
            "Work out the date and time from shadows", "Get the time from the ratio", "Use a known time and a shadow",
            "Use the sun to rule out"]),
        ("Measure, model and track", [
            "Measure, then ask", "Check 3D models", "Place photos in a 3D model", "Work out a moving observer",
            "Use aircraft crossing a live feed"]),
    ]),
    ("Archives & the past", [
        ("", [
            "Search with the words used at the time", "Expect spelling variants", "Follow footnotes back",
            "Name the document type", "Use several newspaper archives", "Read the scanned page",
            "Limit book search by date", "Read sources in other languages", "Find material that has not been digitised",
            "Use local and offline sources", "Test an attribution against where", "Date a physical change",
            "Check a domain's ownership history"]),
    ]),
    ("Collecting & preserving", [
        ("", [
            "Save a copy before the page disappears", "Archive a post when you first see it", "Archive whole sources",
            "Capture everything you would need", "Match the archiving tool", "Save Telegram media",
            "To collect at scale", "Keep one untouched original", "Hash each file when you collect it",
            "Compare copies of a file by their hashes", "Keep a chain-of-custody log", "Describe each saved item",
            "Record provenance inside the data"]),
    ]),
    ("People, organizations & specialized collections", [
        ("Records and registries", [
            "Use web search to find the portal", "Ask which office is required", "Learn the industry's or agency's term",
            "Search printed identifiers", "Expect a structured database", "Test footage of force"]),
        ("People, groups and accounts", [
            "Before searching a name, list", "Separate a person from other people", "Record an account's numeric ID",
            "Find people through their groups", "Map the actors", "Look for what links leaders",
            "Search ad libraries", "Look at which hashtags", "Where the internet is censored"]),
        ("Companies, property and money", [
            "Read company filings", "Trace land and property", "Read the paperwork that projects",
            "Trace a component from the system", "Read patents", "Look for the lawsuit",
            "Follow cryptocurrency donations"]),
        ("Websites and infrastructure", [
            "Find out who backs a site", "Link anonymous sites", "Find copies of a fake site", "Find sites similar",
            "Find out who processes a site's payments", "See which networks connect", "Trace suspicious infrastructure"]),
        ("Aircraft and ships", [
            "Track aircraft by serial number", "Identify a ship by its IMO", "When you cannot visit a port"]),
        ("Asking people", [
            "Get library cards", "Call or write to the person", "Find an active community"]),
    ]),
    ("Query craft & operators", [
        ("Choose the words", [
            "Find the term of art, then search", "Search every name a place", "Keep your assumptions out",
            "Quote only the reliable fragment", "Search in the language and on the country", "In a language you don't read",
            "Look for words that mix two alphabets"]),
        ("Use operators", [
            "Limit the search to the authoritative", "Compare perspectives by running", "Find documents and files by file type",
            "Limit by time", "Fill in the blank", "Use proximity to find", "Exclude unwanted results",
            "Force literal matching"]),
        ("Read and manage results", [
            "Don't take the top result", "See results without personalization", "When stuck, remove terms",
            "Search a platform's own search", "Turn key queries into alerts", "Log where and how you searched"]),
    ]),
    ("Searching with AI — and checking it", [
        ("", [
            "Treat AI output as leads, never", "Use AI to find vocabulary", "Write deep-research prompts",
            "Give the model documents", "Ask specific questions about images", "Use a language model to narrow a geolocation",
            "Open every citation and check", "Judge the quality of each cited source", "Never trust AI on facts about named",
            "Ask the AI to argue against", "Run the same prompt through several", "Check batch output",
            "Check a file for hidden text", "Choose the right tool for the job", "Test a tool on your topic",
            "Before a new tool joins", "Test software instructions yourself", "Decide for each task whether AI",
            "Log the model, tier and date"]),
    ]),
    ("Sensemaking & the research process", [
        ("Frame the question", [
            "Define the question before", "Work out why a search is hard", "Check your assumptions when results",
            "Ask what never gets posted", "Decide when to stop"]),
        ("Weigh the evidence", [
            "Confirm a fact through independent routes", "When reputable sources disagree", "Look for the competing explanation",
            "Test a correlation", "Treat \"not found\"", "When something surprises you", "Treat online material as one piece",
            "Use AI output as leads, not findings", "Turn to people and paper records"]),
        ("Work with data", [
            "Join datasets on a unique key", "Check that a tool processed", "Tag every verified item",
            "Estimate deaths from the records", "Don't let a map or chart"]),
        ("Keep records and report", [
            "Keep a running research log", "Keep a list of your sources", "For long inquiries", "Write a short summary",
            "Compare search paths", "Write the report for its readers"]),
    ]),
    ("Working safely & ethically", [
        ("Ethics and privacy", [
            "Collect only what the question needs", "List everyone your work could", "Treat public data as private",
            "Handle leaked and breached data", "Treat a location track", "Test whether what you publish",
            "Show only what the finding needs", "Describe people and evidence", "Learn to recognise sexual violence"]),
        ("Opsec", [
            "Plan your opsec from a threat model", "Weigh a research identity", "Hide your connection",
            "Keep your own phone", "Vary your sources", "Know what your tools reveal", "Don't let your research alert",
            "Stay passive", "Check what your own files reveal", "Check a suspicious pop-up", "Prepare for attacks"]),
        ("Wellbeing", [
            "Reduce the impact of graphic material", "Know the warning signs of vicarious trauma",
            "Make resilience a team practice"]),
    ]),
]

# Archives tool notes that move to Collecting & preserving (matched by prefix of the note text after "- ")
TOOL_MOVES = {"from": "Archives & the past", "to": "Collecting & preserving", "prefixes": [
    "Wayback Machine browser extension and Save Page Now",
    "**archive.today (archive.is) for saving social media posts**",
    "**CyberChef for file hashes**",
    "**Bellingcat's Auto Archiver**",
    "**ArchiveWeb.page browser extension**",
    "**Telegram's Export chat history**",
    "**File hashing with built-in commands**",
    "**Free tools for checking video files you receive**",
    "**NDSA Levels of Digital Preservation**",
]}

INTROS = {
    "Collecting & preserving": (
        "Online material can disappear at any time. Platforms remove posts, often through automated filters, and "
        "pages change or go offline without notice. So save what you find as soon as you see it, in a form that you "
        "can later show is complete and unchanged. The Berkeley Protocol treats collection and preservation as two "
        "separate stages of an investigation. This chapter covers both. It explains how to capture a page, a post or "
        "a whole source together with its context, and how to keep each file you collect unchanged, described and "
        "traceable, with hashes and a chain-of-custody log."),
}


def expand(prefix):
    hits = [t for t in TITLES if t.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]


out = {"chapters": [], "tool_moves": TOOL_MOVES, "intros": INTROS,
       "notes": "Groups only for chapters with 20 or more techniques. A group with an empty name means no sub-headings."}
seen = []
for name, groups in PLAN:
    gs = []
    for gname, prefixes in groups:
        titles = [expand(p) for p in prefixes]
        assert len(titles) >= 3, gname
        seen += titles
        gs.append({"name": gname, "titles": titles})
    n = sum(len(g["titles"]) for g in gs)
    assert (len(gs) == 1 and not gs[0]["name"] and n < 20) or (3 <= len(gs) <= 6 and all(g["name"] for g in gs)), name
    out["chapters"].append({"name": name, "groups": gs})
    print("%-50s %3d techniques, %d groups" % (name, n, len(gs) if gs[0]["name"] else 0))
dup = {t for t in seen if seen.count(t) > 1}
assert not dup, dup
assert set(seen) == set(TITLES), set(TITLES) - set(seen)
print("all %d titles placed exactly once" % len(seen))
(ROOT / "distilled/structure/plan.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
