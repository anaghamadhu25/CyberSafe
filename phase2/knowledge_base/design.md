
# CYBERSAFE AI Phase 2 – Knowledge Base Design

## 1. Introduction

CYBERSAFE AI is a cybersecurity awareness chatbot designed to provide users with information and guidance about cybersecurity threats and safe online practices.

In Phase 2, the chatbot uses a rule-based knowledge system. It stores cybersecurity information as facts and logical rules and uses an inference engine to derive conclusions from the available information.

The knowledge base acts as the information storage component of the chatbot. It provides the facts and rules required for logical reasoning and explainable responses.

## 2. Objectives of the Knowledge Base

The main objectives are:

- Store cybersecurity knowledge in a structured format.
- Represent cybersecurity information using logical facts and rules.
- Identify relationships between cybersecurity conditions and conclusions.
- Support logical reasoning through the inference engine.
- Provide explainable conclusions based on known facts and applicable rules.
- Avoid generating conclusions that cannot be supported by the available knowledge.

## 3. Knowledge Base Structure

The knowledge base consists of two main components:

### 3.1 Facts

Facts represent information available about a particular cybersecurity scenario.

Facts are represented using Python tuples.

Example:

    ("unknown_sender", "email_01")
    ("contains_suspicious_link", "email_01")
    ("requests_password", "email_01")

These facts indicate that email_01 has an unknown sender, contains a suspicious link and requests password information.

The project also contains predefined demonstration scenarios in `facts.py` to test the inference engine.

### 3.2 Rules

Rules represent logical relationships between conditions and conclusions.

A rule contains:

- Head: The conclusion that can be derived.
- Body: The conditions that must be satisfied to derive the conclusion.
- Rule ID: A unique identifier for the rule.
- Explanation: A description of the reasoning behind the conclusion.

Example:

    IF unknown_sender(?email)
    AND contains_suspicious_link(?email)
    AND requests_password(?email)
    THEN potentially_phishing(?email)

The variable ?email allows the same rule to work with different email scenarios.

Rules are implemented as Rule objects in `rules.py`.

## 4. Cybersecurity Categories

The knowledge base covers the following cybersecurity domains:

1. Phishing Detection
2. Password Security
3. Two-Factor Authentication
4. Malware Detection
5. Safe Browsing
6. Account Security
7. Data Privacy
8. Online Scams
9. Suspicious Attachments
10. SMS and Call-Based Fraud

Each category contains relevant facts and logical rules representing cybersecurity conditions and possible conclusions.

## 5. Predicate Representation

Predicates represent properties and relationships in the knowledge base.

Examples:

| Predicate | Description |
|---|---|
| unknown_sender(email) | Indicates an unknown email sender |
| contains_suspicious_link(email) | Indicates a suspicious link in an email |
| requests_password(email) | Indicates a request for password information |
| creates_urgency(email) | Indicates urgency in an email |
| impersonates_organization(email) | Indicates that an email claims to represent an organization |
| attachment_type_executable_or_macro(email) | Indicates an executable or macro-enabled attachment |
| two_factor_disabled(account) | Indicates that two-factor authentication is disabled |
| antivirus_warning_triggered(software) | Indicates that antivirus software has generated a warning |
| reuses_password_across_accounts(user, password) | Indicates password reuse across accounts |
| app_requests_excessive_permissions(app) | Indicates excessive application permissions |

Predicates are used in both facts and logical rules.

## 6. Variable Representation

Variables represent unknown values in logical expressions.

Variables use a question mark prefix.

Examples:

- ?email
- ?account
- ?software
- ?url
- ?user
- ?password

Variables allow rules to be applied to different entities without creating separate rules for each entity.

## 7. Naming Conventions

The following naming conventions are followed:

- Predicate names use lowercase letters.
- Multiple words are separated using underscores.
- Variables begin with a question mark.
- Facts are represented using tuples.
- Rules have clearly defined heads and bodies.
- Each rule has a unique identifier.
- Consistent predicate names are maintained throughout the project.

## 8. Integration with the Inference Engine

The knowledge base is integrated with the inference engine to support cybersecurity-related reasoning.

The inference engine uses:

- **Unification:** Matches variables in logical expressions with known values.
- **Forward Chaining:** Applies rules repeatedly to available facts to derive new conclusions.
- **Backward Chaining:** Attempts to prove a requested conclusion using relevant rules and facts.

The forward chaining implementation returns the original facts along with newly inferred facts.

The rule tracing module identifies the rule responsible for an inferred conclusion and provides an explanation of the reasoning.

These components help make the chatbot's conclusions understandable and traceable.

## 9. Expected Outcome

The knowledge base provides structured cybersecurity facts and logical rules for the Phase 2 chatbot.

It supports multiple cybersecurity domains and enables the inference engine to derive conclusions from available facts.

The knowledge base, together with the inference engine and rule tracing module, forms the foundation of the CYBERSAFE AI Phase 2 rule-based chatbot.
