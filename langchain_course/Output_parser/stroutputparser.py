from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_persers import StrOutputParser

model = ChatGroq(model='openai/gpt-oss-20b')
prompt = PromptTemplate.from_template(
    "Explain {topic} in simple terms"
)

parser = StrOutputParser()
chain = prompt | model | parser

result = chain.invoke(
    {
        "topic" : "Machine Learning"
    }
)

# print(result)
print(type(result))