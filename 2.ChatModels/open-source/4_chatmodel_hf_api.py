from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os
load_dotenv()

# source https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
#  This model is Avalable on the huggingface server
llm=HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.2",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN")
)

# source https://huggingface.co/models
model = ChatHuggingFace(llm=llm)

prompt = input("Enter your query!")
result = model.invoke(prompt)
print(result.content)