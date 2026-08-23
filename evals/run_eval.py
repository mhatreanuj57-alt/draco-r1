"""
DracoR1 eval harness — base model vs fine-tuned model, side by side.

Usage (LM Studio local server running on port 1234):
    python evals/run_eval.py --base http://localhost:1234/v1 --model draco-r1

Load both GGUFs one at a time in LM Studio (same port), run the script twice:
    1. with base model loaded   -> saves results/base.json
    2. with DracoR1 loaded      -> saves results/draco_r1.json

Then generate the markdown table for the README:
    python evals/run_eval.py --compare results/base.json results/draco_r1.json
"""

import argparse
import json
import os
import time
import urllib.request

PROMPTS = {
    "math": [
        "Solve step by step: If 3x + 7 = 25, what is x?",
        "A train travels 120 km in 1.5 hours. What is its average speed? Explain each step.",
        "What is 15% of 240? Show your working.",
        "Simplify: (x^2 - 9) / (x - 3). Explain the factoring.",
        "Ravi buys 4 notebooks at Rs 45 each and pays with Rs 200. How much change? Walk through it.",
    ],
    "coding": [
        "Write a Python function that reverses a string without using slicing.",
        "Write a Python function to check if a number is prime. Include edge cases.",
        "Explain what this prints: print([i*i for i in range(5) if i % 2 == 0])",
        "Write a Python function that counts word frequency in a sentence and returns the top 3.",
        "Fix this code: def add(a,b): return a-b",
    ],
    "marathi": [
        "तुमचे नाव काय आहे आणि तुम्ही काय करू शकता?",
        "पिकनिकला जाण्यासाठी काय काय घ्यावे, याची यादी मराठीत द्या.",
        "मराठीत सांगा: पाऊस का पडतो?",
        "'धन्यवाद' या शब्दाचा वापर करून एक वाक्य बनवा.",
        "मला मराठीत एक छोटी गोष्ट सांगा.",
    ],
}


def chat(base_url: str, model: str, prompt: str, timeout: int = 180) -> str:
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
        "max_tokens": 512,
        "stream": False,
    }).encode()
    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())["choices"][0]["message"]["content"]


def run(base_url: str, model: str, out_path: str) -> None:
    results = {"model": model, "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), "runs": []}
    for category, prompts in PROMPTS.items():
        for prompt in prompts:
            print(f"[{category}] {prompt[:60]}...")
            answer = chat(base_url, model, prompt)
            results["runs"].append({"category": category, "prompt": prompt, "answer": answer})
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(results['runs'])} runs -> {out_path}")


def compare(path_a: str, path_b: str) -> None:
    a, b = json.load(open(path_a, encoding="utf-8")), json.load(open(path_b, encoding="utf-8"))
    lookup_b = {(r["category"], r["prompt"]): r["answer"] for r in b["runs"]}
    out_dir = os.path.dirname(path_a) or "."
    md_path = os.path.join(out_dir, "comparison.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(f"# Base vs {b['model']}\n\n")
        last_cat = None
        for r in a["runs"]:
            if r["category"] != last_cat:
                f.write(f"\n## {r['category']}\n\n")
                last_cat = r["category"]
            f.write(f"**Prompt:** {r['prompt']}\n\n")
            f.write(f"<details><summary>Base</summary>\n\n{r['answer']}\n\n</details>\n\n")
            pair = lookup_b.get((r["category"], r["prompt"]), "_missing_")
            f.write(f"<details><summary>{b['model']}</summary>\n\n{pair}\n\n</details>\n\n---\n\n")
    print(f"Side-by-side comparison -> {md_path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="DracoR1 eval harness")
    ap.add_argument("--base", default="http://localhost:1234/v1", help="OpenAI-compatible base URL")
    ap.add_argument("--model", default="draco-r1", help="model id as served by the server")
    ap.add_argument("--out", default=None, help="output json path")
    ap.add_argument("--compare", nargs=2, metavar=("A_JSON", "B_JSON"),
                    help="skip inference; build side-by-side markdown from two saved runs")
    args = ap.parse_args()

    if args.compare:
        compare(*args.compare)
    else:
        out = args.out or os.path.join("results", f"{args.model.replace('/', '_')}.json")
        run(args.base, args.model, out)
