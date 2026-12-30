from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel


load_dotenv()

model1 = ChatGroq(model="openai/gpt-oss-120b")
model2 = ChatGroq(model="qwen/qwen3.8-27b")

prompt1 = PromptTemplate(
    template = "Generate short and simple notes from the followeing text \n {text}",
    input_variables=["text"]
)
prompt2 = PromptTemplate(
    template = "Generate 5 short question form the following text \n {text}",
    input_variables=["text"]
)

prompt3 = PromptTemplate(
    template = "Merge the provided notes and quiz into a single document \n notes -> {notes} and quiz -> {quiz} \n {text}",
    input_variables=["notes","quiz"]
)

parser = StrOutputParser()

parallel_chain = RunnableParallel(
    {
        "notes" : prompt1 | model1 | parser,
        "quiz": prompt2 | model2 | parser
    }
)

merge_chain = prompt3 | model1 | parser # workflow 
chain = parallel_chain | merge_chain 

text = """
        Deep learning is a subset of machine learning that uses multi-layered artificial neural networks to automatically learn complex patterns from large amounts of raw data.
        Unlike traditional machine learning—where a human programmer often has to manually extract or define relevant features (like telling a model to look for specific shapes)—deep learning models figure out those features on their own as data passes through multiple stacked layers.

        How It Works

        • Neural Network Layers: Data enters through an input layer, passes through several hidden layers (which is what makes it "deep"), and exits through an output layer with a prediction.
        • Hierarchical Pattern Recognition: Each layer learns progressively more abstract features. For example, in image recognition, the first layer might detect simple edges, the next combines edges into textures or shapes, and deeper layers assemble those into recognizable objects like faces or cars.
        • Training via Trial and Error: During training, the network makes predictions, measures how far off they are from the right answer, and adjusts the mathematical weights between its connections (using algorithms like backpropagation and gradient descent) to improve accuracy over millions of examples.

"""

result = chain.invoke({"text":text})

# print("Summary:\n", result["Summary"])
# print("question:\n", result["question"])


print(result)
chain.get_graph().print_ascii()