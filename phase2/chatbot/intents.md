
# CyberSafe AI - Intent Recognition

## Purpose

The intent recognition module identifies the user's intention based on the keywords and phrases present in the input message. It helps the chatbot understand the user's query and provide an appropriate response.

## Supported Intents

The chatbot currently supports the following 16 intents:

1. greeting
2. phishing_definition
3. phishing_detection
4. password_security
5. two_factor_authentication
6. malware_definition
7. ransomware
8. url_safety
9. scam_response
10. account_protection
11. data_privacy
12. social_engineering
13. why_explanation
14. goodbye
15. out_of_scope
16. unknown

## Recognition Method

The system uses rule-based keyword matching and regular expressions.

- Converts user input to lowercase.
- Checks for predefined keywords and phrases.
- Uses regular expressions to identify complete keyword matches.
- Assigns an intent based on the matching conditions.
- Returns "unknown" when no supported intent is identified.

## Out-of-Scope Query Handling

The chatbot identifies certain unrelated queries, such as requests about jokes, recipes, weather, movies and football, and classifies them as out_of_scope.

## Dialogue Management

The dialogue manager works with intent recognition to:

- Handle greetings and goodbyes.
- Handle unclear queries.
- Ask follow-up questions when required.
- Maintain conversation context during an active interaction.
- Explain the reasoning behind phishing detection results.
