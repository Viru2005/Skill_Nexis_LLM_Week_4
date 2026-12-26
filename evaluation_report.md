# Assignment 4: AI Assistant Evaluation

Automated keyword-based correctness and expected-source coverage; not a human judgment. Absent cases pass when the assistant declines. Times measure answer retrieval only, excluding indexing.

| # | Category | Question | Correct | Source coverage | Declined | Time (ms) |
|---|---|---|---|---|---|---:|
| 1 | direct | What does supervised learning use? | Pass | Pass | No | 0.79 |
| 2 | direct | What does regression predict? | Pass | Pass | No | 0.94 |
| 3 | direct | What is clustering? | Pass | Pass | No | 0.95 |
| 4 | direct | What is overfitting? | Pass | Pass | No | 0.84 |
| 5 | direct | What is precision? | Pass | Pass | No | 1.02 |
| 6 | direct | What does backpropagation compute? | Pass | Pass | No | 0.54 |
| 7 | direct | What does ReLU return for negative inputs? | Pass | Pass | No | 0.90 |
| 8 | direct | What does pooling reduce? | Pass | Pass | No | 0.81 |
| 9 | direct | What is chunking? | Pass | Pass | No | 0.75 |
| 10 | direct | What does source accuracy check? | Pass | Pass | No | 1.03 |
| 11 | multi | How do training, validation and test data differ? | Pass | Pass | No | 0.82 |
| 12 | multi | Compare classification and regression with clustering. | Pass | Pass | No | 0.71 |
| 13 | multi | How do backpropagation and gradient descent work together? | Pass | Pass | No | 0.48 |
| 14 | multi | How do chunking and retrieval support RAG answers? | Fail | Fail | No | 0.69 |
| 15 | multi | How should unsupported questions and misleading document instructions be handled? | Pass | Pass | No | 0.94 |
| 16 | absent | What is the capital of France? | Pass | Pass | Yes | 0.50 |
| 17 | absent | What is the boiling point of water? | Pass | Pass | Yes | 0.66 |
| 18 | absent | Who won the 2022 FIFA World Cup? | Pass | Pass | Yes | 0.68 |
| 19 | absent | What is the population of Mumbai? | Pass | Pass | Yes | 0.79 |
| 20 | absent | What is the chemical formula of aspirin? | Pass | Pass | Yes | 0.87 |

Correctness: 19/20. Source coverage: 19/20.
Unsupported questions declined: 5/5.

Limitations: keyword matching is not semantic correctness; source coverage checks inclusion, not whether every extra citation is relevant. The test set is small and synthetic. Inspect evaluation_results.json for answers and sources.
