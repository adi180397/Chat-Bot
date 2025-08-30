from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv
load_dotenv()
import os
api_key=os.getenv("groq_api")
from langchain.document_loaders import csv_loader
llm=ChatGroq(model="openai/gpt-oss-120b",api_key=api_key)


