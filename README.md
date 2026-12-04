# Phishing Tracker

An AI-assisted phishing message checker that retrieves known phishing red flags, uses them to judge a message, and tracks every result with human review.

## Original Project (Modules 1-3)

This project builds on **Game Glitch Investigator** (repo: `ai110-module1show-gameglitchinvestigator-starter`). In the original project, I worked with an AI assistant to find and fix bugs in a small number-guessing game, practicing how to read AI generated code critically and verify that fixes actually worked. The old game code is kept in the `legacy_game/` folder.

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


## Design Decisions

- **Keyword retrieval instead of embeddings.** It is simple, transparent, and easy to test, and anyone can read why an indicator matched. The trade off is that it misses messages worded differently from the keywords, and it cannot understand context (a coworker writing "urgent" looks the same as a scammer).
- **Offline fallback.** The tracker still works without an API key or when the model call fails, so the project is reproducible for anyone. The trade-off is that rule-based explanations are much less insightful, and the scoring thresholds are simple and somewhat arbitrary.
- **Structured JSON output that is validated.** The code checks the verdict is one of three allowed values and the confidence is a number from 0 to 1, falling back if not, so a malformed model reply cannot crash the app.
- **Untrusted-message prompt.** The prompt tells the model to treat the message as data and ignore instructions inside it, since attackers can embed instructions in phishing text. This reduces but does not eliminate the risk.
- **Command line interface.** It keeps setup minimal and the focus on the AI pipeline, at the cost of a less polished user experience.
- **Privacy.** Reports store only a 200-character preview of each message, and `.env`, logs, and reports are excluded from Git.

## Testing Summary

Test harness: `python tests/run_evaluation.py` (offline rules) and `python tests/run_evaluation.py --gemini` (AI model). Results are saved in `assets/evaluation_results_offline.md` and `assets/evaluation_results_gemini.md`.

**What worked:** 
    I created a new repo from an old project, changed the remote, and pushed with the history intact.
    I found and fixed three real problems: the cloned folder never existed, PowerShell rejected mkdir assets diagrams, and the tests folder already existed from the game project. Each time I read the error, worked out the cause, and moved on.
    I switched from Claude to Gemini because of cost, got the API key working, and kept it out of Git.
    I built an app with validation, retrieval, an AI step, a fallback, human review, logging, and a test harness.
    The retriever matches obvious phishing messages, because they contain several of the knowledge base's keywords.
    The validator handles empty, non-text, and over-long input without crashing.
    The offline fallback keeps the app running when the API is unavailable.

**What did not:** 
    The lunch-style "urgent" message (tricky_legit_urgent) may be flagged in offline mode, because keywords can't tell a coworker from a scammer.
    The "friend stuck abroad" message (tricky_no_keywords) probably slipped through offline, since it has no flagged words.
    The prompt-injection message might fool Gemini, or it might not. That outcome is the interesting thing to report either way.
    Gemini may have hit free-tier limits or model-name errors, which would show as offline (AI error) in the results.

**What I learned:** 
    Version control is a safety net. Commits, remotes, and .gitignore let you experiment, recover, and protect secrets like API keys.
    Error messages are information. Most of your problems were solved by reading the message, locating the cause (wrong shell, folder already exists, wrong directory), and fixing that one thing.
    Environment matters. The same command behaves differently in PowerShell and Git Bash, and virtual environments, requirements.txt, and .env files are what make a project reproducible.
    Structure helps. Separate files for validation, retrieval, analysis, and tracking made each piece testable on its own.
    Documentation is part of the product. A README and model card let someone else understand, run, and judge your work.

## Reflection

This project taught me that AI output is a draft to verify rather than a fact, since the model can be wrong or overconfident and its confidence score is only its own estimate. Retrieval augmented generation helped by giving the model concrete phishing indicators to build its explanations from, but the answers could only be as good as the information retrieved. I learned that guardrails, an offline fallback, and a human review step are part of building a trustworthy system, because they let it fail safely and keep a person in charge of security decisions. Testing with labeled messages showed me where the system really breaks, which proved that a demo that looks good tells you much less than measured results do. Along the way, I solved problems by breaking the project into small steps, testing each piece, reading error messages for clues, and adapting to constraints like cost and tools instead of expecting everything to work the first time.
