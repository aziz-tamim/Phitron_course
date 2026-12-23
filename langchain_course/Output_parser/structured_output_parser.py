from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers.structured import (
    ResponseSchema,
    StructuredOutputParser,
)
load_dotenv()

#define the model
model = ChatGroq(model='openai/gpt-oss-20b')

#Define the Schema 
response_schema = [
    ResponseSchema(
        name = "Fact_1",
        description = "The first fact about the topic"
    ),
        ResponseSchema(
        name = "Fact_2",
        description = "The first fact about the topic"
    ),
        ResponseSchema(
        name = "Fact_3",
        description = "The first fact about the topic"
    ),
        ResponseSchema(
        name = "Fact_4",
        description = "The first fact about the topic"
    ),
        ResponseSchema(
        name = "Fact_5",
        description = "The first fact about the topic"
    ),
]

# Create the parser
parser = StructuredOutputParser.from_response_schemas(
    response_schema
)

# Create the prompt 
template = PromptTemplate(
    template = """
    Give me 5 facts about {topic}.
    {format_instruction}
    """,
    input_variables=["topic"],
    partial_variables={"format_instruction":parser.get_format_instructions()}
)

#create the chain
chain = template | model | parser 

# invoke the chain
result = chain.invoke(
    {"topic" : "Machine Learning"}
)

print(result)
print(result['Fact_1'])
