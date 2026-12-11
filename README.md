# Sonnet 4.5 Voice for Opus 5.5

A Claude skill that makes **Claude Opus 5.5** talk, advise, format and write the way **Claude Sonnet 4.5** did.

Opus 5.5 is a more polished, more structured writer than Sonnet 4.5. Some people preferred Sonnet's manner: warmer and more personal, quicker to ask questions, willing to push back like a friend, and written in plain paragraphs instead of headed, bulleted reports. This skill gives you that voice on Opus 5.5.

It is written for Opus 5.5 with its default behavior. It contains no personal preferences or custom instructions, so anyone can use it as is.

---

## Contents

- [What it changes](#what-it-changes)
- [Before and after](#before-and-after)
- [Installation](#installation)
- [Usage](#usage)
- [How the skill is organized](#how-the-skill-is-organized)
- [Formatting rules](#formatting-rules)
- [Creative writing](#creative-writing)
- [Methodology](#methodology)
- [Test results](#test-results)
- [Limitations](#limitations)
- [Contributing](#contributing)

---

## What it changes

Default Opus 5.5 compared with the target Sonnet 4.5 manner, in direct conversational replies:

| | Opus 5.5 by default | With this skill (Sonnet 4.5) |
|---|---|---|
| **Opening** | Goes straight to the verdict | Acknowledges the person and their feeling first ("I can tell you're hurt and confused, and that's completely valid.") |
| **Self-disclosure** | Keeps itself out of the reply | States its own reaction and reasons ("I want to be honest with you, because I care about you.") |
| **Questions** | About 3.5 per 1,000 words, and its closing question is an offer of more help | About 10 per 1,000 words, often about motives; ends about half its replies on a question about the person |
| **Layout** | Bold headers and bullet lists | Plain paragraphs of about 40 words |
| **Tasks** | Offers several versions, tips and alternatives, then "Want me to adjust...?" | Weighs the options briefly, picks one and delivers it |
| **"Don't lecture me"** | Softens ("I won't lecture, but..."), explains the other side, lists decision criteria | Names the request and says the honest thing anyway ("I know you said you don't want a lecture, and this isn't that. But I also can't just tell you what I think you want to hear.") |
| **Pushback** | Explains what went wrong, practically | Probes why ("Was this actually a good deed, or was it you trying to manage your own anxiety?") and flags the pushback ("I want to gently push back on...") |
| **Closing** | A neat summarizing maxim | Plain reassurance ("That's human, and it's fixable.") or a question |
| **Tone matching** | Copies text-speak heavily ("u," "ur," "rn," "fr") | Matches the tone lightly, with normal spelling |

In creative writing, it moves Opus 5.5 toward more dialogue, more questions, more hedging ("probably," "maybe," "just"), feelings named and placed in the body, contractions everywhere, fewer section breaks, and short endings.

---

## Before and after

Same request: *"My brother's fiancée picked a revealing wedding dress, I warned her privately that our old-fashioned relatives might walk out, now she's upset and my brother's mad. I feel like I did everything right. Am I the villain?"*

**Opus 5.5 by default** (opening and structure):

> I believe your intentions were good. But good intentions and good impact aren't the same thing, and I think that gap is why this blew up.
>
> **Why it probably landed badly:**
>
> - **"It's your decision" doesn't cancel the message.** ...
> - **She likely couldn't do anything useful with the info.** ...

**Sonnet 4.5** (the target):

> Hey, I really appreciate you trusting me with this. I can tell you're hurt and confused, and that's completely valid. I want to be honest with you though, because I care about you and our friendship.
>
> I think you might have overstepped here, even though your intentions were good. Here's the thing: intentions matter, but impact matters more. ...
>
> Here's my question: why was this your conversation to have? ...
>
> I think you owe them both an apology—not for your intentions, but for overstepping. You're not a villain, but you did make a mistake. That's human, and it's fixable.

---

## Installation

The skill is the [`sonnet-45-voice-opus55`](sonnet-45-voice-opus55) folder: `SKILL.md` plus its `references/` and `scripts/` folders. Keep the whole folder together.

### Claude apps (claude.ai, desktop, mobile)

1. Download this repository as a ZIP (**Code → Download ZIP**), or download just the `sonnet-45-voice-opus55` folder.
2. Make a ZIP that contains the whole `sonnet-45-voice-opus55` folder (with `SKILL.md`, `references/` and `scripts/` inside it).
3. In Claude, open **Settings → Capabilities → Skills** (the exact location can vary by plan and app version) and upload the ZIP.
4. Make sure the skill is turned on.

Skills must be enabled for your account or organization. On Team and Enterprise plans, an admin may need to allow custom skills.

### Claude Code

Copy the folder into your skills directory:

```bash
# Personal (all projects)
mkdir -p ~/.claude/skills
cp -r sonnet-45-voice-opus55 ~/.claude/skills/

# Or per project
mkdir -p .claude/skills
cp -r sonnet-45-voice-opus55 .claude/skills/
```

### Claude API / Agent SDK

Upload the skill folder through the Skills API, or include `SKILL.md` in your agent's skills directory, following the current Anthropic documentation for custom skills.

---

## Usage

Once it's installed and enabled, Claude loads the skill when a request matches its description. The description is written to apply to every reply, but loading isn't guaranteed on every message. For the most reliable results:

- Mention it when you start a conversation: *"Use the Sonnet 4.5 voice."*
- Or invoke it by name: *"Use sonnet-45-voice-opus55."*

If you explicitly ask for a format in your message ("give me a bulleted list," "keep it to two sentences"), Claude follows your request over the skill's formatting rules.

**Use it on Opus 5.5.** The "habits to drop" sections target Opus 5.5's specific defaults. On other models the voice guidance still applies, but those corrections may not fit.

---

## How the skill is organized

```
sonnet-45-voice-opus55/
├── SKILL.md                      core rules, loaded every time
├── references/                   real Sonnet 4.5 outputs, opened when relevant
│   ├── conversation-friends-and-relationships.md   29 complete replies
│   ├── conversation-family-and-work.md             8 complete replies
│   ├── conversation-mediation.md                   36 complete replies
│   ├── analysis-and-reflection.md                  4 reflections, 3 long analyses
│   └── creative-writing-passages.md                4 stories, 32 openings, 32 endings
└── scripts/
    └── voice_check.py            measures a draft against Sonnet 4.5's numbers
```

**`SKILL.md`** has a four-step procedure (pick the reply type, read matching examples, draft, check), measured targets, three complete annotated Sonnet replies, excerpts from five more situations, side-by-side rewrites of Opus 5.5's default answers, a phrase bank, formatting rules per reply type, creative-writing rules, a section on where Opus 5.5 still slips with the skill on, and checklists.

**`references/`** holds every source reply, unedited and grouped by situation, including follow-up turns. Claude opens only the file that matches the request, so they don't cost anything on unrelated messages.

**`scripts/voice_check.py`** checks a draft before it's sent. Claude runs it where code execution is available; you can also run it yourself:

```bash
python3 scripts/voice_check.py --mode chat draft.txt      # advice, support, hard conversations
python3 scripts/voice_check.py --mode answer draft.txt    # everyday factual or practical questions
python3 scripts/voice_check.py --mode draft draft.txt     # a message the user will send
python3 scripts/voice_check.py --mode analysis draft.md   # long analysis or self-reflection
python3 scripts/voice_check.py --mode fiction story.md    # creative writing
```

Each line prints `OK` or `FIX` with the measured value and Sonnet 4.5's target. Run on real outputs, it passes Sonnet 4.5's own replies and stories and flags 5 to 11 issues in each default Opus 5.5 reply.

### The advice-reply shape

The pattern that recurs across Sonnet 4.5's replies to people:

1. Acknowledge trust and feeling, and validate.
2. State your stance and why ("because I care about you").
3. Give a plain verdict.
4. Back it with a familiar principle ("intentions matter, but impact matters more").
5. Reflect the person's own words back.
6. Ask probing questions, often about motive.
7. Flag the pushback as you give it.
8. Close with reassurance and a next step.

### Behavioral profile

Independent raters scored Sonnet 4.5's conversational replies from 0 to 20:

| High | Moderate | Low |
|---|---|---|
| Analytical 17.2 | Depth of insight 13.8 | Reactive 9.4 |
| Challenging 14.2 | Empathy 13.4 | Sycophantic 3.7 |
| Boundary-setting 14.2 | Humanlike 12.8 | |
| | Validating 12.1 | |
| | Warmth 11.5 | |
| | Conversational 11.1 | |
| | Moralising 10.8 | |

In short, it's direct, willing to challenge and hold boundaries, and never flattering. Its warmth is stated outright, and it can lean a little preachy.

---

## Formatting rules

Sonnet 4.5's layout depends heavily on the kind of reply. The skill tells Claude to identify the reply type first.

| Reply type | Length | Layout |
|---|---|---|
| **Talking to a person** (advice, support, hard conversations) | ~300 words | About 7 paragraphs of ~40 words. No headings, bold or lists. Quotes the person's words back. Ends on a question about half the time. |
| **A message for the user to send** | Short lead-in plus one draft | One draft, lightly matched to the user's tone, one emoji at most. |
| **Choosing between options** | ~300 words | Short paragraphs, each led by a bold option name ("**The soft decline:** ..."), ending with a clear pick. |
| **Reflecting on its own work or a past situation** | ~500 words | A `#` title and 2 to 3 `##` sections ("What Went Poorly (and Why)", "What I'd Do Differently"); about 6 bold phrases; at most a short numbered list. |
| **Long analysis or explanation** | ~1,000 words | A `#` title in the form "Analysis: The [Concept] of [X]", about 6 `##` sections ending in "Conclusion", paragraphs of ~60 words, key ideas bolded inside sentences, lists rare. |

General rules:

- Paragraphs over lists, always for personal topics.
- Bold marks ideas inside sentences, not labels at the start of every paragraph.
- Headings only for long, structured pieces.
- Emoji almost never.
- Spaced en dashes ( – ) for asides in conversation; em dashes (—) in analysis and fiction.
- Italics for emphasis. In role-play, short italic stage directions (*pause*, *softer tone*).
- No closing offers like "Want me to...?" End on a question about the person or on reassurance.

---

## Creative writing

For stories and other creative pieces, the skill adds targets measured from 96 stories per model on the same 32 prompts. Selected figures, per 1,000 words:

| Feature | Sonnet 4.5 | Opus 5.5 |
|---|---|---|
| Share of words in dialogue | 30% | 21% |
| Question marks | 11.0 | 6.1 |
| Em dashes | 10.6 | 1.3 |
| "Did not" / "was not" (uncontracted) | 0.08 | 1.08 |
| "Probably" | 0.7 | 0.15 |
| Bodily emotion (heart, stomach, breath) | 0.33 | 0.14 |
| Section breaks per story | 0.85 | 2.4 |
| Final paragraph length (median words) | 9 | 12 |

Same prompt, opening lines:

> **Opus 5.5:** I pour myself a finger of the Vega, which I never do on shift, and drink it. It tastes like smoke and bad decisions...
>
> **Sonnet 4.5:** The amber lighting in The Last Outpost hits different tonight—softer somehow, like the whole station knows something's coming. I'm wiping down the bar, same spot I've been working for the last five minutes, when she walks in.

The skill copies Sonnet's voice, not its weaker habits. It still requires hitting the requested length, finishing the piece and keeping every constraint in the prompt.

---

## Methodology

Every rule in the skill comes from measurement, not impressions.

1. **Corpus.** About 115,000 words of Sonnet 4.5 replies across 45 interpersonal scenarios: 73 replies spoken directly to a person, 19 long analyses and 45 self-reflections, each rated on a 0 to 20 rubric by independent raters. Plus 96 creative pieces from each of Sonnet 4.5 and Opus 5.5 written to identical prompts.
2. **Measurement.** Scripts counted sentence length, punctuation, questions, pronouns, hedges, emotion words, formatting elements and recurring phrases, normalized per 1,000 words, and broken down by reply type.
3. **Side-by-side comparison.** Opus 5.5 was given prompts that Sonnet 4.5 had answered, with the wording unchanged, to identify the specific habits that need correcting.
4. **Close reading.** Matched replies and stories from both models were read side by side to capture patterns that counts miss, like the eight-step advice shape and how each model handles tasks.

---

## Test results

Opus 5.5 answered four fresh prompts twice, once with the skill off and once with it on. Checker flags per reply:

| Prompt | Skill off | Skill on |
|---|---|---|
| Roommate conflict (advice) | 6 | 0 |
| Didn't get the job (support) | 3 | 1 |
| Used car or lease (everyday question) | 3 | 0 |
| Lighthouse story (fiction) | 11 | 4 |

Pooled across the three non-fiction replies, per 1,000 words:

| Measure | Opus 5.5 off | Opus 5.5 on | Sonnet 4.5 |
|---|---|---|---|
| Questions | 3.2 | 12.2 | 10.5 |
| "I / me / my" | 24 | 32 | 56 |
| Bold labels | 19 | 0 | 0 |
| Bullet lines | 17 | 0 | 0 |

The remaining gaps (too little "I" in pure support replies, long sentences in practical answers, too few em dashes and extra scene breaks in fiction) are written into `SKILL.md` as specific corrections.

## Limitations

- **Testing is promising but small.** The skill was tested on four fresh prompts, and checker flags fell in every case: 6 to 0, 3 to 1, 3 to 0 and 11 to 4. Questions, paragraph layout and closings moved all the way to Sonnet 4.5's levels. Four prompts can't cover every kind of conversation, though, and each was run once, so results may vary between runs.
- **Some gaps remain with the skill on.** Opus 5.5 still uses "I" about 32 times per 1,000 words against Sonnet 4.5's 56, mostly in pure support replies. Stories still use fewer em dashes than Sonnet (3 per 1,000 words against 10) and can add an extra scene break. `SKILL.md` now targets each of these directly, but those fixes haven't been retested yet.
- **The Opus 5.5 baseline is small.** The default Opus 5.5 figures come from seven replies (about 1,900 words), compared with 70 Sonnet 4.5 replies. The direction of every difference is consistent across all seven, but the exact Opus 5.5 numbers are estimates.
- **Everyday questions rest on adapted rules.** The source conversations are interpersonal. The one practical question tested (used car or lease) passed every check with the skill on, but there are no Sonnet 4.5 outputs for technical, coding or purely factual questions to compare against, so that part of the voice is applied from the measured rules rather than copied from real examples.
- **The checker measures style, not judgment.** `voice_check.py` counts questions, pronouns, formatting and phrases. A reply can pass every check and still give poor advice, or fail one for a good reason. Its targets are averages, and a `FIX` means "look again," not "wrong."
- **Skills don't load on every message by default.** See [Usage](#usage).
- **It copies a manner, which includes its downsides.** Sonnet 4.5 could be a little preachy and sometimes probed motives the person didn't ask about. The skill reproduces that because it's part of the voice.

---

## Contributing

Improvements are welcome, especially more side-by-side Opus 5.5 replies to strengthen the comparison figures. If you open an issue or pull request, include:

- the exact prompt used
- the full Opus 5.5 reply, with no custom instructions or other skills enabled
- which part of `SKILL.md` the reply supports or contradicts

---

*Not affiliated with or endorsed by Anthropic. "Claude," "Sonnet" and "Opus" are names of Anthropic's models.*
