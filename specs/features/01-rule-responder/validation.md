# Feature 1: Rule Responder – Validation Plan

## 1. Testing Objectives
Confirm that the chatbot correctly identifies user messages and returns appropriate responses.

## 2. Test Cases

| Test | User Input | Expected Result |
|---|---|---|
| Greeting | Hello | A greeting response |
| Name | What is your name? | A response identifying the chatbot |
| Well-being | How are you? | A suitable response |
| Thanks | Thank you | A response acknowledging the thanks |
| Unknown input | I like oranges | A default response |
| Empty input | Press Enter without typing | A message asking for valid input |

## 3. Validation Criteria
- The chatbot must recognise supported message patterns.
- It must return the correct predefined response.
- It must provide a default response for unknown messages.
- It must handle empty input without crashing.
- It must continue running until the user exits.

## 4. Completion Condition
Feature 1 will be considered complete when all test cases pass and the chatbot works as expected.