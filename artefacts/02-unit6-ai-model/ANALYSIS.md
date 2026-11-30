---
title: "Unit 6 AI model analysis"
permalink: /artefacts/02-unit6-ai-model/analysis/
---

# Implementing and Evaluating a Simple AI Model — Analysis (~300 words)

*Philip C. Asiala. Formative activity, Unit 6 — Principles of Artificial Intelligence I, Launch into Computing (LIC25_PCOM7E), University of Essex Online, October 2026 A. See the [artefact note]({{ "/artefacts/02-unit6-ai-model/" | relative_url }}).*

## Problem

Unsolicited messages waste attention and can enable fraud. The AI model solves a binary text-classification problem: decide whether an SMS is **spam** or **ham** so filters can quarantine high-risk messages before a user acts on them.

## Approach

I adapted the module sample’s core pattern—`CountVectorizer` + `MultinomialNB` in a scikit-learn `Pipeline`—to the public SMS Spam Collection dataset (commonly hosted from the UCI collection). After cleaning labels to `{ham, spam}`, the data were split 80/20 with stratification. Bag-of-words features feed a Naive Bayes classifier that estimates class likelihoods from word counts. This reverse-engineering path matches the unit guidance: start from a working example, then scale it with a real public dataset and proper evaluation.

## Results and limitations

On the held-out test set (1,115 messages) the model reaches **accuracy 0.984**, with spam **precision 0.958**, **recall 0.920**, and **F1 0.938** (see `output/metrics.csv` and the confusion matrix). Limitations remain. The feature space ignores word order and sarcasm; a tiny vocabulary shift (new scam phrasing) can hurt recall. Class imbalance means accuracy alone can look reassuring while missing rare spam. MultinomialNB also assumes conditional independence of tokens, which text violates. Finally, the model scores a message—it does not by itself decide quarantine policy.

## Ethical considerations

Spam filters act on private communication. False positives suppress legitimate messages (missed appointments, job offers); false negatives expose users to phishing. Training data may over-represent English or particular scam styles, biasing performance for other communities. Opacity matters: users and operators should treat model output as a **proposal** for a rule-based or human-reviewed action, not an uncontestable verdict—especially if scores feed automated blocking or account flags. Dataset provenance, purpose limitation, and periodic re-evaluation are required before enterprise deployment. In short, a useful spam score is still only decision-support until governance decides what action that score is allowed to trigger.

## References

Almeida, T.A., Hidalgo, J.M.G. and Yamakami, A. (2011) ‘Contributions to the study of SMS spam filtering: new collection and results’, *Proceedings of the 11th ACM Symposium on Document Engineering*, pp. 259–262.

Pedregosa, F. et al. (2011) ‘Scikit-learn: Machine Learning in Python’, *Journal of Machine Learning Research*, 12, pp. 2825–2830.
