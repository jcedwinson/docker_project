import os

DB_HOST = os.getenv("DB_HOST", "mysql_db")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "123456")
DB_NAME = os.getenv("DB_NAME", "fastapi_db")
DB_URL = os.getenv("DB_URL", "mysql+pymysql://drf_user:drf_pass@student_db:3306/drf_db")