from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
model = ChatGroq(model="openai/gpt-oss-120b")

prompt  = ChatPromptTemplate([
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

CONTENT TYPE:
[Identified content type]

TITLE:
[Main title or name]

QUICK SUMMARY:
[Write a meaningful 2-3 sentence summary]

EXTRACTED INFORMATION:
[Present relevant information using clear headings
and bullet points]

IMPORTANT ENTITIES:
[List important people, organizations, places, and other entities]

KEY POINTS:
- [Important point 1]
- [Important point 2]

KEYWORDS:
[Comma-separated relevant keywords]

MISSING INFORMATION:
[List relevant details that were not provided]

CONFIDENCE:
[High / Medium / Low]

IMPORTANT:
- Return plain text only.
- Do not return JSON, XML, or code.
- Do not include unnecessary explanations.
- Use clean headings and bullet points.
- Only include information relevant to the input.
        """
    ),

    ("human",
      "Analyze the following paragraph:\n\n{paragraph}"
    )]
)

para= input("Enter your paragraph")

finaPrompt = prompt.invoke(
       {"paragraph": para }
       )


response = model.invoke(finaPrompt)

print(response.content)