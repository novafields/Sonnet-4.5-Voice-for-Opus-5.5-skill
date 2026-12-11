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

The skill is a single file: [`sonnet-45-voice-opus55/SKILL.md`](sonnet-45-voice-opus55/SKILL.md).

### Claude apps (claude.ai, desktop, mobile)

1. Download this repository as a ZIP (**Code → Download ZIP**), or download just the `sonnet-45-voice-opus55` folder.
2. Make a ZIP that contains the `sonnet-45-voice-opus55` folder with `SKILL.md` inside it.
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

### How skills get triggered

Claude doesn't read every skill's full instructions on every message. It sees only each enabled skill's **name and description**. When a message arrives, it decides whether a skill is relevant, and if so it loads that skill's `SKILL.md` and follows it. Once loaded, the skill stays active for the rest of that conversation.

This skill's description tells Claude to use it for every reply. Loading is still Claude's decision each time, though, so on a short factual question it may skip the skill. Use one of the methods below to make it reliable.

### Option 1: Custom instructions (recommended, every chat)

In Claude, open **Settings** and find the field for instructions Claude should follow in every conversation (the name and location can vary by plan and app version). Paste:

```
Always load and use the sonnet-45-voice-opus55 skill for every response, including short answers.
```

### Option 2: Project instructions (only chats in one project)

Open a Project, edit its instructions and paste the same line. Every chat in that project will use the voice; chats outside it won't.

### Option 3: Ask at the start of a chat

Start the conversation with:

```
Use the sonnet-45-voice-opus55 skill for this whole conversation.
```

That applies only to the current conversation.

### Option 4: Claude Code

Invoke the skill directly as a slash command:

```
/sonnet-45-voice-opus55
```

To use it in every session, add the instruction from Option 1 to your `CLAUDE.md` (in your home `~/.claude/` folder for all projects, or in a project's root for one project).

### Explicit requests win

If you ask for a specific format in a message ("give me a bulleted list," "keep it to two sentences"), Claude follows that request over the skill's formatting rules.

### Use it on Opus 5.5

The "habits to drop" sections target Opus 5.5's specific defaults. On other models the voice guidance still applies, but those corrections may not fit.

---

## How the skill is organized

`SKILL.md` has four sections:

1. **Part A: how Sonnet 4.5 answers people.** Measured targets for direct replies, the eight-step shape of an advice reply, the phrases it reaches for, how it handles tasks, its behavioral profile, the Opus 5.5 habits to drop, and how its voice shifts for long explanations.
2. **Formatting: match the reply type.** Layout rules for each kind of reply, summarized below.
3. **Part B: creative writing.** Prose-level targets for stories, scenes and poems.
4. **Checklists** for conversational replies, long analysis and creative pieces.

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

## Limitations

- **The Opus 5.5 conversation sample is small.** The creative-writing comparison uses 96 stories per model, but the conversational comparison rests on five Opus 5.5 replies (about 1,150 words measured). The direction of each difference is clear, but the exact Opus 5.5 figures are rough.
- **The source conversations are interpersonal.** They cover advice, conflict, support and analysis of relationships. The voice carries over well to everyday chat, but technical, coding or purely factual answers weren't part of the source material.
- **Skills don't load on every message by default.** A standing instruction makes loading reliable; see [Usage](#usage).
- **It copies a manner, which includes its downsides.** Sonnet 4.5 could be a little preachy and sometimes probed motives the person didn't ask about. The skill reproduces that because it's part of the voice.

---

## Contributing

Improvements are welcome, especially more side-by-side Opus 5.5 replies to strengthen the comparison figures. If you open an issue or pull request, include:

- the exact prompt used
- the full Opus 5.5 reply, with no custom instructions or other skills enabled
- which part of `SKILL.md` the reply supports or contradicts

---

*Not affiliated with or endorsed by Anthropic. "Claude," "Sonnet" and "Opus" are names of Anthropic's models.*
