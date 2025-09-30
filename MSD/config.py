import os
from dotenv import load_dotenv  # 需先执行pip install python-dotenv，补充到requirements.txt

load_dotenv()  # 加载.env文件中的环境变量
class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///blog.db')  # 默认SQLite路径
    SQLALCHEMY_TRACK_MODIFICATIONS = False