import pandas as pd
from langchain_community.document_loaders import CSVLoader
import sys

from dotenv import load_dotenv
load_dotenv()
from langchain.text_splitter import RecursiveCharacterTextSplitter
from SRC.exception import CustomException
from SRC.logger import logging

class doc_splitter:
    try:
        def __init__(self):
            self.loader_obj=CSVLoader("Data/apple_data_csv.csv")
            self.data=self.loader_obj.load()
            logging.info("data loaded sucessfully")
            
        def split_docs(self):
            
            self.splitter_obj=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100)
            self.splitted_docs=self.splitter_obj.split_documents(self.data)
            return self.splitted_docs
            
            
    except Exception as e:
        raise CustomException(e,sys)
    