from flask import Blueprint, render_template, request, jsonify
from app import db
from app.models import Post

main_bp = Blueprint('main', __name__)

# 博客列表页（前端页面）
@main_bp.route('/')
def index():
    return render_template('index.html')

# 博客创建页（前端页面）
@main_bp.route('/create')
def create():
    return render_template('create.html')

# API：获取所有博客（供前端调用）
@main_bp.route('/api/posts', methods=['GET'])
def get_posts():
    posts = Post.query.order_by(Post.create_time.desc()).all()
    return jsonify([post.to_dict() for post in posts])

# API：创建博客（供前端表单提交）
@main_bp.route('/api/posts/create', methods=['POST'])
def create_post():
    data = request.get_json()
    if not data or not data.get('title') or not data.get('content'):
        return jsonify({'error': '标题和内容不能为空'}), 400
    new_post = Post(title=data['title'], content=data['content'])
    db.session.add(new_post)
    db.session.commit()
    return jsonify({'message': '博客创建成功', 'post': new_post.to_dict()}), 201