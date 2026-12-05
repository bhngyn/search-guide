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

# ---------- 1. Cover a face completely ----------
new_technique_after("Ask for consent before you republish footage of people",
    "**Cover a face completely, and hide every other route to the person.** Blurring or pixelating a face does not reliably hide it. "
    "WITNESS's 2026 archiving guide warns that blurring tools leave visual information in the image, and that AI tools are increasingly able to reconstruct the face from it. "
    "Covering the area fully, for example with a solid black square, is more effective, although viewers may find it harsh. "
    "A face is also not the only way to identify someone. Check the copy you will publish for a distinctive voice or accent, scars, tattoos, clothing, names and titles spoken aloud, number plates, addresses, landmarks in the background, and metadata. "
    "In a scene with several people, check for bystanders who are not the subject. "
    "Reposting the original social media post can expose the account that posted it, even when your copy of the video is redacted. "
    "Make these changes on a copy, and keep the original unchanged in secure storage. "
    "Decide in advance whether you will also hide alleged perpetrators. Some organisations hide them to protect their safety and their right to a fair trial, and others show them to hold them accountable. "
    "Footage does not have to be shown at all: where showing it could harm the people in it, describe it in words. "
    "See: [[Test whether what you publish gives away a private place]]; [[Keep one untouched original and work only on copies]]. "
    + "; ".join([ARCH("160"), FG("178, 182–183"),
                 cite("Concealing Identity in Interviews", 2014, "1", "concealing-identity")]))
edit_technique("Ask for consent before you republish footage of people",
    see_add="[[Cover a face completely, and hide every other route to the person]]")

# ---------- 2. Detectors ----------
edit_technique("Treat manipulation detectors as weak evidence",
    append="A 2026 WITNESS tip sheet, collected from fact-checkers, gives three checks to make before you rely on a detector. "
    "First, run a control sample: give the tool a file you know is authentic, with a similar file type, resolution, lighting and subject, to see how it behaves on real files of that kind. "
    "Second, download the content from each platform where it appears and test every version, because a detector may have been trained on one platform's file format and not another's. "
    "Third, check the tool's minimum length for audio or video, because some clips may be too short for a reliable result. "
    "WITNESS also reported in 2025 that in 36% of the cases it analysed, some of the most advanced detection tools did not give reliable results, because of factors such as heavy compression or training data that did not represent the content.",
    see_add="[[Test an analysis tool on dates when nothing happened]]",
    cites_add="; ".join([cite("AI Detection Tips For Fact-Checkers", 2026, "1–2", "ai-detection-tips-for-fact-checkers"),
                         cite("Overview of TRIED: WITNESS' Truly Innovative and Effective AI Detection Benchmark", 2025, "3",
                              "tried-truly-innovative-and-effective-ai-detection-benchmark")]))
insert_after_sentence("Check suspect audio twice: is it AI, and is it this person?",
    "Ask for the original file, because a recording played on one device and captured on another loses detail.",
    "When the audio is part of a video, separate the audio from the video and analyse each on its own.")
edit_technique("Check suspect audio twice: is it AI, and is it this person?",
    cites_add=cite("Things to know before using AI detection tools", 2025, "3", "things-to-know-before-using-ai-detection-tools"))

# ---------- 3. AI maker's own detector ----------
new_technique_after("Treat manipulation detectors as weak evidence",
    "**Try the AI maker's own detector, and treat no result as no answer.** There are two kinds of AI detection. "
    "The first kind analyses a file after it has circulated and gives a probability that AI made or changed it. "
    "The second kind reads a signal attached when the file was made, such as an invisible watermark, a fingerprint or a content credential. "
    "Some AI companies publish detectors of the second kind for their own products. "
    "A September 2026 WITNESS report describes the fake videos that spread after a glacial collapse on the Nepal–Tibet border on 26 August 2026. "
    "AFP ran the most viral fake through Google's SynthID detector, which confirmed that it came from Google's tools. "
    "Meta's online detector flagged an AI video of a dam collapse and an elephant-rescue clip. "
    "These detectors have limits. In a test by WITNESS and Indicator, 7 of 13 AI providers had no public detector. "
    "Most of the detectors that existed recognised only their own company's output, and several were fooled by ordinary handling, such as a crop or a photograph of a screen. "
    "Open-source AI models can be run without adding any mark. "
    "So when a maker's detector finds nothing, you have learned only that one company's mark is absent. "
    "Use these detectors alongside ordinary verification, not in place of it. "
    "See: [[Treat manipulation detectors as weak evidence]]; [[Read content credentials as a file's history, not as proof]]. "
    + NEPAL("4, 10–11"))
