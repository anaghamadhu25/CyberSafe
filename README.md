# CYBERSAFE AI
## Offline Rule-Based Cybersecurity Awareness Chatbot Using Knowledge Representation and Inference

### 1. Project Overview

CYBERSAFE AI is a rule-based cybersecurity awareness chatbot designed to help users understand common cybersecurity threats, recognize potential phishing attempts, and learn safe online practices.

The chatbot uses intent recognition, a structured cybersecurity knowledge base, and a logical inference engine to process user queries and generate relevant responses.

It operates without external AI APIs or cloud-based language models. Its responses are based on predefined cybersecurity knowledge, facts, and logical rules.

### 2. Objectives

- Provide information about common cybersecurity threats.
- Recognize user queries using keyword-based intent recognition.
- Retrieve relevant information from a structured cybersecurity knowledge base.
- Identify potential phishing indicators in emails.
- Apply forward and backward chaining to derive logical conclusions.
- Implement unification for matching facts and rules.
- Explain conclusions through rule tracing.
- Provide an interactive chatbot interface.

### 3. Key Features

- **Intent Recognition:** Identifies user queries related to cybersecurity topics.
- **Knowledge Retrieval:** Retrieves relevant information from the cybersecurity knowledge base.
- **Dialogue Management:** Handles conversations and asks follow-up questions where required.
- **Email Analysis:** Examines email content and sender information for configured phishing indicators.
- **Knowledge Representation:** Uses facts and IF-THEN rules to represent cybersecurity knowledge.
- **Forward Chaining:** Derives conclusions from available facts by applying inference rules.
- **Backward Chaining:** Determines whether a goal can be established by working backwards through rules and facts.
- **Unification:** Matches logical expressions by finding suitable substitutions for variables.
- **Rule Tracing:** Explains the rules applied during the inference process.
- **FAQ Support:** Provides predefined answers to frequently asked cybersecurity questions.
- **Interactive Web Interface:** Provides a Streamlit-based interface for interacting with CYBERSAFE AI.

### 4. Technologies Used

- **Programming Language:** Python
- **User Interface:** Streamlit
- **Testing Framework:** Pytest
- **Knowledge Representation:** Facts and IF-THEN rules
- **Inference Techniques:** Forward Chaining and Backward Chaining
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub

### 5. Project Structure

```text
CyberSafe/
├── phase2/
│   ├── app.py
│   ├── chatbot/
│   ├── engine/
│   ├── knowledge_base/
│   ├── tests/
│   ├── report/
├── README.md
```

### 6. Installation and Execution

**Prerequisites:**
- Python 3.10 or a compatible Python version
- pip

**Step 1: Clone the repository**

```bash
git clone https://github.com/anaghamadhu25/CyberSafe.git
cd CyberSafe
```

**Step 2: Install dependencies**

```bash
py -m pip install streamlit pytest
```

**Step 3: Run the chatbot**

```bash
streamlit run phase2/app.py
```

The application will open in your default browser. If it does not open automatically, use the local URL displayed in the terminal.

### 7. Testing

The project uses Pytest to verify the functionality of its individual modules.

Run the test suite using:

```bash
py -m pytest phase2/tests -v
```

The test suite covers:

- Chatbot engine functionality
- Intent recognition
- Knowledge retrieval
- Dialogue management
- Email analysis
- Response generation
- Forward chaining
- Rule tracing
- Unification and backward chaining

### 8. Offline Functionality

CYBERSAFE AI uses a locally stored knowledge base and rule-based reasoning mechanisms. It does not require an external AI API or an internet connection to process chatbot queries once the required dependencies are installed.

### 9. Conclusion

CYBERSAFE AI demonstrates how knowledge representation and logical inference can be used to develop an offline cybersecurity awareness chatbot.

By combining intent recognition, knowledge retrieval, dialogue management, and rule-based reasoning, the system provides users with cybersecurity information and explainable conclusions.

**Note:** Phishing detection is based on configured indicators and rules. A negative result does not guarantee that an email is safe.
