import os
import sys
import json

from dotenv import load_dotenv
load_dotenv()

MONGO_DB_URL=os.getenv("MONGO_DB_URL")
print("MONGO_DB_URL:", MONGO_DB_URL)

import certifi
ca=certifi.where()

import pandas as pd
import numpy as np
import pymongo

from networksecurity.exceptions.exception import NetworkSecurityException
from networksecurity.logging.logger import logging


class NetworkDataExtract():
    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def cs_to_json_convertor(self,file_path):
        try:
            df=pd.read_csv(file_path)
            df.reset_index(drop=True,inplace=True)
            records=list(json.loads(df.T.to_json()).values())
            return records
        except Exception as e:
            raise NetworkSecurityException(e,sys)
        
    def insert_data_mongodb(self,records,database,collection):
        try:
            self.records=records
            self.database=database
            self.collection=collection
            
            self.mongo_client=pymongo.MongoCgitlient(MONGO_DB_URL)
            self.database=self.mongo_client[self.database]
            self.collection=self.database[self.collection]
            self.collection.insert_many(self.records)
            
            return len(self.records)
        except Exception as e:
            raise NetworkSecurityException(e,sys)
        

if __name__=="__main__":
    FILE_PATH="Network_Data\phisingData.csv"
    DATABASE="Prabhas_ML_Project"
    Collection="NetworkData"
    networkodj=NetworkDataExtract()
    records=networkodj.cs_to_json_convertor(file_path=FILE_PATH)
    print(records)
    no_of_records=networkodj.insert_data_mongodb(records=records,database=DATABASE,collection=Collection)
    print(f"Total {no_of_records} records inserted successfully into the database {DATABASE} and collection {Collection}")