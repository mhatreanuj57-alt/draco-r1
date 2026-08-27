# DracoR1 🐉

**A personal AI assistant fine-tuned from DeepSeek-R1-Distill-Qwen-7B** — built by Anuj Mhatre.

![Python](https://img.shields.io/badge/Python-3.10%2B-FF3EA5?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.x-FF3EA5?logo=pytorch&logoColor=white)
![Colab](https://img.shields.io/badge/Train_on-Colab%20T4-FFE900?logo=googlecolab&logoColor=black)
![Dataset](https://img.shields.io/badge/Dataset-185%20examples-00FF41)
![Base](https://img.shields.io/badge/Base-DeepSeek--R1--Distill--Qwen--7B-0D0D0D)
[![Stars](https://img.shields.io/github/stars/a18-n03/draco-r1?style=flat&color=FFD700)](https://github.com/a18-n03/draco-r1/stargazers)
[![Forks](https://img.shields.io/github/forks/a18-n03/draco-r1?style=flat&color=00B4D8)](https://github.com/a18-n03/draco-r1/network/members)
[![Issues](https://img.shields.io/github/issues/a18-n03/draco-r1?style=flat&color=FF6F5E)](https://github.com/a18-n03/draco-r1/issues)

Math, coding, English, and Marathi. Trained on a free Colab T4 GPU with LoRA.

> **Pipeline:** custom JSONL dataset → `make_dataset_r1.py` → Unsloth + QLoRA fine-tune (Colab T4, ~20 min) → GGUF export → LM Studio / Ollama

## What is this?

DracoR1 is a custom fine-tuned AI model. I took the open DeepSeek-R1-Distill-Qwen-7B
base model and fine-tuned it on my own dataset so it behaves the way I want —
clear math explanations, working Python code, natural English chat, and
answers in Marathi when you ask in Marathi.

## Features

- 🧮 Step-by-step math answers
- 🐍 Python coding answers with working code
- 💬 English personality chat
- 🇮🇳 Marathi conversations (Devanagari)
- 🎯 Small dataset fine-tune — LoRA on free Colab T4 (~20 min training)

## Files

| File | What it is |
|---|---|
| `DracoR1_Train_Colab.ipynb` | The full training notebook (works on web Colab, T4 GPU) |
| `draco_r1_dataset.jsonl` | The training dataset (185 examples) |
| `make_dataset_r1.py` | Python script to regenerate/extend the dataset |

## Results

Honest eval, no cherry-picking: the same 15 prompts (5 math · 5 coding · 5 Marathi) run against both the **base model** and **DracoR1**, side by side.

| Category | Base model | DracoR1 | What changed |
|---|---|---|---|
| Math (step-by-step) | — | — | _fill after running evals_ |
| Python coding | — | — | _fill after running evals_ |
| Marathi responses | — | — | _fill after running evals_ |

**How to reproduce:** load base + fine-tuned GGUF side by side in LM Studio (local server, port 1234), then:

```bash
# with the BASE model loaded
python evals/run_eval.py --model base

# swap in DracoR1, then
python evals/run_eval.py --model draco-r1

# generate the side-by-side comparison markdown
python evals/run_eval.py --compare results/base.json results/draco-r1.json
```

<!-- Sample conversation block: paste one real base-vs-draco comparison here after the first eval run -->

## Train it yourself

1. Open [Colab](https://colab.research.google.com) → upload `DracoR1_Train_Colab.ipynb`
2. Runtime → T4 GPU
3. Run the cells, upload `draco_r1_dataset.jsonl` at Step 3
4. After training, download the GGUF and load it in LM Studio / Ollama

## Roadmap

- [ ] More Marathi examples (better grammar)
- [ ] Bigger dataset (OpenMathInstruct-style math data)
- [ ] Test on real exam questions
- [ ] Release final GGUF

## Why I built this

I'm a physics enthusiast and AI developer. I wanted my own assistant that
speaks my language — literally. DracoR1 is the first step toward a fully
personal AI, trained on hardware anyone can access for free.

---

Built with ♥ in Navi Mumbai. Red is the new black.