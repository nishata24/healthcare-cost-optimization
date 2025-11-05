import requests
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import text 
from config import DB_PASSWORD, DB_HOST, DB_PORT, DB_SERVICE_NAME, DB_USERNAME
import cx_Oracle
print(cx_Oracle.clientversion())

url = 'https://data.cms.gov/data-api/v1/dataset/44060663-47d8-4ced-a115-b53b4c270acb/data'
response = requests.get(url)
print(response.status_code)

cms_json = response.json()

df = pd.DataFrame(cms_json)

df = df.drop_duplicates()

# Alias from tnsnames.ora in wallet folder
dsn = "a1nn1cvjlvjoasys_high"  

conn = cx_Oracle.connect(dsn=dsn)  # no username/password if using auto-login wallet
cur = conn.cursor()
cur.execute("SELECT 1 FROM DUAL")
print("Connected:", cur.fetchone())
cur.close()
conn.close()

# conn = engine.connect()
# print("Connected Successfully")
# conn.close()

# with engine.begin() as conn:
#     conn.execute(text("DROP TABLE HOSPITAL_PROVIDER_COST"))
# df.to_sql("HOSPITAL_PROVIDER_COST", con=engine, if_exists="replace", index=False)

# print("Data uploaded successfully!")