add_tool_note("Images & video",
    "- **AI makers' own detectors, such as Google's SynthID detector** (2026): [unverified]. WITNESS reported in September 2026 that Google's and Meta's detectors identified fake flood videos, and that 7 of 13 AI providers tested had no public detector. Not tested for this guide. (" + NEPAL("10") + ")")

# ---------- 4. Case: Gyirong ----------
CASE_G = "\n".join([
    "- **Case: The border-post footage that was called AI** (" + NEPAL("8, 13") + ")",
    "- *The question:* On 26 August 2026 a glacial collapse on the Nepal–Tibet border sent a wall of ice, rock and water down the Bhote Koshi and Trishuli valleys. Within hours, social media filled with footage of the disaster. A WITNESS report says some of it was real and a great deal of it was not. One clip was security-camera footage showing floodwaters destroying the Gyirong border crossing. People questioned whether it was AI-generated, because the colours of trees, buildings and trucks shift partway through the clip. The task was to find out whether the clip was real.",
    "- *The obvious approach:* The obvious approach is to judge the clip by how it looks, or to run it through an AI detector. Neither settles the question. A colour shift looks like a fault, but it does not show what caused the fault. The WITNESS report also shows how unsteady detectors were on footage from this disaster. On a compilation of three clips shared as security-camera footage, one tool rated the first clip over 89% likely to be AI and the second 54.9%, and could not reach a view on the third. Another outlet ran what appears to be the same compilation through a different tool and got more than 99%. The report says verifying the Gyirong clip was not about detection tools. It describes checks made by several outlets and does not give their order.",
    "- *How the search went:*",
    "  1. The Associated Press published the footage. The fact-checking site Snopes traced the version circulating online to a logo from Annapurna Post, a Nepali outlet, which had published it on 26 August, the day of the collapse.",
    "  2. Snopes noted that drone footage taken afterwards confirmed that the structure had been destroyed.",
    "  3. **Key step:** Shayan Sardarizadeh, a journalist at BBC Verify who was repeatedly asked whether the clip was AI, treated it as a view of a real place that could be found. He geolocated the position of the camera, and the features in the clip matched satellite imagery of the location. A camera position that matches satellite imagery is evidence that no detector score can give.",
    "  4. He found other footage from the same crossing that corroborated the clip.",
    "  5. His analysis concluded that the colour shift appears to be an artefact of how the clip was captured from playback software.",
    "- *The answer:* The clip was authentic security-camera footage of the Gyirong border crossing being destroyed. WITNESS calls it among the most important authentic evidence of the disaster. Its first publisher was traced, the camera position matched satellite imagery, and drone footage and other footage confirmed it. The colour shift that raised the doubt appears to come from re-recording the clip from playback software, not from AI.",
    "- *The lesson:* A visual fault is not proof of AI, and a detector score is not proof either way. Check doubted footage the ordinary way: find who published it first, locate the camera, and look for independent footage of the same place. Then try to explain the fault that raised the doubt. The same report describes the reverse problem: AI clips styled as security-camera footage, one with an on-screen timestamp that stayed fixed while the scene and the camera angle changed.",
    "- *Techniques used:* [[Expect real footage to be called fake; show your working]]; [[Find the first uploader, not the aggregator]]; [[Treat manipulation detectors as weak evidence]]",
])
add_case_after("The Amsterdam street that never existed", CASE_G)

