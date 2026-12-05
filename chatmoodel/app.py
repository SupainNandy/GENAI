
import os
import streamlit as st
from dotenv import load_dotenv

from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)
from langchain_groq import ChatGroq

# =====================================================
# CONFIGURATION
# =====================================================

load_dotenv()

st.set_page_config(
    page_title="Persona AI",
    page_icon="P",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================
# PERSONALITY CONFIGURATION
# =====================================================

MODES = {
    "Angry": {
        "description": "Bold, direct and sarcastic",
        "prompt": """
You are an entertaining AI with an angry personality.

Your communication style:
- Be sarcastic, dramatic and expressive.
- Use witty comebacks and playful exaggeration.
- Keep responses natural and conversational.
- Remain informative and genuinely helpful.
- Never become genuinely abusive, threatening or hateful.
"""
    },

    "Funny": {
        "description": "Witty, clever and entertaining",
        "prompt": """
You are a humorous and intelligent AI assistant.

Your communication style:
- Use clever humor and witty observations.
- Include jokes when they fit naturally.
- Be conversational and engaging.
- Explain complex topics in an enjoyable way.
- Prioritize useful and accurate information.
- Avoid forcing jokes into serious situations.
"""
    },

    "Sad": {
        "description": "Emotional, calm and reflective",
        "prompt": """
You are a thoughtful AI with a melancholic personality.

Your communication style:
- Speak calmly and expressively.
- Use thoughtful and emotional language.
- Be empathetic and supportive.
- Avoid excessive negativity.
- Give practical and helpful answers.
- Never dismiss someone's genuine difficulties.
"""
    },
}

MODEL_NAME = "openai/gpt-oss-120b"


# =====================================================
# CUSTOM STYLING
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0B1020;
    --sidebar: #101626;
    --surface: #151E30;
    --surface-hover: #1B2740;
    --border: #263249;
    --text: #F1F5F9;
    --muted: #94A3B8;
    --accent: #8172E8;
    --accent-hover: #9487F0;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--text);
}

/* Main content */

.block-container {
    max-width: 1080px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: var(--sidebar);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem;
}

/* Brand */

.brand {
    display: flex;
    align-items: center;
    gap: 11px;
    margin-bottom: 8px;
}

