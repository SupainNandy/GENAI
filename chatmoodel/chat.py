from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_groq import ChatGroq
model = ChatGroq(model="openai/gpt-oss-120b")
message=[
    SystemMessage(content="You are funny Ai Agent")
]

print("Welcome to Chatbot press 0 to exit")
while True:
    promt = input("You: ")
    message.append(HumanMessage(content=promt))
    if promt == "0":
        break

    res=model.invoke(message)
    message.append(AIMessage(content=res.content))
    print("bot: "+res.content)

print(message)


