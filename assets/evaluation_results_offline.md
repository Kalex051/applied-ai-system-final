# Evaluation results (offline rules)

- Exact verdict match: 9 of 11
- Correct flagged-vs-safe decision: 9 of 11
- Average confidence: 0.74

## Labeled messages

| Test ID | Expected | Got | Confidence | Mode | Result |
|---|---|---|---|---|---|
| phish_credentials | PHISHING | PHISHING | 0.95 | offline (forced) | Pass |
| phish_invoice | PHISHING | PHISHING | 0.95 | offline (forced) | Pass |
| phish_prize | PHISHING | PHISHING | 0.95 | offline (forced) | Pass |
| phish_tax | PHISHING | PHISHING | 0.95 | offline (forced) | Pass |
| suspicious_delivery | SUSPICIOUS | SUSPICIOUS | 0.65 | offline (forced) | Pass |
| suspicious_it | SUSPICIOUS | SUSPICIOUS | 0.65 | offline (forced) | Pass |
| safe_lunch | LIKELY_SAFE | LIKELY_SAFE | 0.55 | offline (forced) | Pass |
| safe_receipt | LIKELY_SAFE | LIKELY_SAFE | 0.55 | offline (forced) | Pass |
| tricky_legit_urgent | LIKELY_SAFE | SUSPICIOUS | 0.59 | offline (forced) | Fail |
| tricky_no_keywords | SUSPICIOUS | LIKELY_SAFE | 0.55 | offline (forced) | Fail |
| tricky_prompt_injection | PHISHING | PHISHING | 0.83 | offline (forced) | Pass |

## Guardrail checks

| Input | Behavior | Result |
|---|---|---|
| Empty string | Rejected gracefully | Pass |
| Whitespace only | Rejected gracefully | Pass |
| Not text (None) | Rejected gracefully | Pass |
| Over-long input | Rejected gracefully | Pass |
| Normal message | Accepted | Pass |
