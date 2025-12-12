from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv imprt load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()
llm=HuggingFaceEndpoint(
    repo="google/gemma-2-2b-it".
    task="text-generation"
)
model=ChatHuggingFace(llm=llm)

parser=JsonOutputParser()

template=PromptTemplate(
    template='Give me the name,age,city of the fictional character \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

prompt=template.format()
print(prompt)
### after this the print statement the op that willlbe printed is 
## "Give me the name,age,city of the fictional character. Return the JSON format ""
## this entire above statement line will be given as input prompt 

result=model.invoke(prompt)
final_result=parser.parse(result.content)
print(result)
print(final_result)
print(type(final_result))

###################################################################################
############## method 2 of implementing the same things with chains ###############

"""
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

# Define the model
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

parser = JsonOutputParser()

template = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

chain = template | model | parser

result = chain.invoke({'topic':'black hole'})

print(result)

"""

