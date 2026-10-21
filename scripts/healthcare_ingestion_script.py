import pandas as pd
import os
import zipfile
from sqlalchemy import create_engine
import logging
import time
from pathlib import Path

os.makedirs('logs', exist_ok=True)

logging.basicConfig(
     filename='logs/healthcare_ingestion_db.log',
     level=logging.DEBUG,
     format='%(asctime)s - %(levelname)s - %(message)s',
     filemode= 'a')

engine = create_engine("sqlite:///healthcare.db")

def ingest_db(df,table_name,engine):
    '''this function will ingest the dataframe into database table'''
    df.to_sql(table_name,con=engine,if_exists='replace',index= False)


def load_raw_data():
  '''this function will load the CSV as dataframe and ingest into db'''
  start= time.time()
  project_dir = Path(__file__).resolve().parent.parent
  zip_path = project_dir / "data" / "raw" / "diabetes+130-us-hospitals+for+years+1999-2008.zip"
  with zipfile.ZipFile(zip_path) as z:
     for file in z.namelist():
        if file.endswith('.csv'):
           df= pd.read_csv(z.open(file))
           logging.info(f'Ingesting {file} in db')
           ingest_db(df,os.path.basename(file)[:-4],engine)
  end=time.time()
  total_time=(end-start)/60
  logging.info('Ingestion Completed')
  logging.info(f'Total Time Taken {total_time} minutes')

if __name__== '__main__':
  load_raw_data()