# ---------- 5. Case: Dokmanović ----------
DOK = cite("Video as Evidence: Filming Long After a Crime – Case Study", 2015, "1–2", "video-evidence-case-study-filming-long-crime")
CASE_D = "\n".join([
    "- **Case: The alibi video and the walnut tree** (" + DOK + ")",
    "- *The question:* In November 1991 Serbian soldiers moved more than 200 people from a hospital in Vukovar, Croatia, to a prison camp on a farm called Ovčara, where they beat and killed them. Slavko Dokmanović, then President of the Vukovar Municipality, was charged at the International Criminal Tribunal for the former Yugoslavia (ICTY). He pleaded not guilty and said he was nowhere near the farm at the time. His defence lawyer introduced a video of Dokmanović and colleagues travelling in a car along rural roads, with a time and date stamp that matched the time and date of the killings. The task was to test whether the video showed what he said it showed.",
    "- *The obvious approach:* The obvious approach is to accept the time and date stamp. If the stamp is right, the video seems to place him away from the farm. But a stamp shows only what the camera's clock said. It does not show where the camera went. The WITNESS case study does not report any test of the stamp itself. The prosecution did not trust the video and tested the route it showed instead.",
    "- *How the search went:*",
    "  1. The prosecution sent a crime-scene investigator, Vladimir Dzuro, to Vukovar.",
    "  2. Dzuro drove the route Dokmanović said he had taken on the afternoon of 21 November 1991, and filmed it. He filmed the way a professional crime-scene videographer does: a very slow 180-degree pan while the vehicle was stopped, then a steady wide shot while driving along the route.",
    "  3. **Key step:** Back from the field, Dzuro and his team watched the two videos side by side. Dzuro's video was reference footage, filmed on purpose along the claimed route, so the alibi video could be checked against it. They did not match. The alibi video did not show Dokmanović going from Point A to Point B, as he claimed. It showed him going from Point A back to Point A, so he must have made a U-turn.",
    "  4. The end of the alibi tape showed only buses, part of the roof of a house and the top of a tree. The prosecutor brought in an expert in dendrology, the science of trees. Using the pattern of the branches, the expert established that the walnut tree at the end of the investigator's clip did not match the tree at the end of Dokmanović's video. The case study says no two trees have the same branch pattern.",
    "- *The answer:* The alibi video did not show the journey Dokmanović claimed. This did not prove that he was at the farm. It undermined his alibi and his credibility, and once the prosecution had shown that he lied about his alibi, the judges found it difficult to trust other statements he made under oath. Dokmanović took his own life nine days before the verdict was due, so no verdict was issued.",
    "- *The lesson:* A time stamp shows what the camera's clock said, not where the camera was. Test a claimed route by filming reference footage of it and comparing the two side by side. A single tree can be matched, like a building, when an expert compares it. The case study notes that the video alone did not prove the lie: the video combined with an expert's analysis did. State what a result shows and what it does not: a broken alibi is not proof that the person was there.",
    "- *Techniques used:* [[A correct location does not prove the event]]; [[Before geolocating an image, check it has hard anchors]]",
])
add_case_after("The execution site in the Benghazi sand", CASE_D)

# ---------- 6. yt-dlp ----------
new_technique_after("Match the archiving tool to the job",
    "**Download a video with the platform's metadata, and name it by its IDs.** A video you download from a platform is usually not the file the person uploaded. "
    "Most platforms offer only derivatives, which are lower-bandwidth copies made for streaming, without the original file's metadata. "
    "So save the best quality on offer, and save the platform's own record of the post with it. "
    "WITNESS's 2026 archiving guide does this with yt-dlp, a free downloader that runs from the command line. "
    "yt-dlp downloads the best available quality by default. "
    "The option `--write-info-json` writes a `.info.json` file beside the video, holding the platform's metadata for the post, which can support verification later. "
    "Name each file from the video ID, the upload date or the uploader ID, using yt-dlp's `--output` option. "
    "Avoid titles and uploader names in file names, because they are often too long and contain characters that cause problems for software and backups. "
    "The 2026 guide does not discuss platforms' terms of service. A 2014 WITNESS chart noted that downloading videos that are not your own from YouTube, where YouTube offers no download link, broke YouTube's terms of service at that time. "
    "Find out the position for the platform and the country you work in, and record your decision. "
    "See: [[Match the archiving tool to the job]]; [[Capture everything you would need to prove what you saw]]; [[Know what your tools reveal, and use material lawfully]]. "
    + "; ".join([ARCH("73–74"), cite("Transferring Human Rights Video Online", 2014, "2", "transferring-human-rights-video-online")]))
