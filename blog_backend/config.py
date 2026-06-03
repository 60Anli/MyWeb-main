import os

sqlalchemy_database_url = os.getenv(
    "DATABASE_URL",
    f"mysql+pymysql://"
    f"{os.getenv('DB_USER', 'root')}:"
    f"{os.getenv('DB_PASSWORD', '020110')}@"
    f"{os.getenv('DB_HOST', '192.168.1.8')}:"
    f"{os.getenv('DB_PORT', '3306')}/"
    f"{os.getenv('DB_NAME', 'myapp')}"
)

default_avatar_url = "https://www.baidu.com/img/PCtm_d9c8750bed0b3c7d089fa7d55720d6cf.png"

# 密钥
secret_key = "zyq020110"
algorithm = "HS256"

