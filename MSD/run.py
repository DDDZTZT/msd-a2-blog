from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)  # 开发环境启用debug，部署时需关闭