import os

from langchain_ollama import ChatOllama

llm = ChatOllama(
    base_url=os.environ["OLLAMA_HOST"],
    model=os.environ["OLLAMA_MODEL"],
)

response = llm.invoke("Say hello world!")
print(response.content)
