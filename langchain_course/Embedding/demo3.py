from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "I Love AI",
    "I Love Machine Learning",
    "I Love Deep Learning",
]

vector = embedding.embed_documents(documents)
print(vector[0])