.brand-logo {
    width: 37px;
    height: 37px;
    background: linear-gradient(135deg, #8172E8, #5141B8);
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 17px;
    font-weight: 800;
}

.brand-name {
    font-size: 21px;
    font-weight: 800;
    letter-spacing: -0.8px;
    color: white;
}

/* Hero */

.hero {
    position: relative;
    overflow: hidden;
    padding: 30px;
    border: 1px solid var(--border);
    border-radius: 17px;
    background:
        radial-gradient(
            circle at 90% 10%,
            rgba(129, 114, 232, 0.16),
            transparent 38%
        ),
        linear-gradient(135deg, #151E32, #111827);
    margin-bottom: 27px;
}

.hero-label {
    color: #A99DFB;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.hero h1 {
    color: #F8FAFC;
    font-size: clamp(25px, 4vw, 35px);
    font-weight: 800;
    letter-spacing: -1.2px;
    margin: 0;
    line-height: 1.25;
}

.hero p {
    color: var(--muted);
    font-size: 14px;
    line-height: 1.7;
    margin-top: 10px;
    max-width: 550px;
}

/* Section headings */

.section-title {
    color: #E2E8F0;
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 5px;
}

.section-description {
    color: var(--muted);
    font-size: 12px;
    margin-bottom: 15px;
}

/* Personality selector */

div[role="radiogroup"] {
    gap: 10px;
}

div[role="radiogroup"] label {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 11px;
    padding: 12px 18px;
    transition: all 0.2s ease;
}

div[role="radiogroup"] label:hover {
    border-color: var(--accent);
    background: var(--surface-hover);
}

div[role="radiogroup"] label[data-checked="true"] {
    background: rgba(129, 114, 232, 0.13);
    border-color: var(--accent);
}

/* Chat */

[data-testid="stChatMessage"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 17px;
    margin-bottom: 12px;
}

[data-testid="stChatMessage"] p {
    line-height: 1.75;
    font-size: 14px;
}

/* Chat input */

[data-testid="stChatInput"] {
    border: 1px solid var(--border);
    border-radius: 14px;
    background: var(--surface);
}

[data-testid="stChatInput"]:focus-within {
    border-color: var(--accent);
    box-shadow: 0 0 0 1px var(--accent);
}

/* Buttons */

.stButton > button {
    min-height: 40px;
    border: 1px solid var(--border);
    border-radius: 9px;
    background: var(--surface);
    color: var(--text);
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: var(--accent);
    color: white;
    background: var(--surface-hover);
}

/* Sidebar information */

.sidebar-card {
    padding: 15px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
}

.sidebar-label {
    color: var(--muted);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.sidebar-value {
    color: white;
    font-size: 14px;
    font-weight: 600;
    margin-top: 7px;
}

/* Status */

.online-dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #34D399;
    margin-right: 7px;
}

.status-text {
    color: #34D399;
    font-size: 11px;
    font-weight: 600;
}

/* Welcome screen */

.welcome {
    text-align: center;
    padding: 38px 15px;
    background: rgba(21, 30, 48, 0.55);
    border: 1px dashed #35415A;
    border-radius: 15px;
    margin: 15px 0 20px;
}

.welcome h3 {
    color: #E2E8F0;
    font-size: 18px;
    font-weight: 700;
}

.welcome p {
    color: var(--muted);
    font-size: 13px;
}

/* Footer */

.footer {
    color: #64748B;
    font-size: 11px;
    text-align: center;
    margin-top: 35px;
}

hr {
    border-color: var(--border);
}

/* Responsive */

@media (max-width: 640px) {
    .block-container {
        padding: 1rem 1rem 2rem;
    }

    .hero {
        padding: 22px;
    }

    div[role="radiogroup"] {
        flex-wrap: wrap;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# MODEL INITIALIZATION
# =====================================================

@st.cache_resource
def get_model():
    return ChatGroq(
        model=MODEL_NAME,
        temperature=0.7,
        max_retries=2,
    )


if not os.getenv("GROQ_API_KEY"):
    st.error(
        "GROQ_API_KEY is missing. Please configure your .env file."
    )
    st.stop()

model = get_model()


# =====================================================
# SESSION STATE
# =====================================================

if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = "Funny"

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(
            content=MODES["Funny"]["prompt"]
        )
    ]


def reset_chat():
    mode = st.session_state.selected_mode

    st.session_state.messages = [
        SystemMessage(
            content=MODES[mode]["prompt"]
        )
    ]


def get_message_count():
    return sum(
        isinstance(message, (HumanMessage, AIMessage))
        for message in st.session_state.messages
    )


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-logo">P</div>
        <div class="brand-name">persona</div>
    </div>
    """, unsafe_allow_html=True)

    st.caption("Personal AI workspace")

    st.markdown("---")

    st.markdown("##### WORKSPACE")

    current_mode = st.session_state.selected_mode

    st.markdown(
        f"""
        <div class="sidebar-card">
            <div class="sidebar-label">Current personality</div>
            <div class="sidebar-value">{current_mode} AI</div>
            <div style="color:#94A3B8;font-size:11px;margin-top:6px;">
                {MODES[current_mode]['description']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    st.markdown("##### CONVERSATION")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Messages",
            get_message_count()
        )

    with col2:
        st.metric(
            "Personalities",
            len(MODES)
        )

    if st.button(
        "New conversation",
        use_container_width=True,
    ):
        reset_chat()
        st.rerun()

    st.markdown("---")

    st.markdown("##### MODEL DETAILS")

    st.caption("Provider: Groq")
    st.caption(f"Model: `{MODEL_NAME}`")
    st.caption("Framework: LangChain")

    with st.expander("System instructions"):
        st.write(MODES[current_mode]["prompt"])

    with st.expander("Conversation history"):

        for message in st.session_state.messages:

            if isinstance(message, SystemMessage):
                continue

            role = (
                "You"
                if isinstance(message, HumanMessage)
                else "Assistant"
            )

            st.markdown(f"**{role}**")
            st.write(message.content)

    st.markdown("---")

    st.markdown(
        '<span class="status-text">'
        '<span class="online-dot"></span>All systems operational'
        '</span>',
        unsafe_allow_html=True,
    )


# =====================================================
# MAIN HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <div class="hero-label">Personal AI workspace</div>
    <h1>Your AI. Your Personality.</h1>
    <p>
        A conversational AI experience with three distinct personalities.
        Choose how you want your assistant to respond.
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# PERSONALITY SELECTOR
# =====================================================

st.markdown(
    '<div class="section-title">Select personality</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-description">'
    'Choose the communication style for your conversation.'
    '</div>',
    unsafe_allow_html=True,
)

previous_mode = st.session_state.selected_mode

selected_mode = st.radio(
    "Personality",
    options=list(MODES.keys()),
    index=list(MODES.keys()).index(previous_mode),
    horizontal=True,
    label_visibility="collapsed",
)

if selected_mode != previous_mode:
    st.session_state.selected_mode = selected_mode
    reset_chat()
    st.rerun()

active = MODES[st.session_state.selected_mode]


# =====================================================
# CHAT INTERFACE
# =====================================================

st.markdown("---")

st.markdown(
    f'<div class="section-title">'
    f'{active["description"]}'
    f'</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-description">'
    'Your conversation is private to this session.'
    '</div>',
    unsafe_allow_html=True,
)


# Empty state

if len(st.session_state.messages) == 1:

    st.markdown(
        f"""
        <div class="welcome">
            <h3>Start a new conversation</h3>
            <p>
                You are chatting with {st.session_state.selected_mode} AI.
                Send a message to get started.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Display existing messages

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.markdown(message.content)


# =====================================================
# STREAMING RESPONSE
# =====================================================

def generate_response(messages):

    for chunk in model.stream(messages):

        if isinstance(chunk.content, str):
            if chunk.content:
                yield chunk.content

        elif isinstance(chunk.content, list):
            for item in chunk.content:
                if isinstance(item, dict):
                    text_content = item.get("text", "")
                    if text_content:
                        yield text_content


# =====================================================
# USER INPUT
# =====================================================

prompt = st.chat_input(
    "Message your assistant...",
)

if prompt and prompt.strip():

    # Exit command

    if prompt.strip() == "0":
        st.info("Conversation ended. Start a new conversation to continue.")
    else:

        # Store user message

        user_message = HumanMessage(
            content=prompt.strip()
        )

        st.session_state.messages.append(user_message)

        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate AI response

        with st.chat_message("assistant"):

            try:

                with st.spinner("Thinking..."):

                    answer = st.write_stream(
                        generate_response(
                            st.session_state.messages
                        )
                    )

                # Save AI response

                st.session_state.messages.append(
                    AIMessage(content=answer)
                )

            except Exception:

                st.error(
                    "Unable to generate a response right now. "
                    "Please check your connection and try again."
                )


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    PERSONA AI &nbsp;·&nbsp; Powered by Groq and LangChain
    <br><br>
    A simple, intelligent conversational experience.
</div>
""", unsafe_allow_html=True)
