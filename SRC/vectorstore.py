import os
import sys
from langchain_community.vectorstores import FAISS
from SRC.embedder import doc_splitter
from sentence_transformers import SentenceTransformer
from SRC.logger import logging
from SRC.exception import CustomException
from langchain_community.embeddings import HuggingFaceBgeEmbeddings

class VectorStore:
    def __init__(self):
        self.splitter_obj=doc_splitter()
        self.splitted_doc=self.splitter_obj.split_docs()
        

        
    def Embed_model_Initalization(self):
        try:
            self.embed_model=HuggingFaceBgeEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
            logging.info("Embed model inialized")
            
        except Exception as e:
            raise CustomException(e,sys)
            

    def Build_store(self):
        try:
            self.Embed_model_Initalization()
            self.vector_store=FAISS.from_documents(self.splitted_doc,self.embed_model)
            logging.info("Vectors created and stored successfully")
            return self.vector_store
        except Exception as e:
            raise CustomException(e,sys)
        
        