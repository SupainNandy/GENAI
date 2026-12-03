from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

#Normal implementation of hugging face
llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation",
)

model = ChatHuggingFace(llm=llm)

res = model.invoke("Who is the current PM of India?")
print(res.content)



#Ussing pipe line
llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-0.5B-Instruct",
    task="text-generation",
    pipeline_kwargs={
        "temperature": 0.5,
        "max_new_tokens": 100,
    },
)

model = ChatHuggingFace(llm=llm)

res = model.invoke("Who is the current PM of India?")
print(res.content)
