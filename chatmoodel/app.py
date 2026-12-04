from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

st.set_page_config(
    page_title="Funny AI Agent",
    page_icon="🤖",
    layout="centered",
)

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .hero-box {
        padding: 1.1rem 1.35rem;
        border-radius: 14px;
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.14), rgba(16, 185, 129, 0.10));
        border: 1px solid rgba(128, 128, 128, 0.22);
        margin-bottom: 1.25rem;
    }
    .hero-box h1 {
        margin: 0;
        font-size: 1.7rem;
    }
    .hero-box p {
        margin: 0.35rem 0 0 0;
        opacity: 0.82;
        font-size: 0.95rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def get_model():
    return ChatGroq(model="openai/gpt-oss-120b")


model = get_model()

if "message" not in st.session_state:
    st.session_state.message = [
        SystemMessage(content="You are funny Ai Agent,and reply evry message in funny way")
    ]

if "ended" not in st.session_state:
    st.session_state.ended = False

with st.sidebar:
    st.header("Chatbot Info")
    st.caption("Model: `openai/gpt-oss-120b` (Groq)")
    st.caption("Persona: *You are funny Ai Agent*")

    turn_count = sum(1 for m in st.session_state.message if not isinstance(m, SystemMessage))
    st.metric("Messages", turn_count)

    if st.button("New Chat", type="primary", width="stretch"):
        st.session_state.message = [
            SystemMessage(content="You are funny Ai Agent")
        ]
        st.session_state.ended = False
        st.rerun()

    with st.expander("Message History"):
        st.write([{"role": type(m).__name__, "content": m.content} for m in st.session_state.message])

st.markdown(
    """
    <div class="hero-box">
        <h1>🤖 Funny AI Agent</h1>
        <p>Welcome to Chatbot — ask anything, or enter <b>0</b> to exit.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

for msg in st.session_state.message:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(msg.content)

if st.session_state.ended:
    st.info("Chat ended (you entered `0`). Click **New Chat** in the sidebar to start again.")

promt = st.chat_input(
    "Type your message (or 0 to exit)...",
    disabled=st.session_state.ended,
)

if promt is not None and promt != "":
    st.session_state.message.append(HumanMessage(content=promt))

    if promt == "0":
        st.session_state.ended = True
        st.rerun()

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(promt)

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking of something funny..."):
            res = model.invoke(st.session_state.message)
        st.markdown(res.content)

    st.session_state.message.append(AIMessage(content=res.content))
