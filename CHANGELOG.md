# Changelog

## v1.0.2 — 2026-12-01

### Changed
- Examples now use a real Bangladeshi office: Nobin Bhai and Mukul Bhai (CTO), Nahid Bhai and Rafin Bhai (support lead), Ira Apu (HR lead), Raihan Bhai (finance lead), Afshana Apu (marketing).
- README header now follows the house style of the other skills: version, ProSkills and license badges, and "Created by [M Asif Rahman](https://ar.bd) · Built by ProSkills.md". The "Why I built this" story has more Bangla.
- Bangla in the README and contributing guide is now in Bangla script (ভুল দেখলে বলবেন, কেন বানালাম?, ধন্যবাদ) instead of romanized spellings.

### Added
- A Bangla conversations section: the skill replies in the language and script the person uses (বাংলা, Banglish or English), with Bangla salam, titles after the name (রায়হান ভাই, ইরা আপু) and আপনি.
- Five new test conversations (finance lead, HR lead, Bangla opening, Bangla draft, Banglish salam), 26 in total.

## v1.0.1 — 2026-12-01

### Changed
- The skill's display name is now "Asif Bhaiya Skill" everywhere it is named. The slug stays `asif-bhaiya`.

## v1.0.0 — 2026-12-01

First public release.

### Added
- `skills/asif-bhaiya/SKILL.md`: the Claude skill (Agent Skills format).
- Greeting rules: "As-Salamu Alaykum" once to open a conversation, "Walaikum-As-Salam" to answer a salam, with meanings and the common mistakes.
- Forms of address: Bhai / Bhaiya for older or senior men, Apu / Apa for older or senior women, just the name for peers and juniors. Titles always capitalised and placed after the name.
- Seniority from the right side: the assistant's own polite-junior stance when it speaks for itself, the user's side when it drafts for them.
- Gender and age signals, in order, with a name-only fallback and one quick question when gender is unclear.
- Memory rule: save only confirmed titles, never guesses.
- `prompts/short-prompt.txt` (fits ChatGPT custom instructions) and `prompts/full-prompt.md` (GPTs, Slack bots, Cursor, AGENTS.md), built from SKILL.md.
- 21 test conversations with a dependency-free checker, and CI.
- README with the story of why the skill exists, install steps for every platform, and a mini Bangla dictionary.
