
import streamlit as st

from phase2.engine.chatbot_engine import process_user_input
from phase2.engine.response_generator import generate_response


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CYBERSAFE | Cybersecurity Assistant",
    page_icon="🛡️",
    layout="centered"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #EAF0F4 !important;
    color: #263F52 !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    max-width: 900px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

/* Brand */
.brand {
    background: #263F52;
    padding: 25px 30px;
    border-radius: 15px;
    margin-bottom: 35px;
    border: 1px solid #59758A;
}

.brand h1 {
    color: #FFFFFF !important;
    font-size: 28px;
    font-weight: 700;
    letter-spacing: 2px;
    margin: 0;
}

.brand p {
    color: #D5E1E9 !important;
    font-size: 14px;
    margin: 5px 0 0 0;
}

/* Welcome */
.welcome h2 {
    color: #263F52 !important;
    font-size: 29px;
    font-weight: 700;
    margin-bottom: 10px;
}

.welcome p {
    color: #607586 !important;
    font-size: 16px;
    line-height: 1.6;
}

/* Suggested questions */
.stMarkdown h4 {
    color: #344F63 !important;
    font-weight: 600;
    margin-top: 28px;
    margin-bottom: 12px;
}

.stButton > button {
    background: #FFFFFF !important;
    color: #344F63 !important;
    border: 1px solid #B8C8D3 !important;
    border-radius: 10px !important;
    min-height: 52px;
    font-size: 14px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #DCE7EE !important;
    border-color: #54758C !important;
    color: #263F52 !important;
}

/* Chat cards */
.stChatMessage {
    background: #FFFFFF !important;
    border: 1px solid #D4DFE6 !important;
    border-radius: 14px !important;
    padding: 18px !important;
    margin-top: 14px;
    box-shadow: 0 2px 8px rgba(38, 63, 82, 0.04);
}

/* Avatar */
[data-testid="stChatMessageAvatar"] {
    background: #DCE5EB !important;
    border: 1px solid #C5D2DB !important;
    border-radius: 10px !important;
}

/* Chat text */
.stChatMessage p,
.stChatMessage li {
    color: #344957 !important;
    line-height: 1.65;
}

/* Speaker labels */
.speaker-label {
    color: #547083;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.3px;
    margin-bottom: 7px;
}

/* Input area */
[data-testid="stBottom"] {
    background: #EAF0F4 !important;
    border-top: none !important;
}

[data-testid="stBottom"] > div {
    background: #EAF0F4 !important;
}

/* Dark input */
[data-testid="stChatInput"] {
    background: #202630 !important;
    border: 1px solid #40566A !important;
    border-radius: 14px !important;
    box-shadow: 0 3px 12px rgba(20, 35, 48, 0.12) !important;
}

[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #F1F5F8 !important;
    -webkit-text-fill-color: #F1F5F8 !important;
    caret-color: #F1F5F8 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #AAB8C4 !important;
    -webkit-text-fill-color: #AAB8C4 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] button {
    background: #496B83 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
}

[data-testid="stChatInput"] button:hover {
    background: #5B819B !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #788B99 !important;
    font-size: 12px;
    margin-top: 35px;
    padding-bottom: 15px;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="brand">
    <h1>CYBERSAFE</h1>
    <p>Your Cybersecurity Assistant</p>
</div>

<div class="welcome">
    <h2>Your safety starts with awareness.</h2>
    <p>
        Ask questions about cybersecurity, understand online threats,
        and learn how to protect yourself in the digital world.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I'm CyberSafe AI. "
                "Ask me anything about cybersecurity. "
                "I can help you understand phishing, password security, "
                "online scams and more."
            )
        }
    ]

if "should_scroll" not in st.session_state:
    st.session_state.should_scroll = False


# --------------------------------------------------
# SUGGESTED QUESTIONS
# --------------------------------------------------

st.markdown("#### Try asking")

suggestions = [
    "What is phishing?",
    "How do I create a strong password?",
    "What is malware?",
    "What is two-factor authentication?"
]

columns = st.columns(2)

for index, question in enumerate(suggestions):
    with columns[index % 2]:
        if st.button(
            question,
            key=f"suggestion_{index}",
            use_container_width=True
        ):
            st.session_state.pending_question = question
            st.rerun()


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    if message["role"] == "user":
        avatar = ":material/person:"
        speaker = "YOU"
    else:
        avatar = ":material/shield:"
        speaker = "CYBERSAFE"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(
            f'<div class="speaker-label">{speaker}</div>',
            unsafe_allow_html=True
        )
        st.markdown(message["content"])


# --------------------------------------------------
# AUTO-SCROLL AFTER A NEW MESSAGE
# --------------------------------------------------

if st.session_state.should_scroll:

    st.html("""
    <script>
        requestAnimationFrame(() => {
            requestAnimationFrame(() => {
                const messages = document.querySelectorAll(
                    '[data-testid="stChatMessage"]'
                );

                if (messages.length > 0) {
                    messages[messages.length - 1].scrollIntoView({
                        behavior: "smooth",
                        block: "end"
                    });
                }
            });
        });
    </script>
    """, unsafe_allow_javascript=True)

    st.session_state.should_scroll = False


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

user_input = st.chat_input("Ask a cybersecurity question...")

if "pending_question" in st.session_state:
    user_input = st.session_state.pop("pending_question")


# --------------------------------------------------
# PROCESS USER MESSAGE
# --------------------------------------------------

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        result = process_user_input(user_input)

        intent = result["intent"]
        knowledge = result["knowledge"]

        response = generate_response(intent, knowledge)

    except Exception as error:
        response = (
            "Sorry, something went wrong while processing your question. "
            "Please try again."
        )
        st.error(f"Internal error: {error}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.session_state.should_scroll = True

    st.rerun()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    CYBERSAFE · Knowledge-Based Offline Cybersecurity Assistant
</div>
""", unsafe_allow_html=True)
