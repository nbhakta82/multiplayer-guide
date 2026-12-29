"""Content of the video "How multiplayer works": chapters, beats, narration, screens.

Each chapter is a dict: title, tab (short label), html (the screen), beats (narration; beat n reveals every element with
data-step <= n, shows data-only == n, and highlights data-hl == n). A beat may be a (caption, spoken) pair.
Highlight boxes come from assets/screens/boxes.json, written by capture_screens.py (percent of the screenshot).
Screens come from a made-up example project, or are drawings marked "Illustration". The video is generic: never show a
real project, a colleague's name or patient information.
"""
import json
from pathlib import Path

BOXES = json.loads((Path(__file__).resolve().parent / "assets" / "screens" / "boxes.json").read_text())


def box(shot_name, name, label, step, below=False, right=False):
    x, y, w, h = BOXES[shot_name][name]
    x, y = max(x, 0.3), max(y, 0.3)
    w, h = min(w, 99.4 - x), min(h, 99.4 - y)
    pos = "top:100%;margin-top:10px" if below else "bottom:100%;margin-bottom:10px"
    pos += ";right:-5px;left:auto" if right else ""
    tag = f'<span class="hlab" style="{pos}">{label}</span>' if label else ""
    return f'<div class="hbox" data-only="{step}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%">{tag}</div>'


def shot(img, marks="", step=None, title="github.com", after=None):
    attr = f' data-only="{step}"' if step else f' data-step="{after}"' if after else ""
    return (f'<div class="browser"{attr}><div class="win-bar"><i></i><i></i><i></i><span>{title}</span></div>'
            f'<div class="shot"><div class="zoom"><img src="assets/screens/{img}.png">{marks}</div></div></div>')


def steps(items):
    """items: (text, small, beat to highlight)"""
    lis = "".join(f'<li data-hl="{hl}"><b class="n">{i + 1}</b>{t}{f"<small>{s}</small>" if s else ""}</li>'
                  for i, (t, s, hl) in enumerate(items))
    return f'<ul class="steps">{lis}</ul>'


def two(left, right):
    return f'<div class="two"><div class="left">{left}</div><div class="right">{right}</div></div>'


def window(title, inside):
    return (f'<div class="browser"><div class="win-bar"><i></i><i></i><i></i><span>Illustration &middot; {title}</span></div>'
            f'<div class="chat">{inside}</div></div>')


def chat(messages, title="Your AI assistant"):
    """messages: (who, text, from which beat)"""
    return window(title, "".join(f'<div class="msg {"you" if who == "You" else "ai"}" data-step="{step}"><b>{who}</b>{text}</div>'
                                 for who, text, step in messages))


def cards(items, kind=""):
    """items: (title, text, beat, extra class)"""
    body = "".join(f'<div class="card {extra}" data-step="{step}" data-hl="{step}"><h3>{h}</h3><p>{p}</p></div>'
                   for h, p, step, extra in items)
    return f'<div class="cards {kind}">{body}</div>'


def flow(items):
    """items: (who, name, text, beat that highlights it, kind)"""
    out = [f'<div class="fstep {kind}" data-hl="{step}"><span>{who}</span><b>{name}</b><p>{text}</p></div>'
           for who, name, text, step, kind in items]
    return '<div class="flow">' + '<div class="arr">&#8594;</div>'.join(out) + "</div>"


def title_card(h1, h2, end=False):
    extra = ('<p class="by">Guide: <b>nbhakta82.github.io/multiplayer-guide</b></p>' if end else
             '<p class="by">Nickhill Bhakta &middot; St. Jude Global</p>')
    toc = "" if end else "{TOC}"
    return (f'<img class="t-logo" src="assets/st-jude-global-logo.png" alt="St. Jude Global">'
            f'<div class="t-main"><span class="t-kicker">Multiplayer &middot; for project teams</span><h1>{h1}</h1><h2>{h2}</h2>'
            f'<div class="t-rule"></div>{extra}</div>{toc}')


CH = []

