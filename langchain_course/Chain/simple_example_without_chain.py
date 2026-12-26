from dotenv import load_dotenv 
from langchain_groq import ChatGroq 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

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

# step 1  invoke the prompt 
prompt_value = prompt.invoke({"topic": "Machine Learning"})

# print(prompt_value)

# Step 2 : send the prompt to the model 
model_output = model.invoke(prompt_value)
# print(model_output)

# Step 3 parse the model's response
final_output = parser.invoke(model_output)
print(final_output)
