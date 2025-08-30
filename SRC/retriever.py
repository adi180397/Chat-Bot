import os
import sys
from SRC.vectorstore import VectorStore
from SRC.exception import CustomException
from SRC.logger import logging

class Retriever:
    
    try:
        def __init__(self):
            self.obj=VectorStore()
            self.vector=self.obj.Build_store()
        
        def get_retriever(self):
            self.retriever=self.vector.as_retriever(search_type="similarity", search_kwargs={"k": 3})
            logging.info("Retriever created sucessfully")
            return self.retriever
        
    except Exception as e:
        raise CustomException(e,sys)

        