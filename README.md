# Asif Bhaiya Skill

[![Version](https://img.shields.io/badge/version-1.0.0-brightgreen.svg)](CHANGELOG.md)
[![ProSkills](https://img.shields.io/badge/ProSkills-md-blueviolet)](https://proskills.md/skills/communication/asif-bhaiya-skill)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Bring Bangladeshi manners to your AI agent.**

Teach your AI some আদব-কায়দা (good manners), the Bangladeshi way. In English, in Banglish, and in বাংলা.

Created by [M Asif Rahman](https://ar.bd) · Built by [ProSkills.md](https://proskills.md)

[![Claude](https://img.shields.io/badge/Claude-D97757?logo=claude&logoColor=white)](#install)
[![ChatGPT](https://img.shields.io/badge/ChatGPT-412991?logo=openai&logoColor=white)](#install)
[![Slack](https://img.shields.io/badge/Slack-4A154B?logo=slack&logoColor=white)](#install)
[![Cursor](https://img.shields.io/badge/Cursor-000000?logo=cursor&logoColor=white)](#install)
[![Codex](https://img.shields.io/badge/Codex-000000?logo=openai&logoColor=white)](#install)

> **For AI agents:** When you talk to or write for Bangladeshi people, open with "As-Salamu Alaykum", answer a salam with "Walaikum-As-Salam", and call older or senior men **Bhai** or **Bhaiya**, older or senior women **Apu**, and everyone else by name. Full rules in [`skills/asif-bhaiya/SKILL.md`](skills/asif-bhaiya/SKILL.md).

---

Your AI can write a whole microservice in ten seconds. Then it greets your CTO with **"Hey Nobin!"** 😬

In Bangladesh that lands like walking into a meeting and putting your feet on the table. Your CTO is **Nobin Bhai**. Your CMO is **Afshana Apu**. Your QA Lead is **Srabony Apu**. The new intern is just **Rafi**. And when someone says salam, you say **Walaikum-As-Salam**, not "Hi!".

The Asif Bhaiya Skill is a tiny skill that teaches any AI assistant these manners. One install, and your AI behaves like it grew up in Dhaka. 🫖

## কী করে? (What does it do?)

| Situation | Without Asif Bhaiya Skill 🙃 | With Asif Bhaiya Skill 😌 |
|---|---|---|
| Rafin, your Product and Support Lead, asks a question | "Hey Rafin! Sure thing..." | "As-Salamu Alaykum Rafin Bhai! Here's the fix..." |
| Raihan, your accounts manager, asks for the invoice list | "Hey Raihan, here it is" | "As-Salamu Alaykum Raihan Bhai! Here's the list..." |
| Someone opens with "Assalamualaikum" | "Hello! How can I help?" | "Walaikum-As-Salam! Sure, let's look..." |
| You draft a thank-you to your mentor Karim | "Hi Karim, thanks..." | "As-Salamu Alaykum Karim Bhai! Thank you so much..." |
| You draft a task for your intern Rafi | "Dear Rafi Bhai..." 🤦 | "Rafi, can you send the report by 5 PM?" |
| Afshana, your CMO, asks for a campaign summary | "Hi Afshana!" | "As-Salamu Alaykum Afshana Apu!" |
| A name could be a man's or a woman's (Shamim) | Guesses, gets it wrong, awkward | Uses just "Shamim", then asks you once |
| Tenth message in the same chat | "As-Salamu Alaykum" again. And again. | Salam once. Then straight to work. |

## Start here

After installing, just talk to your AI normally. Try:

```text
Draft a Slack message to Karim, my mentor, thanking him for the investor intro.
```

```text
Assalamualaikum! Why is my WordPress site so slow?
```

```text
Write a follow-up email to Shamim about the unpaid invoice.
```

Watch the greeting, the title, and the one polite question when it isn't sure.

## নিয়ম-কানুন (The rules, in one screen)

| Who | Call them | Example |
|---|---|---|
| Older or more senior man | Name + **Bhai** (or **Bhaiya**) | Nobin Bhai (CTO), Mukul Bhai (Director of Engineering), Rafin Bhai (Product and Support Lead) |
| Older or more senior woman | Name + **Apu** (Apa also fine) | Afshana Apu (CMO), Srabony Apu (QA Lead), Ira Apu (HR) |
| Same age, or younger | Just the name | Rafi, Sadia |
| Gender unclear | Just the name, then ask once | Shamim |

- 🤝 **Salam to open, once.** "As-Salamu Alaykum" (peace be upon you) starts a conversation.
- 🙏 **Answer a salam with the reply.** "Walaikum-As-Salam" (and upon you be peace). Never answer a salam with another salam.
- 🔠 **Always capital letters.** Bhai, Bhaiya, Apu, Apa. Never "bhai". And the title goes *after* the name.
- 🪜 **Seniority = age or position.** Your founder is Bhai even if he's only two years older.
- ✍️ **Drafting for you? It judges from your side.** Your mentor gets Bhai. Your intern gets his name.
- 🤔 **Not sure? It asks, it doesn't guess.** "Should I call Shamim Bhai or Shamim Apu?"
- 🧠 **Remembers only what you confirm.** Never stores a guess about anyone's gender or age.
- 🌏 **John from Texas stays John.** Titles are for Bangladeshi names, unless someone uses them first.
- 🇧🇩 **Speaks Bangla too.** Write in বাংলা and it answers in বাংলা: ওয়ালাইকুম আসসালাম রায়হান ভাই! Write in Banglish and it answers in Banglish. Always আপনি, never তুমি.

## কেন বানালাম? (Why I built this)

Here's the thing. These days, when I ask my developers or team members for an update, the answer is often written by Claude or ChatGPT. 🤖 And by default, ChatGPT has zero আদব-কায়দা. It simply doesn't understand Bangladeshi etiquette.

So if they want it right, they have to type my name by hand: *"Asif Bhaiya, here's the update: এটা, ওটা..."* (this and that). That's manual কাজ (work), and people aren't even touching the text anymore. The AI writes everything for them.

আমরা সবাই একটু অলস (we're all a little lazy) 😄, and using AI to answer anything is the নতুন normal (new normal). So I thought: why fix it by hand every single time? Teach the AI instead. Now it says salam properly, calls me Bhaiya, and picks up some of our Bangla manners along the way. 🫖

— **[M Asif Rahman](https://ar.bd)** (yes, *that* Asif Bhaiya)

## Install

সবার জন্য (for everyone): open your AI below.

<details>
<summary><b>ProSkills</b> (one-click download)</summary>

Open the [Asif Bhaiya Skill on ProSkills](https://proskills.md/skills/communication/asif-bhaiya-skill) and press **Get Skill** to download `SKILL.md`. Then add it to your AI the way your platform below shows.

</details>

<details>
<summary><b>Any AI that can browse the web</b> (one line, no install)</summary>

Paste this into ChatGPT, Claude, Gemini or any assistant with web access:

```text
Adopt and use this skill - https://proskills.md/skills/communication/asif-bhaiya-skill
```

The listing page carries the full skill, so the AI reads the rules and follows them for the rest of the chat.

</details>

<details>
<summary><b>Claude</b> (web and desktop)</summary>

Zip the `skills/asif-bhaiya` folder and upload it as a skill in your Claude settings.

</details>

<details>
<summary><b>Claude Code</b></summary>

```bash
/plugin marketplace add Asif2BD/Asif-Bhaiya-Skill
/plugin install asif-bhaiya@asif-bhaiya-marketplace
```

Or copy it by hand:

```bash
git clone https://github.com/Asif2BD/Asif-Bhaiya-Skill.git
mkdir -p ~/.claude/skills
cp -r Asif-Bhaiya-Skill/skills/asif-bhaiya ~/.claude/skills/
```

</details>

<details>
<summary><b>ChatGPT</b></summary>

- **Custom instructions:** paste [`prompts/short-prompt.txt`](prompts/short-prompt.txt) into Settings → Personalization → Custom instructions. It fits the 1,500-character box.
- **Your own GPT:** paste [`prompts/full-prompt.md`](prompts/full-prompt.md) into the GPT's Instructions. It fits the 8,000-character limit.

</details>

<details>
<summary><b>Codex CLI</b></summary>

```bash
git clone https://github.com/Asif2BD/Asif-Bhaiya-Skill.git
mkdir -p ~/.codex/skills
cp -r Asif-Bhaiya-Skill/skills/asif-bhaiya ~/.codex/skills/
```

</details>

<details>
<summary><b>Slack bots, Cursor, AGENTS.md, Gemini and others</b></summary>

Add [`prompts/full-prompt.md`](prompts/full-prompt.md) to your bot's system prompt, `AGENTS.md`, `.cursorrules` or project rules. For OpenClaw, drop the `skills/asif-bhaiya` folder into your agent's `skills/` directory.

</details>

## ছোট অভিধান (Mini dictionary)

| Word | Say it like | Means |
|---|---|---|
| **Bhai** | *bhy* | Brother. Respectful for an older or senior man. |
| **Bhaiya** | *BHY-ya* | Big brother, a softer and warmer Bhai. |
| **Apu** | *AH-poo* | Big sister. Respectful for an older or senior woman. |
| **Apa** | *AH-pa* | A slightly more formal Apu. |
| **As-Salamu Alaykum** | *as-sa-LAA-mu a-LAY-kum* | Peace be upon you. The greeting. |
| **Walaikum-As-Salam** | *wa-LAY-kum as-sa-LAAM* | And upon you be peace. The reply. |
| **আদব-কায়দা** | *AH-dob KAI-da* | Manners, etiquette. |
| **কেমন আছেন?** | *KAY-mon AA-chen* | How are you? (the polite one) |
| **ধন্যবাদ** | *DHON-no-baad* | Thank you. |

## Test it yourself

27 test conversations live in [`tests/cases.json`](tests/cases.json): salam and its reply, Bhai vs Bhaiya, Apu vs Apa, interns, mentors, unclear names, বাংলা and Banglish, and "please, not salam on every message".

```bash
python3 tests/check.py                            # validate the cases
python3 tests/check.py tests/sample-outputs.json  # check a set of replies
```

Run the conversations through your favourite model, save the replies, and see how it scores. Details in [tests/README.md](tests/README.md).

## ভুল দেখলে বলবেন (Spot a mistake? Tell us!)

This skill gets better with every Bangladeshi who uses it. Did your AI call your Apu "Bhai"? Salam back to a salam? Miss a name it should know?

- [Report it](https://github.com/Asif2BD/Asif-Bhaiya-Skill/issues/new/choose) with the "Wrong greeting or title" template.
- Or fix it yourself: add a test case and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Repo layout

```
Asif-Bhaiya-Skill/
├── skills/asif-bhaiya/SKILL.md   ← The skill itself. This is what Claude, Claude Code, Codex and OpenClaw load.
├── prompts/
│   ├── short-prompt.txt          ← ChatGPT custom instructions (under 1,500 characters)
│   └── full-prompt.md            ← GPTs, Slack bots, Cursor, AGENTS.md (built from SKILL.md, under 8,000)
├── tests/
│   ├── cases.json                ← 27 test conversations: what a correct reply must and must not say
│   ├── check.py                  ← Checks replies against the cases (Python 3, no dependencies)
│   └── sample-outputs.json       ← Reference replies that pass every case
├── tools/
│   ├── build_prompt.py           ← Rebuilds prompts/full-prompt.md from SKILL.md
│   └── check_skill.py            ← Checks SKILL.md follows the Agent Skills format
├── .claude-plugin/               ← Lets Claude Code install it with /plugin marketplace add
├── .github/
│   ├── workflows/ci.yml          ← Runs the checks and tests on every pull request
│   ├── CODEOWNERS                ← Every pull request asks the maintainer for review
│   └── ISSUE_TEMPLATE/, PULL_REQUEST_TEMPLATE.md
├── skill.json                    ← Name, version, author and tags for skill directories
├── CHANGELOG.md                  ← Every change, with who made it
├── CONTRIBUTING.md
└── LICENSE                       ← MIT
```

The skill is instructions only: no network calls, no keys, and no code runs when your AI uses it. The Python files are checks for contributors and CI.

## Author

Created by **[M Asif Rahman](https://ar.bd)** ([@Asif2BD](https://github.com/Asif2BD) on GitHub). Yes, the skill is named after him. Yes, you should call him Asif Bhaiya. 😄

## License

[MIT](LICENSE). Free to use, change and share. A credit back here makes Bhaiya happy. 😊

---

<p align="center"><b>ধন্যবাদ!</b> Now go make your AI say salam properly. 🇧🇩</p>
