import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_connection():
         db=mysql.connector.connect(host='localhost',user='root',password=os.getenv('password'),database='product_expiry_management_system')
         return db