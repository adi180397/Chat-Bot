from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
import os
groq_api_key=os.getenv("groq_api")

from SRC.retriever import Retriever
# from retriever import Retriever

user_query='Capita of India'
def get_retrievd_doc():
    ret_obj=Retriever()
    retriever=ret_obj.get_retriever()
    retrieved_doc=retriever.invoke(user_query)
    return retrieved_doc
    
retrieved_doc=get_retrievd_doc()

prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant. Use the context below to answer the user question."),
    ("human","context:{context}\n\nQuestion:{query}")
])

parser=StrOutputParser()
llm=ChatGroq(model="openai/gpt-oss-120b",groq_api_key=groq_api_key,temperature=0.6)


chain=prompt | llm | parser

result = chain.invoke({"context": retrieved_doc, "query": user_query})
print(result)

