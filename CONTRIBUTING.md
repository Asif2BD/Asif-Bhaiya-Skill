# Contributing to the Asif Bhaiya Skill

স্বাগতম (welcome)! This skill is for the whole community, so if your AI called your boss "bro" or answered your salam with another salam, we want to hear about it.

## Ways to help

- **Report a mistake.** Open an issue with the "Wrong greeting or title" template: what the AI said, what it should have said, and why.
- **Add a test case.** The fastest way to fix a mistake for good. See [tests/README.md](tests/README.md).
- **Improve the rules.** Better name hints, clearer examples, a situation the skill doesn't cover yet.
- **Share how you use it.** Slack bot, GPT, Cursor rules, something else? A short note in an issue helps others.

## Ground rules

- **Scope is Bangladesh.** Greetings and forms of address as Bangladeshis use them. Other countries' customs are out of scope for now.
- **Salam only.** The skill greets with "As-Salamu Alaykum" and answers with "Walaikum-As-Salam". Please don't add other greeting variants as defaults. (If a person asks for a different greeting, the skill already follows them.)
- **Titles are always capitalised:** Bhai, Bhaiya, Apu, Apa.
- **Never guess and store.** The skill must not save inferred gender or age. Changes that weaken this won't be merged.
- **Keep SKILL.md tight and example-led.** Prefer one clear example over three paragraphs. The full prompt must stay under 8,000 characters (CI checks it).
- **Be kind.** Discussions about names, gender and culture can touch people personally. Assume good intent and explain, don't lecture.

## Making a change

1. Fork the repo and create a branch: `fix/short-description` or `feat/short-description`.
2. Edit `skills/asif-bhaiya/SKILL.md` (the single source of truth).
3. Rebuild the plain prompt: `python3 tools/build_prompt.py`
   - Changed a rule that's also in `prompts/short-prompt.txt`? Update it by hand and keep it under 1,500 characters.
4. Add or update a test case in `tests/cases.json` and a passing reply in `tests/sample-outputs.json`.
5. Run the checks:

   ```bash
   python3 tools/check_skill.py
   python3 tools/build_prompt.py --check
   python3 tests/check.py tests/sample-outputs.json
   ```

6. Add a line under **Unreleased** in `CHANGELOG.md` that credits you and your pull request:

   ```
   - Fix Apa for older women in drafts. ([#12](https://github.com/Asif2BD/Asif-Bhaiya-Skill/pull/12) by @your-handle)
   ```

7. Open a pull request against `main`. Say which test case shows the problem and the fix. The maintainer is asked to review every pull request automatically.

CI runs the same checks on every pull request.

ধন্যবাদ (thank you)!
