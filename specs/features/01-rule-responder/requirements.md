# Feature 1: Rule Responder – Requirements

## 1. Purpose
The rule responder allows the chatbot to reply to user messages using predefined rules and patterns.

## 2. Functional Requirements
- The chatbot must accept text input from the user.
- It must identify keywords or patterns in the user's message.
- It must use regular expressions (regex) to match different types of messages.
- It must use a dictionary to store predefined responses.
- It must return an appropriate response when a message matches a rule.
- It must return a default response when no rule matches.
- It must continue accepting messages until the user chooses to exit.

## 3. Non-Functional Requirements
- The chatbot should respond quickly.
- The program should be easy to understand and use.
- It should handle empty or unexpected input without crashing.
- The code should be organised and readable.

## 4. Constraints
- Python 3.10 or later must be used.
- Only Python's standard library should be used.
- Regular expressions and dictionaries must be included.
- The matching function and rule table must be written by the student.

## 5. Expected Outcome
A working rule-based chatbot that recognises common user messages and responds using predefined rules. 