CH.append(dict(tab="Welcome", title="Welcome", kind="title",
    html=title_card("How multiplayer works", "One project, several people, and an AI assistant to do the technical work"),
    beats=["Welcome. This short video shows how a team changes one project together, using AI assistants. It is for "
           "people who are new to AI tools, and new to GitHub."]))

CH.append(dict(tab="The idea", title="One approved version, many people", html="""
<div class="hub">
  <div class="people">
    <div data-step="1" data-hl="1"><b>You</b>tell your AI assistant what to change</div>
    <div data-step="1" data-hl="1"><b>A colleague</b>does the same with theirs</div>
    <div data-step="3" data-hl="3"><b>A reviewer</b>answers questions, without AI</div>
  </div>
  <div class="updown" data-step="2">&#8645;</div>
  <div class="center" data-step="2" data-hl="2">One approved version on GitHub<small>checked automatically &middot; every change recorded &middot; any change can be undone</small></div>
</div>""", beats=[
    "Multiplayer means several people working on one project at the same time. It can be a website, a dashboard, a "
    "model, or a set of documents. You do not write any code. You say what you want, in your own words.",
    "A website called GitHub keeps one approved version. Every change is checked automatically and recorded, and any "
    "change can be undone.",
    "Reviewers take part without any AI assistant. They answer questions.",
]))

CH.append(dict(tab="Your part", title="Find your part", html=cards([
    ("Reviewer", "Answers questions or says what is wrong. No AI, no account needed.", 1, ""),
    ("Editor", "Tells an AI assistant what to change.", 2, ""),
    ("Trusted publisher", "An editor whose changes go live without waiting, and who can also approve other people's.", 3, ""),
    ("Lead", "Approves, settles disagreements, and decides who may do what.", 4, ""),
], "four"), beats=[
    "There are four parts. Most people are reviewers. They answer questions, or say what is wrong.",
    "Editors make changes, by telling their AI assistant what to do.",
    "A trusted publisher is an editor the lead has named. Their changes go live without waiting, and they can approve "
    "other people's changes.",
    "The project lead approves, settles disagreements, and decides who may do what.",
]))

CH.append(dict(tab="Reviewers", title="Reviewers: no account, no AI", html=two(
    window("the question form",
           '<div class="msg ai" data-hl="1"><b>Question 4</b>Should the welcome page say where to park?<br>● Yes &nbsp; ○ No '
           '&nbsp; ○ Explain this to me first</div>'
           '<div class="msg ai" data-hl="2"><b>Your name and role</b>A. Example, volunteer coordinator</div>'
           '<div class="bigbtn" data-step="3" data-hl="3">Send</div>'
           '<div class="msg ai" data-step="3"><b>The form</b>Sent. 9 questions answered. Not answered: 7, 8. Thank you.</div>'),
    steps([("Open the link or file", "Answer what you know", 1),
           ("Add your name and role", "", 2),
           ("Press Send", "No account. It goes privately to the lead", 3),
           ("Send not working?", "Download your answers and email them", 4)])), beats=[
    "If you are a reviewer, open the link or the file the lead sent you, and answer the questions you know.",
    "Add your name and your role.",
    "Then press Send. You need no account. Your answers go privately to the lead, and the form tells you what is still "
    "open. Do not write anything about a real patient.",
    "If Send does not work, or there is no Send button, download your answers, and email the file. That is all. You never install anything, "
    "and you never need to learn GitHub.",
]))

def only(step, title, inside):
    """An illustration shown for one beat only."""
    return window(title, inside).replace('<div class="browser">', f'<div class="browser" data-only="{step}">', 1)


