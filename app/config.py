import os
import urllib
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Get database connection details from environment variables with fallbacks
db_driver = os.getenv('DB_DRIVER', 'ODBC Driver 17 for SQL Server')
db_server = os.getenv('DB_SERVER', 'DESKTOP-R38I2HK')
db_name = os.getenv('DB_NAME', 'LinhKienMayTinh')
db_trusted_connection = os.getenv('DB_TRUSTED_CONNECTION', 'yes')

params = urllib.parse.quote_plus(
    f"DRIVER={{{db_driver}}};"
    f"SERVER={db_server};"
    f"DATABASE={db_name};"
    f"Trusted_Connection={db_trusted_connection};"
)

class Config:
    SQLALCHEMY_DATABASE_URI = f"mssql+pyodbc:///?odbc_connect={params}"

    SQLALCHEMY_TRACK_MODIFICATIONS = False