add_tool_note("Collecting & preserving",
    "- **yt-dlp options, and Stacher.io** (2026): [still works] for the option names. `--write-info-json`, `--output` (`-o`), `--format` (`-f`), `--list-formats` (`-F`), `--batch-file` (`-a`) and `--cookies-from-browser` are all in the option list of yt-dlp version 2026.11.23, checked on 5 December 2026. [unverified] for downloads, which were not tested for this guide. WITNESS's 2026 archiving guide says `--batch-file` reads a text file with one URL per line, `-F` lists the formats on offer and `-f` picks one. For sites that need a login (it names x.com), the guide says to log in with a browser, close the browser and pass the session with `--cookies-from-browser firefox`, and it recommends Firefox because Chrome on Windows may lock its cookie database. Stacher.io is a graphical app for yt-dlp for people who do not use the command line. It is not open source. (" + ARCH("72–75") + ")")

# ---------- 7. Ask for the original ----------
new_technique_after("Save Telegram media as files, and export whole channels",
    "**Ask the sender for the original file, not a compressed copy.** The camera original is the file that holds the most evidence. "
    "Its embedded metadata can show where the video comes from, such as the date it was recorded or the location. "
    "Whenever you can, get a video from the person who filmed it, and ask for that file. "
    "For videos found on social media, consider asking the uploader for the original: WITNESS notes that the Bangladesh Protest Archive team tried to find uploaders and ask them for original copies. "
    "Contact can put a person at risk, so first decide whether it is safe to reach them, and how. "
    "Tell the sender how to send the file, because chat apps often re-compress photos and videos and strip their metadata. "
    "WITNESS's 2026 archiving guide gives three workarounds. On WhatsApp, send the video as a \"Document\". On Telegram, send it as a \"File\". On Signal, zip the video before sending, which has a 100 MB limit. "
    "The guide shows the metadata of a camera original beside that of the same video after it was sent through Signal, and notes that this information is often lost when a file is compressed or transcoded. "
    "See: [[List everyone your work could put at risk]]; [[Find the first uploader, not the aggregator]]; [[Save Telegram media as files, and export whole channels]]. "
    + ARCH("63, 78, 80–81"))

# ---------- 8. Keep one untouched original ----------
edit_technique("Keep one untouched original and work only on copies",
    append="WITNESS's 2026 archiving guide adds four points. "
    "Do not rename or reorder files that a camera or phone named. The names can show the type of camera and the order of recording, and other documents may refer to them. "
    "Some professional video formats keep their clips in a set folder structure that the video needs, so copy the whole folder tree unchanged. "
    "Rename a file only when its name is very long or has spaces or characters that software cannot handle, and log the old name and the new one. "
    "A synced folder is not a backup, because a file deleted or changed in one place is deleted or changed in the other. "
    "RAID, a way of spreading data across several drives in one box, is not a backup either. It lets you rebuild data when a drive fails, but it does not let you recover a file that was deleted, corrupted or altered. "
    "If your organisation is under threat, consider keeping a copy with another organisation that you trust and that does not face the same threats.",
    cites_add=ARCH("55, 87–88, 105, 109–110"))

# ---------- 9. Hashing ----------
T9 = "Hash each file when you collect it, and recheck it later"
insert_after_sentence(T9, "SHA-256 is the usual choice today.",
    "Older functions such as MD5 and SHA-1 can catch accidental damage, for example from an interrupted transfer. But someone can deliberately make a different file with the same hash, so use a collision-resistant function such as SHA-256 or SHA-512 for material that may become evidence.")
insert_after_sentence(T9, "On macOS, run `shasum -a 256 filename`.",
    "Always give the option, because `shasum` with no option uses SHA-1.")
insert_after_sentence(T9, "Compute it when you collect the file, or use a capture tool that does, and write it in your custody log.",
    "With each hash, record the file it belongs to, the hash function you used and the date.")
edit_technique(T9, cites_add=ARCH("41–44"))