CH.append(dict(tab="Set up", title="Editors: set up once", html=two(
    only(1, "github.com/signup",
         '<div class="msg ai"><b>Create your free account</b>Email<br>Password<br>Username (public, choose a professional one)</div>'
         '<div class="bigbtn">Create account</div>')
    + only(2, "an email from GitHub",
           '<div class="msg ai"><b>GitHub</b>The project lead has invited you to work on the project.</div>'
           '<div class="bigbtn">View invitation</div><div class="msg ai">The invitation ends after 7 days.</div>')
    + only(3, "choose one AI assistant",
           '<div class="msg ai"><b>GitHub Copilot</b>in Visual Studio Code. Has a free plan.</div>'
           '<div class="msg ai"><b>Claude Code</b>in the Claude desktop app. Paid plan.</div>'
           '<div class="msg ai"><b>Codex</b>in the ChatGPT desktop app. Depends on your ChatGPT plan.</div>')
    + only(4, "your AI assistant",
           '<div class="msg you"><b>You</b>Set up my computer for the project https://github.com/NAME/PROJECT</div>'
           '<div class="msg ai"><b>Your assistant</b>Done. You are signed in. Nobody has anything reserved.</div>'),
    steps([("A free GitHub account", "Send your username to the lead", 1),
           ("Accept the invitation", "Within 7 days", 2),
           ("Install an AI assistant", "One of three", 3),
           ("Paste one set-up request", "From the guide, with your project's address", 4)])), beats=[
    "Editors set up once. On a hospital computer, first ask IT which assistant is allowed. Then make a free GitHub "
    "account, and send your username to the project lead.",
    "You will get an invitation by email. Accept it within seven days.",
    "Then install one AI assistant that can work with files on your computer: GitHub Copilot in VS Code, Claude Code, or "
    "Codex.",
    "Last, copy the set-up request from the guide, add your project's address, and paste it to your assistant. It "
    "installs what it needs, helps you sign in, and tells you who is working on what.",
]))

CH.append(dict(tab="Make a change", title="Editors: just say it", html=two(
    chat([("You", 'On the welcome page, "arive" is misspelled. Please fix it.', 1),
          ("Your assistant", "I will reserve the welcome page and fix the spelling.", 2),
          ("Your assistant", "Done. The checks passed and it is published. To undo it, say: revert pull request 4.", 3)]),
    steps([("Say what you want", "Name your source when it matters", 1),
           ("The assistant does the work", "No commands, no merging", 2),
           ("It reports back", "What changed, and how to undo it", 3)])), beats=[
    "Making a change is a conversation. Say what you want, and when it matters, where it comes from.",
    "Your assistant does the technical work. You do not type commands, and you never merge anything.",
    "When it is done, it tells you what changed, and how to undo it. If you want to hold it back first, just add: show "
    "me first. In a public project, the saved draft is already visible.",
]))

CH.append(dict(tab="Behind the scenes", title="What happens behind the scenes", html=flow([
    ("Your assistant", "Check out", "Reserves the part in your name", 1, ""),
    ("Your assistant", "Save", "Makes the change in your own copy. Nothing is live yet", 2, ""),
    ("GitHub", "Check", "Automatic checks, usually a few minutes", 3, ""),
    ("Automatic", "Live", "It joins the approved version", 4, "live"),
]) + '<div class="stage" data-step="1">' + shot("checkout", title="A check-out note")
    + shot("change", box("change", "merged", "", 4), title="A published change: Merged means it is now part of the approved version",
           after=4) + "</div>",
beats=[
    "Behind the scenes, your assistant first checks out the part you are changing. That is a note on GitHub saying: "
    "this is mine for now. Other assistants leave it alone.",
    "It makes the change in your own copy, and saves it. Nothing is live yet.",
    "Then GitHub runs automatic checks.",
    "When they pass, the change joins the approved version, and the check-out closes by itself. GitHub calls a change a "
    "pull request.",
]))

