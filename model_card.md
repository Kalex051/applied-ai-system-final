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


## Collaboration with AI

I used Claude to plan the repo setup, design the architecture, and write and explain the code, and I tested and ran everything myself.


