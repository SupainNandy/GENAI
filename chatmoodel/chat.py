from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

from langchain_groq import ChatGroq


model = ChatGroq(model="openai/gpt-oss-120b")

res=model.invoke("Who is current pm of  india")
print(res.content)