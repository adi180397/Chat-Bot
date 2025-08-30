import pandas as pd
import numpy as np
import sys
import os
from dataclasses import dataclass

@dataclass
class DataConfig:
    Data_path=os.join.path("Arifact","data.csv")

class DataIngestion:
    def __init__(self):
        self.data_path=DataConfig()
        
    def load_data(self):
        df=pd.read_csv("D:\NLP\NLP Projects\Apple_chatbot_rag\Data\apple_data_csv.csv") 
        os.makedirs(os.path.dirname(self.data_path),exist_ok=True)
           
