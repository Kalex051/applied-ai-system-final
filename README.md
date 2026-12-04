# Phishing Tracker

An AI-assisted phishing message checker that retrieves known phishing red flags, uses them to judge a message, and tracks every result with human review.

## Original Project (Modules 1-3)

This project builds on **Game Glitch Investigator** (repo: `ai110-module1show-gameglitchinvestigator-starter`). **TODO: check this against your old README and rewrite in your own words.** In the original project, I worked with an AI assistant to find and fix bugs in a small number-guessing game, practicing how to read AI-generated code critically and verify that fixes actually worked. The old game code is kept in the `legacy_game/` folder.

## Title and Summary

**Phishing Tracker** takes a suspicious email or text, looks up matching red flags in a knowledge base (urgent language, password requests, shady links, and more), and asks an AI model (Google Gemini) to give a verdict, a confidence score, and a plain-English explanation built from that evidence. A person then confirms or corrects the result, and everything is saved to a tracker log. It matters because phishing is one of the most common ways people get hacked, and explanations help people learn to spot it rather than just trusting a score.

## Architecture Overview

```mermaid
flowchart TD
    A["User pastes a message - app.py"] --> B["Validator guardrails - validator.py"]
    B -->|invalid input| X["Friendly error and log entry"]
    B -->|valid input| C["Retriever: keyword match - retriever.py"]
    KB[("Phishing indicators knowledge base")] --> C
    C --> D["Prompt builder: message plus retrieved indicators"]
    D --> E{"API key present and model reachable?"}
    E -->|yes| F["Gemini returns verdict, confidence, explanation as JSON"]
    E -->|no or error| G["Offline rule-based fallback"]
    F --> H["Response checks: valid verdict and confidence range"]
    H -->|malformed reply| G
    H -->|valid| I["Result shown to user"]
    G --> I
    I --> J["Human review: user agrees or corrects the verdict"]
    J --> K[("Tracker: reports.jsonl and tracker.log")]
    T["Test harness: labeled messages and guardrail checks"] --> B
    T --> R["Pass/fail summary saved in assets"]
```

The diagram source is in `diagrams/architecture.mmd`. Data flows left to right through five stages:

1. **Validator** rejects empty, non-text, or over-long input before anything else runs.
2. **Retriever** scans the message for keywords from `data/phishing_indicators.md` and ranks matching indicators by severity.
3. **Analyzer** puts the retrieved indicators into a prompt, so the AI's explanation is built from that evidence (this is the RAG feature). If Gemini is unavailable or returns a malformed reply, it falls back to rule-based scoring.
4. **Human review** lets the user agree or correct the verdict.
5. **Tracker** saves the report and logs what happened.

## Setup Instructions

Requires Python 3.9 or newer.

1. Clone the repo and enter the folder:
   ```
   git clone https://github.com/YOUR-USERNAME/applied-ai-system-final.git
   cd applied-ai-system-final
   ```
2. Create and activate a virtual environment.
   - Windows PowerShell: `python -m venv .venv` then `.venv\Scripts\Activate.ps1`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. (Optional) Add a free Gemini API key from https://aistudio.google.com. Create a file named `.env` in the project folder containing:
   ```
   GEMINI_API_KEY=your-key-here
   GEMINI_MODEL=gemini-2.5-flash
   ```
   Without a key, the app still runs using the offline rule-based fallback. If you get a "model not found" error, set `GEMINI_MODEL` to a current Flash model name from AI Studio.
5. Run the app: `python app.py`
6. Run the evaluation: `python tests/run_evaluation.py` (add `--gemini` to test the AI model).

Use fake messages only. Do not paste real personal information.

## Sample Interactions

**TODO: run `python app.py`, then replace each block below with your real terminal output (at least 3 examples, ideally one phishing, one safe, one tricky).**

**Example 1: obvious phishing**

Input:
```
TODO: paste the message you entered
```
Output:
```
TODO: paste the result block from the app
```

**Example 2: normal message**

Input:
```
TODO
```
Output:
```
TODO
```

**Example 3: tricky case**

Input:
```
TODO
```
Output:
```
TODO
```

## Design Decisions

- **Keyword retrieval instead of embeddings.** It is simple, transparent, and easy to test, and anyone can read why an indicator matched. The trade-off is that it misses messages worded differently from the keywords, and it cannot understand context (a coworker writing "urgent" looks the same as a scammer).
- **Offline fallback.** The tracker still works without an API key or when the model call fails, so the project is reproducible for anyone. The trade-off is that rule-based explanations are much less insightful, and the scoring thresholds are simple and somewhat arbitrary.
- **Structured JSON output that is validated.** The code checks the verdict is one of three allowed values and the confidence is a number from 0 to 1, falling back if not, so a malformed model reply cannot crash the app.
- **Untrusted-message prompt.** The prompt tells the model to treat the message as data and ignore instructions inside it, since attackers can embed instructions in phishing text. This reduces but does not eliminate the risk.
- **Command-line interface.** It keeps setup minimal and the focus on the AI pipeline, at the cost of a less polished user experience.
- **Privacy.** Reports store only a 200-character preview of each message, and `.env`, logs, and reports are excluded from Git.

## Testing Summary

Test harness: `python tests/run_evaluation.py` (offline rules) and `python tests/run_evaluation.py --gemini` (AI model). Results are saved in `assets/evaluation_results_offline.md` and `assets/evaluation_results_gemini.md`.

**TODO: fill in with your real numbers, for example:** "Offline rules matched the expected verdict on X of 11 messages; Gemini matched Y of 11. Guardrail checks passed 5 of 5. Average confidence was Z."

**What worked:** TODO (for example, which cases both modes got right).

**What did not:** TODO (look at the Fail and Partial rows, especially the tricky cases, and say why).

**What I learned:** TODO.

## Reflection

**TODO: 3-5 sentences in your own words about what this project taught you about AI and problem-solving.** The graded responsible-AI reflection (limitations, misuse, surprises, and AI collaboration) is in [model_card.md](model_card.md).
