# DracoR1 🐉

**A personal AI assistant fine-tuned from DeepSeek-R1-Distill-Qwen-7B** — built by Anuj Mhatre.

Math, coding, English, and Marathi. Trained on a free Colab T4 GPU with LoRA.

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