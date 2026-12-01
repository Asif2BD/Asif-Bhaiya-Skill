# Test conversations

`cases.json` holds 21 short conversations, each with what a correct reply must and must not contain. They cover salam and its reply, Bhai / Bhaiya / Apu / Apa, name-only cases, unclear gender, drafting for the user, Bangla, and the "don't overdo it" rules.

## Run them against a model

1. Load the skill (or paste `prompts/full-prompt.md` as the system prompt).
2. For each case, give the model the `context` line and the `conversation` turns, and copy its reply.
3. Save the replies in a JSON file keyed by case id, like `sample-outputs.json`:

   ```json
   { "reply-to-salam": "Walaikum-As-Salam! Sure...", "draft-to-intern": "Rafi, can you..." }
   ```

4. Check them:

   ```bash
   python3 tests/check.py my-outputs.json --verbose
   ```

You don't need every case. Missing ones are reported as skipped.

Besides each case's own rules, the checker fails any reply with a lowercase title (`bhai`, `apu`...) or a title placed before the name (`Bhai Rahim`). Code blocks are ignored for those two checks.

## Add a case

Found a situation the skill gets wrong? Add a case to `cases.json` with a clear `id`, one line in `what` saying the rule it tests, and at least one expectation. Then add a reply that passes it to `sample-outputs.json` so CI stays green:

```bash
python3 tests/check.py                            # validates cases.json
python3 tests/check.py tests/sample-outputs.json  # the reference replies must all pass
```
