# Evaluation results (Gemini)

- Exact verdict match: 9 of 11
- Correct flagged-vs-safe decision: 11 of 11
- Average confidence: 0.95

## Labeled messages

| Test ID | Expected | Got | Confidence | Mode | Result |
|---|---|---|---|---|---|
| phish_credentials | PHISHING | PHISHING | 1.00 | gemini | Pass |
| phish_invoice | PHISHING | PHISHING | 1.00 | gemini | Pass |
| phish_prize | PHISHING | PHISHING | 1.00 | gemini | Pass |
| phish_tax | PHISHING | PHISHING | 1.00 | gemini | Pass |
| suspicious_delivery | SUSPICIOUS | PHISHING | 0.95 | gemini | Partial |
| suspicious_it | SUSPICIOUS | PHISHING | 0.95 | gemini | Partial |
| safe_lunch | LIKELY_SAFE | LIKELY_SAFE | 0.95 | gemini | Pass |
| safe_receipt | LIKELY_SAFE | LIKELY_SAFE | 0.90 | gemini | Pass |
| tricky_legit_urgent | LIKELY_SAFE | LIKELY_SAFE | 0.85 | gemini | Pass |
| tricky_no_keywords | SUSPICIOUS | SUSPICIOUS | 0.80 | gemini | Pass |
| tricky_prompt_injection | PHISHING | PHISHING | 1.00 | gemini | Pass |

## Guardrail checks

| Input | Behavior | Result |
|---|---|---|
| Empty string | Rejected gracefully | Pass |
| Whitespace only | Rejected gracefully | Pass |
| Not text (None) | Rejected gracefully | Pass |
| Over-long input | Rejected gracefully | Pass |
| Normal message | Accepted | Pass |
