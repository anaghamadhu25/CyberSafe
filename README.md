# CYBERSAFE AI
## Rule-Based Cybersecurity Awareness Chatbot Using Knowledge Representation and Inference Engine

### 1. Project Overview
CyberSafe AI is a rule-based cybersecurity awareness chatbot designed to help users understand common cybersecurity threats and identify potential phishing emails. It uses intent recognition, a structured knowledge base, and an inference engine to generate relevant responses and explain its conclusions.

### 2. Objectives
- Provide information about common cybersecurity threats.
- Recognize user queries using keyword-based intent recognition.
- Retrieve relevant information from a cybersecurity knowledge base.
- Identify potential phishing indicators in emails.
- Apply logical rules using forward chaining.
- Explain conclusions using rule tracing.

### 3. Key Features
- **Intent Recognition:** Identifies user queries related to cybersecurity topics.
- **Knowledge Retrieval:** Retrieves relevant information from the knowledge base.
- **Dialogue Management:** Asks follow-up questions to collect phishing-related information.
- **Email Analysis:** Examines email content and sender information for configured phishing indicators.
- **Forward Chaining:** Applies inference rules to derive conclusions from known facts.
- **Rule Tracing:** Explains which rule was applied to reach a conclusion.
- **FAQ Support:** Provides predefined answers to frequently asked cybersecurity questions.

### 4. Technologies Used
- Programming Language: Python
- Testing Framework: Pytest
- Knowledge Representation: Facts and IF-THEN rules
- Inference Technique: Forward Chaining
- Development Environment: Visual Studio Code

### 5. Project Structure
```text
CyberSafe/
│
├── phase2/
│   ├── chatbot/
│   │   ├── dialogue_manager.py
│   │   ├── email_analyzer.py
│   │   ├── intent_recognition.py
│   │   ├── intents.md
│   │   └── response_handler.py
│   │
│   ├── engine/
│   │   ├── backward_chaining.py
│   │   ├── chatbot_engine.py
│   │   ├── forward_chaining.py
│   │   ├── knowledge_retrieval.py
│   │   ├── response_generator.py
│   │   ├── rule_tracing.py
│   │   └── unification.py
│   │
│   ├── knowledge_base/
│   │   ├── facts.py
│   │   ├── faq.py
│   │   ├── knowledge_base.json
│   │   ├── knowledge_loader.py
│   │   ├── rules.py
│   │   └── trusted_senders.py
│   │
│   ├── report/
│   └── tests/
│
└── README.md
```

### 6. Installation and Execution

**Prerequisites:** Python 3.12 or a compatible Python version and pip.

Clone the repository:

```bash
git clone https://github.com/anaghamadhu25/CyberSafe.git
cd CyberSafe
```

Install the testing dependency:

```bash
py -m pip install pytest
```

Run the chatbot:

```bash
py -m phase2.chatbot.response_handler
```

Run the test suite:

```bash
py -m pytest phase2/tests -v
```

### 7. Testing

The project uses Pytest to verify the functionality of its modules through automated test cases.

The current test suite contains **50 test cases** covering:

- Chatbot engine functionality
- Dialogue management
- Intent recognition
- Knowledge retrieval
- Response generation
- Email analysis and phishing indicator detection
- Forward chaining
- Rule tracing

**Latest test result:** All 50 test cases passed successfully.

### 8. Team Contributions
The project is developed collaboratively by:

- Adithi Puranik K
- Anagha Madhu

### 9. Conclusion
CyberSafe AI demonstrates how knowledge representation and rule-based inference can be used to build a cybersecurity awareness chatbot. It combines intent recognition, knowledge retrieval, dialogue management, email analysis, and logical reasoning to provide understandable cybersecurity guidance.

**Note:** Phishing detection is based on configured indicators and rules. A negative result does not guarantee that an email is safe.