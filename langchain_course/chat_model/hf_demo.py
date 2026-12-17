# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
# load_dotenv()

# llm = HuggingFaceEndpoint(
#     repo_id="meta-llama/Llama-3.1-8B-Instruct",
#     task="conversational",
#     max_new_tokens=100,
# )

# model = ChatHuggingFace(llm=llm)

# result = model.invoke("What is the capital of Bangladesh?")

# print(result.content)


from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-1.5B-Instruct",
    task="text-generation",
    pipeline_kwargs={"max_new_tokens": 100, "return_full_text": False},
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of Bangladesh?")

print(result.content)