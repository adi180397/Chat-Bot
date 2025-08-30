import os
import sys
from SRC.vectorstore import VectorStore
from SRC.logger import logging
from SRC.exception import CustomException
from SRC.retriever import Retriever

if __name__=="__main__":
    logging.info("Execution started")
    
    try:
        vector_obj=VectorStore()
        ret_obj=Retriever()
        retriever=ret_obj.get_retriever()
        result=retriever.invoke("how to take selfi")
        
    except Exception as e:
        raise CustomException(e,sys)
    