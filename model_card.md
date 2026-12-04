# Model Card: Phishing Tracker

## Limitations and Biases

- **Keyword retrieval is brittle.** The retriever only finds indicators whose exact keywords appear in the message. A scam worded in unfamiliar language, such as a request for money from a "friend" with no flagged words, can slip through in offline mode.
- **No context understanding in offline mode.** A legitimate message that uses a word like "urgent" can be flagged as suspicious, which produces false positives.
- **English-centric knowledge base.** The indicators reflect English-language phishing patterns. Messages in other languages are likely to be missed.
- **Bias against non-native English writers.** The "poor grammar or odd wording" indicator can unfairly flag legitimate messages from people who write English as a second language. I kept it low severity for that reason, but the bias remains.
- **The AI can be wrong and overconfident.** The confidence score is the model's own estimate, not a measured probability, so it should not be trusted as calibrated.
- **Prompt injection is only partly handled.** The prompt tells the model to treat the message as data, but a determined attacker could still try to manipulate it.
- **Small knowledge base and small test set.** Ten indicators and eleven test messages are enough to demonstrate the system, not to prove it is reliable.

## Potential Misuse and Prevention

- **Misuse:** Someone could use the tracker to test which phishing messages evade detection, then refine their scams until they get a safe verdict. People could also over-trust a "likely safe" verdict and skip their own judgment.
- **Prevention:** The tool only analyzes messages. It never writes or improves them, and it does not explain how to evade detection. Every result carries a reminder that it is a decision aid, not a guarantee, and the human review step keeps a person in charge. Input is length-limited and validated, and API keys stay in a Git-ignored `.env` file.
- **Privacy:** Users could paste real emails containing personal data. The README tells users to test with fake messages, and saved reports keep only a 200-character preview. Messages sent to the Gemini API leave the user's machine, so users should check Google's data terms.

## Surprises During Reliability Testing

**TODO: write this after running the evaluation, in your own words.** Look at the results files in `assets/` and answer: Which test case surprised you most? Did Gemini and the offline rules disagree anywhere? Did the prompt-injection message affect the AI's verdict? Did a legitimate message get flagged? Be specific and use the real numbers.

## Collaboration with AI

I used Claude to plan the repo setup, design the architecture, and write and explain the code, and I tested and ran everything myself.

### Suggestion I Accepted

**TODO: confirm and rewrite in your own words.** One real example: Claude suggested building the tracker around RAG (retrieving known phishing red flags and feeding them into the model's prompt), plus an offline fallback and a test harness. I accepted it because it fit the assignment's requirement that the AI feature be integrated into the app's logic, and it kept the project runnable without an API key.

### Suggestion I Did Not Accept As Written

**TODO: confirm and rewrite in your own words.** One real example: Claude recommended the Claude API as the simplest option, which needs paid credit. I chose Google's free Gemini tier instead, so the project costs nothing to run, and the code was adapted to that choice. Another: Claude suggested Git Bash for the terminal commands, but I stayed with PowerShell, which meant the commands had to be rewritten for it. Add a third example from your own experience if you have one.
