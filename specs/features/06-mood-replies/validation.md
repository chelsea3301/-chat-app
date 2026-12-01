# Feature 6: Mood-Based Reply Selection Validation

The feature will be tested using the following cases:

1. A message containing positive words should produce a positive mood score.
2. A message containing negative words should produce a negative mood score.
3. A message containing equal positive and negative words should produce a score of zero.
4. A message containing neither positive nor negative words should produce a neutral response.
5. The program should correctly count positive and negative words in a message.
6. Words appearing in both word lists should be counted according to the scoring method.
7. Empty messages should be handled without crashing.
8. Positive scores should produce upbeat responses.
9. Negative scores should produce calm and supportive responses.
10. Zero scores should produce neutral responses.