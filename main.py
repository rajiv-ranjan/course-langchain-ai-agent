from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
# from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
import os

load_dotenv()


prompt = PromptTemplate(
    input_variables=["topic"],
    template="What is the capital of {topic}?",
)

llm = ChatOllama(model="llama3.2")

print(llm.invoke(prompt.format(name="France")))