# ---------- 10. Packages ----------
new_technique_after("Describe each saved item so others can use it later",
    "**Package each item with its documentation.** Keep each video, or each set of files that belong together, in its own clearly named folder. "
    "WITNESS's 2026 archiving guide calls this an information package, like putting physical evidence into a labelled evidence bag. "
    "Put a text file in the folder with the key facts: IDs, the source and chain of custody, context, hashes, and rights and restrictions. "
    "Keep files that were created or posted together in one package, in their original order, and do not mix in unrelated files. "
    "To make later changes detectable, add a manifest, which is a list of every file in the package with its hash. "
    "This works like a tamper-evident seal: it cannot stop changes, but it shows that a change happened. "
    "BagIt is a standard for packages built this way, and DART is a free, open-source tool that creates and checks them. "
    "Do not put private information in such a package unless you are willing for it to be preserved and possibly shared. "
    "See: [[Describe each saved item so others can use it later]]; [[Hash each file when you collect it, and recheck it later]]; [[Keep a chain-of-custody log for every item]]. "
    + ARCH("55, 89–94"))
add_tool_note("Collecting & preserving",
    "- **DART for BagIt packages, and Fixity Pro for scheduled hash checks** (2026): [unverified]. WITNESS's 2026 archiving guide describes DART as a free, open-source tool that creates and validates BagIt packages. It describes Fixity Pro as an open-source desktop app that re-hashes files on a schedule and reports files that were changed, added, removed, or moved or renamed. The guide suggests scanning after moves to new storage and on a routine schedule, for example yearly. Neither tool was tested for this guide. (" + ARCH("94, 110–111") + ")")

# ---------- 11. Verifiable footage ----------
new_technique_after("Listen to a video's sound for clues",
    "**Know what verifiable footage contains, and ask your source for it.** People trained to film for evidence build checks into their footage. "
    "Knowing these checks tells you what to look for in a clip, and what to ask of someone who is about to film for you. "
    "WITNESS's field guide gives a test: could someone who does not know the place summarise what happened, and draw an accurate map of the scene, from the video alone? "
    "Footage that passes the test has several parts. "
    "The filmer says the date, time and place aloud, or holds up a written note, or films a clock, a newspaper front page, a street sign or a landmark. "
    "There is a very slow 360-degree pan, then wide, medium and close shots, each held for 10 seconds or more. "
    "If recording stopped, the next clip starts on the spot where the last one ended, so that the clips overlap. "
    "WITNESS's 2025 guide to filming after air strikes adds three things. "
    "The filmer says at the start how they will move through the scene, for example starting in one corner and moving clockwise. "
    "The filmer shows the weather, the horizon and the sun or moon. "
    "And craters or remnants of munitions appear in the same shot as nearby shops, homes or the street, so that investigators can place them. "
    "Treat each of these as a claim to test. The field guide's own verification section says a spoken or written date is one place to start, but the filmer could make it up. "
    "Narrated footage may also carry the names and contact details of the filmer and witnesses, so check for them before you share it. "
    "A filmer should give their name only when that is safe. The written note is the option for a filmer who must stay anonymous. "
    "See: [[Work out date and time from shadows; expect two answers]]; [[Test authenticity: earliest copy, then physical consistency]]; [[Check what your own files reveal before you share them]]. "
    + "; ".join([FG("63–65, 104, 175"), cite("Filming the Aftermath of Aerial Attacks", 2025, "8–9, 13", "filming-the-aftermath-of-aerial-attacks")]))

# ---------- 12. Livestreams ----------
edit_technique("Gather every video of an event, starting with livestreams",
    append="A livestream may not stay online, so capture it. WITNESS's 2021 guide says livestreams can generally be downloaded only after the broadcast ends, and that some platforms kept streams only for a limited time or only if the streamer had turned saving on. "
    "If a stream may not be saved, record your screen while it runs, and note in your log that the file is a screen recording and not the platform's file. "
    "A screen recording also captures comments as they are posted, which can give context but can expose the people commenting. "
    "Fixed cameras near the scene are a second source to ask about quickly, such as a shop's surveillance camera or a police body or dashboard camera. A 2020 WITNESS guide for US immigration advocates warns that surveillance footage is often recorded over within a few days.",
    cites_add="; ".join([cite("Downloading Livestreams and Other Videos from Social Media", 2021, "5, 8", "downloading-videos"),
                         cite("PART 1- Legal Guide: Video as Evidence U.S. Immigration", 2020, "46", "part-1-video-as-evidence-guide-u-s-immigration-law")]))
