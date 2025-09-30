from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    db.init_app(app)

    # 注册路由蓝图（后续routes.py需定义）
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    # 创建数据库表（首次运行时）
    with app.app_context():
        db.create_all()

    return app