# ⚡ Discrete Structures Flashcard App
### CMPS 2120 — Open Note Study Tool

A lightweight, self-hosted flashcard app for studying Discrete Structures (Propositional Logic → Proofs). Built with zero dependencies — just Python + HTML/CSS/JS.

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/Atlas-Protocols/discrete-flashcards.git
cd discrete-flashcards

# 2. Run server
python3 server.py

# 3. Open browser
open http://localhost:4200
```

---

## ✨ Features

| Feature | Details |
|:---|:---|
| **62 Flashcards** | Props, NAND, Translations, Quantifiers, Inference, Proofs, Labs |
| **Topic Filters** | Drill any specific topic |
| **Mastery Tracking** | Mark "Got It" or "Review Again" |
| **Progress Bar** | Card X of N, % complete |
| **Shuffle Mode** | Randomize deck |
| **Keyboard Shortcuts** | `Space` flip, `→/←` nav, `G` mastered, `R` review |
| **Zero dependencies** | Python stdlib only. No npm, no framework. |

---

## 📁 Structure

```
flashcard-app/
├── index.html    # Full app (UI + all 62 cards — self-contained)
└── server.py     # 6-line Python HTTP server — port 4200
```

---

## 🧠 Topics Covered

- **Propositional Logic** — operators, truth tables, tautologies, contradictions
- **NAND Logic** — universal gate, build ¬/∧/∨ from NAND, non-associativity
- **Translations** — English ↔ logic, if/only if/necessary/sufficient
- **Logic Laws** — De Morgan, Implication, Contrapositive, Absorption
- **Quantifiers** — ∀/∃, negation, nested quantifiers, truth values
- **Rules of Inference** — Modus Ponens/Tollens, Hyp. Syllogism, UI, DS
- **Proofs** — Direct, Contradiction, Contrapositive, Cases, WLOG, Existence
- **Lab Specials** — specific Lab 1, 2, 3 exam-targeted cards

---

## 🔧 Extend the Deck

All cards live in the `DECK` array in `index.html`. Add a card:

```js
{
  topic: "Your Topic",
  q: "Question text (HTML ok)",
  a: "Answer text (HTML ok)",
  hint: "Optional exam tip"
}
```

No rebuild required. Just refresh the browser.

---

## 💡 The Framework

This is a general-purpose, self-owned study system — like NotebookLM but you own the data and it runs locally. Drop in any subject's cards. Extrapolate to any field.

**Built by:** Eternal Flame × Antigravity AI  
**License:** MIT — share freely
