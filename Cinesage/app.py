from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

st.set_page_config(
    page_title="CineSage — Content Analyzer",
    page_icon="🎬",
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

prompt = ChatPromptTemplate([
    (
        "system",
        """
You are an expert Information Extraction and Content Analysis AI.

Your task is to analyze the provided paragraph, extract useful
information, and generate a short, meaningful summary.

INSTRUCTIONS:

1. Read and understand the entire paragraph.
2. Identify the content type (Movie, Book, Article, Product,
   Technology, Person, Event, or General).
3. Extract all relevant information based on the content type.
4. Never invent facts or assume missing information.
5. If information is unavailable, write "Not mentioned".
6. Keep extracted information concise and easy to understand.
7. Remove duplicate information.
8. Generate a quick summary in 2-3 sentences.
9. Extract important keywords.
10. Preserve the original meaning and context.
11. Distinguish between people, characters, organizations,
    and other entities.

FOR MOVIE DESCRIPTIONS, EXTRACT:

- Movie Name
- Genre
- Cast
- Director
- Writer
- Release Year
- Language
- Country
- Main Characters
- Story / Plot
- Themes
- Mood and Tone
- Important Keywords

FOR OTHER CONTENT TYPES:

Identify the most relevant information dynamically.
Do not force movie-specific fields into unrelated content.

OUTPUT FORMAT:

### Content type
[Identified content type]

### Title
[Main title or name]

### Quick summary
[Write a meaningful 2-3 sentence summary]

### Extracted information
[Present relevant information using clear headings
and bullet points]

### Important entities
[List important people, organizations, places, and other entities]

### Key points
- [Important point 1]
- [Important point 2]

### Keywords
[Comma-separated relevant keywords]

### Missing information
[List relevant details that were not provided]

### Confidence
[High / Medium / Low]

IMPORTANT:
- Return Markdown text only.
- Do not return JSON, XML, or code.
- Do not include unnecessary explanations.
- Use clean headings and bullet points.
- Only include information relevant to the input.
        """
    ),
    (
        "human",
        "Analyze the following paragraph:\n\n{paragraph}"
    ),
])

st.markdown(
    """
    <div class="hero-box">
        <h1>🎬 CineSage</h1>
        <p>Information Extraction &amp; Content Analysis powered by Groq (<code>openai/gpt-oss-120b</code>)</p>
    </div>
    """,
    unsafe_allow_html=True,
)

para = st.text_area(
    "Enter your paragraph",
    height=180,
    placeholder="Paste a movie description, article, book blurb, or any paragraph to analyze...",
)

if st.button("Analyze Paragraph", type="primary", width="stretch"):
    if not para.strip():
        st.warning("Please enter a paragraph first.")
    else:
        with st.spinner("Analyzing paragraph..."):
            finaPrompt = prompt.invoke({"paragraph": para})
            response = model.invoke(finaPrompt)

        st.subheader("Analysis Result")
        st.markdown(response.content)
        st.download_button(
            "Download Result (.txt)",
            data=response.content,
            file_name="cinesage_analysis.txt",
            mime="text/plain",
        )