add_tool_note("Images & video",
    "- **How long platforms kept livestreams** (2021): [unverified]. WITNESS reported in 2021 that Twitter kept finished streams, YouTube kept them but let the streamer unlist them, Instagram kept them for 30 days in the streamer's private Live Archive, and Twitch kept them only if video on demand was turned on, and then for 14 to 60 days. These periods have probably changed. (" + cite("Downloading Livestreams and Other Videos from Social Media", 2021, "8", "downloading-videos") + ")")

# ---------- 13. Own files ----------
edit_technique("Check what your own files reveal before you share them",
    append="Content credentials, the signed records that some cameras and apps attach to a file, are a newer way to give yourself away. "
    "A 2026 WITNESS report says they can carry personal information that the user added, sometimes without being told what that means, and that details such as location data, device identifiers or a certificate serial number can be cross-referenced to identify a person. "
    "Checking a credential can also expose you, because verifying content creates a record of who checked what, from where and when. "
    "For video, WITNESS's 2026 archiving guide says that transcoding, which means re-encoding a video into a new file with a tool such as HandBrake, VLC or FFmpeg, usually drops the original's metadata, such as camera and GPS details. Then check what is left with ExifTool.",
    see_add="[[Read content credentials as a file's history, not as proof]]",
    cites_add="; ".join([cite("C2PA Content Credentials and the Surveillance Risk: Adversarial Scenarios and Governance Gaps in the Content Provenance Ecosystem", 2026, "11–12", "c2pa-privacy"),
                         ARCH("156–157")]))

# ---------- 14. Three lists ----------
new_technique_after("Define the question before you search",
    "**List what you must prove, what you hold and what is missing.** When the aim is accountability, plan your collection against what has to be proved. "
    "WITNESS's field guide describes a collection plan as three lists: the elements of the crime that must be proved, the evidence already collected for each element, and the evidence still needed. "
    "Lawyers break every crime into elements, and each must be proved. "
    "Without a lawyer, you can find the elements by searching for the country's penal code or criminal code and using find-in-page for the offence. "
    "For international crimes, use the Elements of Crimes published by the International Criminal Court (ICC), or ask a law librarian. "
    "The ICC's case against Ahmad Al Faqi Al Mahdi shows one body of footage doing several jobs. He was tried for destroying religious and historic buildings in Timbuktu, Mali, after armed groups took control of the city in 2012. "
    "According to a WITNESS field note, footage of the monuments before, during and after their destruction helped prove the act. "
    "Interviews in which he explained why he took part helped prove his knowledge and intent. "
    "Footage of the armed groups' flag, military vehicles and uniformed patrols helped prove that there was an armed conflict. "
    "Clips of him using a pickaxe and meeting his morality brigade helped show his role. "
    "See: [[Define the question before you search]]; [[Look for what links leaders to the events]]; [[Tag every verified item from one shared list]]. "
    + "; ".join([FG("76, 83"), cite("VAE: Capturing Multiple Elements of a Crime on Camera – Field Note", 2021, "1–5", "multiple-elements-crime")]))

# ---------- 15. Leaders ----------
edit_technique("Look for what links leaders to the events",
    append="WITNESS's field guide sets out the three things a prosecutor must show to hold a commander responsible for crimes that others committed: the commander had effective command and control, knew or should have known of the crimes, and failed to act to stop them. "
    "Effective command means actual power to make and carry out decisions, not power on paper. "
    "Footage that shows no crime can help prove it. At the International Criminal Tribunal for the former Yugoslavia (ICTY), the prosecution used a video of a speech that General Mladić gave at a New Year's Eve party. "
    "In it he named the members of the \"inner core\" of his Main Staff, which made the most important decisions, including General Tolimir, who was not at the party. "
    "The judges relied in part on the speech to conclude that Tolimir was a member of that inner circle, and he was convicted in December 2012. "
    "So keep speeches and footage of ceremonies and social events, even when their use is not yet clear.",
    cites_add=FG("36–37, 119–121"))

