from langchain.document_loaders import csv_loader
loader=csv_loader("apple_data_csv.csv")
docs=loader.load()

from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=200)
chunk=splitter.split_documents(docs)
embed_model=SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")



