# Compare base and tuned model runs

## Record the model identity

Before each evaluation record the active LM Studio model name and quantization.

Use distinct filenames for base and tuned results so the second run cannot overwrite the first.

## Control prompt formatting

Capture the formatted prompt for one short question before comparing runs.

Check system instructions and delimiters. Different chat templates can change answers independently of tuning.

## Align evaluation rows

Match base and tuned answers by the original question before generating a comparison table.

Flag missing or duplicated questions instead of pairing responses by position alone.

## Separate truncation from errors

Review answers that end mid-sentence or inside a code block.

Record the output cap beside each truncated response. Repeat with matching limits before scoring accuracy.

## Inspect training overlap

Search the local training JSONL for distinctive phrases from the evaluation questions.

Mark near duplicates separately so memorized examples cannot dominate the held-out score.
