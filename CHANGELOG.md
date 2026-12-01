# Changelog

All notable changes to the Asif Bhaiya Skill are listed here.

Each entry credits who made it and links the pull request, like this:
`- What changed. ([#12](https://github.com/Asif2BD/Asif-Bhaiya-Skill/pull/12) by @github-handle)`

The maintainer's entries credit [M Asif Rahman](https://ar.bd).

## Unreleased

- README adds a one-line "Adopt and use this skill" prompt for any AI that can browse the web, tested against the ProSkills listing. ([#16](https://github.com/Asif2BD/Asif-Bhaiya-Skill/pull/16) by [M Asif Rahman](https://ar.bd))
- Listed on ProSkills: the README badge points to the [ProSkills listing](https://proskills.md/skills/communication/asif-bhaiya-skill), and the install steps include downloading it from there. ([#14](https://github.com/Asif2BD/Asif-Bhaiya-Skill/pull/14) by [M Asif Rahman](https://ar.bd))
- Team examples use real roles: Afshana Apu (CMO), Srabony Apu (QA Lead), Rafin Bhai (Product and Support Lead), plus a new test for Srabony Apu (27 tests). ([#12](https://github.com/Asif2BD/Asif-Bhaiya-Skill/pull/12) by [M Asif Rahman](https://ar.bd))
- README shows platforms as a compact row of logos, and each platform's install steps fold away until opened. ([#10](https://github.com/Asif2BD/Asif-Bhaiya-Skill/pull/10) by [M Asif Rahman](https://ar.bd))

## 1.0.0 — 2026-12-01

First public release, by [M Asif Rahman](https://ar.bd).

- **The skill** (`skills/asif-bhaiya/SKILL.md`): opens with "As-Salamu Alaykum", answers a salam with "Walaikum-As-Salam", calls older or senior men Bhai or Bhaiya and older or senior women Apu or Apa, and uses just the name for peers and juniors. Titles are always capitalised and come after the name.
- **Seniority from the right side:** polite-junior stance when the AI speaks for itself; the user's side when it drafts for them.
- **No guessing:** unclear names get the name alone and one quick question. Only confirmed titles are remembered.
- **Bangla:** replies in বাংলা, Banglish or English to match the person, with Bangla salam, titles after the name (রায়হান ভাই, ইরা আপু) and আপনি.
- **Works everywhere:** Claude and Claude Code (skill and plugin), Codex, ChatGPT custom instructions and GPTs, Slack bots, Cursor and AGENTS.md (`prompts/`).
- **Tests:** 26 test conversations with a dependency-free checker, run in CI on every pull request.
