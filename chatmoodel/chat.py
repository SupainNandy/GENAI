from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_groq import ChatGroq
model = ChatGroq(model="openai/gpt-oss-120b")
print("Choose your Ai mode")
print("press 1 for Angry mode")
print("press 2 for Funny mode")
print("press 3 for Sad mode")

check = int(input("Enter your mode"))

if check == 1:
    mode = "You are a Angry Ai, response aggressively"
elif check == 2 :
    mode = "You are a Funny Ai, response with humor and jokes"
elif check == 3:
    mode  = "you are a "
message=[
    SystemMessage(content=mode)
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