# ---------- 16. Perpetrator footage ----------
edit_technique("Show only what the finding needs, and record hard decisions",
    append="Take extra care with footage that perpetrators filmed themselves. Before you republish or link to it, ask why it was made. "
    "WITNESS's field guide lists questions to ask: was it made to spark fear, to dehumanise a person or community, to glamorise violence and recruit, or to entertain the abusers? "
    "Republishing can serve those aims and can harm the people shown again. "
    "In Malaysia, police filmed detainees forced to strip. When the videos aired on local television after they became public in 2005, one survivor recognised herself and asked people to stop circulating them. "
    "You can report on such footage without showing it or linking to it, as many newspapers do with hostage and execution videos.",
    cites_add=FG("185"))

# ---------- 17. Consent: withdrawn videos ----------
insert_after_sentence("Ask for consent before you republish footage of people",
    "If sharing would likely put someone at risk and you cannot get consent, do not share the footage.",
    "If the uploader has since removed the video or made it private, the reason may be the safety of the filmer, the uploader or the people in it. Assess the risk again before you cite or show your saved copy.")
edit_technique("Ask for consent before you republish footage of people", cites_add=FG("173"))

# ---------- 18. Describe each item ----------
edit_technique("Describe each saved item so others can use it later",
    append="WITNESS's 2026 archiving guide adds two fields to record. "
    "First, if you knowingly collect AI-generated or AI-manipulated media, for example to study a disinformation campaign, label it as such. Record what is known about it, such as the AI model or platform, the kind of change, the prompt, the creation date and any media it drew on, and say plainly what you could not find out. "
    "Second, add a graphic-content field, so that colleagues are warned before they open an item. The guide's example uses a scale from 0, for no graphic imagery, to 4, for a sustained level of violence.",
    see_add="[[Reduce the impact of graphic material]]",
    cites_add=ARCH("70, 79, 119, 122"))

# ---------- 19. File details / TinEye ----------
edit_technique("Check the file's details before searching the image",
    append="Read the right date field. A 2025 verification guide by WITNESS Africa notes that in Windows file Properties, \"Date taken\" is the date of capture, while \"Created\" is the date the file was created on your computer when you downloaded it.",
    cites_add=cite("Community-based Approaches to Verification", 2025, "70", "community-based-approaches-to-verification"))
edit_technique("Run the same image through several engines",
    append="In TinEye, sort the results by Oldest to find the earliest use. The same WITNESS Africa guide notes that TinEye's \"first found\" date is the date its crawler found the image, not the date the image was published.",
    cites_add=cite("Community-based Approaches to Verification", 2025, "85–86", "community-based-approaches-to-verification"))

# ---------- 20. Shutdowns ----------
new_technique_after("Convert upload times to the time where the event happened",
    "**Expect weaker evidence for footage filmed during an internet shutdown.** An upload time normally helps show that a video existed by a certain moment. "
    "Footage filmed while the internet was cut lacks that anchor, because it could not be uploaded right away. "
    "WITNESS's guidance for people who document during shutdowns, last reviewed in January 2020, lists what else may be missing. "
    "Fewer other videos may exist to corroborate it. The file may have passed through many hands offline, so its source is harder to trace. "
    "The filmer may have had to delete the original or get rid of the phone. Details may be forgotten if the app could not record metadata offline. "
    "Location metadata recorded offline can also be wrong: if an app takes the location from a look-up on the device and not from its sensors, it may record the last place where the device had a data connection. "
    "So rely more on what is visible in the frame, and ask how the file reached you. "
    "Try to get the original from the filmer, which WITNESS says gives a shorter and more complete chain of custody. "
    "See: [[Convert upload times to the time where the event happened]]; [[Treat EXIF GPS as a lead to check]]; [[Ask the sender for the original file, not a compressed copy]]. "
    + cite("Documenting During Internet Shutdowns: Full Blog Series", 2021, "9–12", "documenting-during-internet-shutdowns-full-blog-series"))

P.write_text(md)
print("ok", md.count("library.witness.org"), "library citations")
