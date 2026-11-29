# Feature 1: Rule Responder – Implementation Plan

## 1. Overview
The rule responder will be the first working feature of the chat application. It will match user messages against predefined patterns and return suitable responses.

## 2. Implementation Steps
1. Import Python's `re` module for regular expression matching.
2. Create a dictionary containing message patterns and their corresponding responses.
3. Write a matching function to check user messages against the patterns.
4. Return the response associated with the first matching rule.
5. Provide a default response when no pattern matches.
6. Create a simple chat loop that accepts messages until the user exits.
7. Test the feature using different inputs.

## 3. Main Components
- **Rule dictionary:** Stores patterns and responses.
- **Matching function:** Checks whether a user's message matches a rule.
- **Chat loop:** Handles repeated user input and displays responses.

## 4. Student Implementation
The student will write the rule table and matching function to demonstrate an understanding of dictionaries, regular expressions, and functions.

## 5. Expected Result
The chatbot should recognise supported messages, return appropriate responses, and handle messages that do not match any rule.