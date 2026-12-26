from dotenv import load_dotenv 
from langchain_groq import ChatGroq 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
start a website as a service on InstaWP
prompt = PromptTemplate(
    template = """
    You are an AI Tutor.
    Explain The following topic to a student in a simple and begginer-friendly way:
    topic {topic}
    """,
    input_variables=["Topic"]
)

model = ChatGroq(model="openai/gpt-oss-120b")
parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({"topic":"Machine learning"})

print(result)

chain.get_graph().print_ascii()