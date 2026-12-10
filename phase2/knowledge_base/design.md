# CYBERSAFE Phase 2 – Knowledge Base Design

## 1. Introduction
CYBERSAFE is a cybersecurity awareness chatbot designed to provide users with information and guidance about cybersecurity threats and safe online practices.
In Phase 2, the chatbot uses a rule-based knowledge system instead of an external AI API. It stores cybersecurity information as facts and logical rules and uses an inference engine to derive conclusions from the available information.
The knowledge base acts as the information storage component of the chatbot.

## 2. Objectives of the Knowledge Base
The main objectives are:
- Store verified cybersecurity knowledge.
- Represent cybersecurity information using logical facts and rules.
- Identify relationships between cybersecurity conditions and conclusions.
- Support logical reasoning through the inference engine.
- Provide explainable answers based on known facts and applicable rules.
- Avoid generating conclusions that cannot be supported by the available knowledge.

## 3. Knowledge Base Structure
The knowledge base consists of two main components:

### 3.1 Facts
Facts represent information known to be true about a particular cybersecurity scenario.
Facts are represented using Python tuples.
Example:

    ("unknown_sender", "email_01")
    ("contains_suspicious_link", "email_01")
    ("requests_password", "email_01")
These facts indicate that email_01 has an unknown sender, contains a suspicious link and requests password information.

### 3.2 Rules
Rules represent logical relationships between conditions and conclusions.
A rule contains:
- Head: The conclusion that can be derived.
- Body: The conditions that must be satisfied to derive the conclusion.
Example:
    IF unknown_sender(?email)
    AND contains_suspicious_link(?email)
    AND requests_password(?email)
    THEN potentially_phishing(?email)
The variable ?email allows the same rule to work with different email scenarios.

## 4. Cybersecurity Categories
The knowledge base will cover the following cybersecurity domains:
1. Phishing Detection
2. Password Security
3. Two-Factor Authentication
4. Malware Detection
5. Safe Browsing
6. Account Security
7. Data Privacy
8. Online Scams
Each category will contain relevant facts and logical rules.

## 5. Predicate Representation
Predicates are used to represent properties and relationships in the knowledge base.
Examples:

| Predicate | Description |

| unknown_sender(email) | Indicates an unknown email sender |
| contains_suspicious_link(email) | Indicates a suspicious link in an email |
| requests_password(email) | Indicates a request for password information |
| has_2fa(account) | Indicates that an account has two-factor authentication |
| weak_password(account) | Indicates that an account has a weak password |
| malware_detected(file) | Indicates malware detection in a file |

Predicates will be used in both facts and logical rules.

## 6. Variable Representation
Variables represent unknown values in logical expressions.
Variables will use a question mark prefix.
Examples:
- ?email
- ?account
- ?file
- ?website
- ?user
Variables allow rules to be applied to different entities without creating separate rules for each entity.

## 7. Naming Conventions
The following naming conventions will be followed:
- Predicate names will use lowercase letters.
- Multiple words will be separated using underscores.
- Variables will begin with a question mark.
- Facts will be represented using tuples.
- Rules will have clearly defined heads and bodies.
- Consistent predicate names will be maintained throughout the project.

## 8. Integration with the Inference Engine
The knowledge base will be used by the inference engine to answer cybersecurity-related queries.
The inference engine will use:
- Unification to match variables with known values.
- Backward chaining to prove a requested conclusion using facts and rules.
- Forward chaining to derive conclusions from available facts and applicable rules.
The inference engine will use the knowledge base to determine whether a conclusion can be proved.

## 9. Expected Outcome
The completed knowledge base will contain verified cybersecurity facts and at least 15 domain-specific logical rules.
It will provide the information required by the inference engine to answer cybersecurity queries and explain the reasoning behind its conclusions.
The knowledge base will form the foundation of the CYBERSAFE Phase 2 rule-based chatbot.