CH.append(dict(tab="Approve", title="Protected parts: one Approve", html=two(
    window("what the lead sees",
           '<div class="msg ai"><b>Change waiting for you</b>Update a price in the cost table.<br>All checks have passed.</div>'
           '<div class="pills" data-step="3"><span>Files changed</span><em>then</em><span class="go">Approve</span><em>then</em>'
           '<span>Submit review</span></div>'
           '<div class="msg ai" data-step="4"><b>GitHub</b>Approved. Publishing by itself.</div>'),
    steps([("Some parts are protected", "For example clinical content, prices or model inputs", 1),
           ("An editor's change there waits", "For the lead or a trusted publisher", 2),
           ("They check it and press Approve", "Or ask for changes", 3),
           ("It is published", "Usually by itself", 4)])), beats=[
    "The lead chooses some parts to protect. For example, clinical content, prices, or the numbers in a model.",
    "When an editor changes a protected part, it waits for the lead, or a trusted publisher.",
    "They get a message, check the change and its source, and press Approve, or ask for changes.",
    "Then it is published, usually by itself. If not, the editor asks their assistant to publish it. Everything else "
    "does not wait at all.",
]))

CH.append(dict(tab="The lead", title="The lead: who may do what", html=two(
    window("the lead's AI assistant", '<table class="asks"><tr><th>You say</th><th>Your assistant answers</th></tr>' + "".join(
        f'<tr data-step="{step}" data-hl="{step}"><td>{you}</td><td>{it}</td></tr>' for you, it, step in [
            ('"Invite Sam to the project."', "Invited. Sam has 7 days to accept.", 1),
            ('"Make Sam a trusted publisher."', "After you confirm: Sam's changes now publish without waiting.", 2),
            ('"Who can change this project?"', "You, Sam (trusted) and Kim (editor).", 3),
            ('"Remove Kim from the project."', "Released Kim's reserved work, then removed Kim.", 4)]) + "</table>"),
    steps([("Invite editors", "Never reviewers: anyone invited can edit", 1),
           ("Trust someone", "Or stop trusting them", 2),
           ("See who has what", "", 3),
           ("Remove someone", "Their reserved work is released first", 4)])), beats=[
    "The lead manages people by asking. Invite editors by name. Do not invite reviewers, because anyone invited can "
    "change files.",
    "The lead can make someone a trusted publisher, or stop trusting them.",
    "The lead can always ask who has access, and who is trusted.",
    "And can remove someone.",
]))

CH.append(dict(tab="Public or private", title="Public or private project", html=cards([
    ("Public", "Anyone can read it. Only invited people can change it. Once set up, GitHub blocks changes that fail a "
               "check or lack approval.", 1, ""),
    ("Private", "Only invited people can read it. On a free account the assistants follow the rules, but GitHub does "
                "not enforce them. Its website can still be public.", 2, ""),
]), beats=[
    "A project can be public or private. In a public project, anyone can read it, and once multiplayer is set up, "
    "GitHub itself blocks a change that breaks the rules.",
    "A private project is seen only by invited people. On a free account, the assistants follow the rules, but GitHub "
    "does not enforce them. Invite only people you trust to edit, and remember that its website can still be public.",
]))

CH.append(dict(tab="Safety", title="Safety rails", html=cards([
    ("Never patient information", "Not in changes, comments, forms, screenshots or the chat with your AI.", 1, ""),
    ("Fixed rules", "For example the sources and the checks. Only the lead can make an exception.", 2, ""),
    ("Undo any time", '"Revert pull request number ___." Undo does not erase the history.', 3, ""),
    ("AI can be wrong", "Checks cannot tell whether a sentence is true. Check numbers against their source.", 4, ""),
]), beats=[
    "A few safety rails. Never enter patient information anywhere, not even in the chat with your AI assistant.",
    "Some things are fixed rules. If a request would break one, your assistant says so before it starts, and only the "
    "lead can make an exception.",
    "Every version is kept, so a change can be undone in one sentence. Undoing does not erase what was once public.",
    "And remember that AI tools make mistakes, and automatic checks cannot tell whether a sentence is true. Check every "
    "number against its source.",
]))

CH.append(dict(tab="Start", title="Get started", kind="title",
    html=title_card("Say what you want", "Reviewers answer. Editors ask. The lead decides.", end=True),
    beats=["That is multiplayer. Reviewers answer, editors ask, and the lead decides. Open the guide, and find your "
           "part."]))
