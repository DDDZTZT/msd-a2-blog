import sqlite3
from datetime import datetime

class Blog():
    def __init__(self, title, content, author, date):
        self.__title = title
        self.__content = content
        self.__author = author
        self.__date = date
    
    @property
    def title(self):
        return self.__title
    
    @property
    def content(self):
        return self.__content
    
    @property
    def author(self):
        return self.__author
    
    @property
    def date(self):
        return self.__date
    
    def __str__(self):
        return f"标题: {self.__title}\n作者: {self.__author}\n日期: {self.__date}\n内容: {self.__content}"

class BlogManager:
    def __init__(self, db_path="blog.db"):
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self):
        """初始化数据库和表结构"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS blogs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                author TEXT NOT NULL,
                date TEXT NOT NULL,
                created_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
    
    def add_blog(self, title, content, author, date):
        """添加新文章到数据库"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO blogs (title, content, author, date)
                VALUES (?, ?, ?, ?)
            ''', (title, content, author, date))
            conn.commit()
            conn.close()
            return f"成功添加文章: {title}"
        except sqlite3.IntegrityError:
            return f"错误: 标题 '{title}' 已存在"
        except Exception as e:
            return f"错误: 添加文章失败 - {str(e)}"
    
    def search_by_title(self, title):
        """根据标题查询文章"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT title, content, author, date FROM blogs WHERE title = ?
        ''', (title,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return Blog(result[0], result[1], result[2], result[3])
        else:
            return f"未找到标题为 '{title}' 的文章"
    
    def get_all_titles(self):
        """获取所有文章的标题列表"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT title FROM blogs ORDER BY created_time DESC')
        results = cursor.fetchall()
        conn.close()
        
        return [result[0] for result in results]
    
    def update_blog(self, title, content=None, author=None, date=None):
        """更新文章内容"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 构建动态更新语句
            update_fields = []
            params = []
            
            if content is not None:
                update_fields.append("content = ?")
                params.append(content)
            if author is not None:
                update_fields.append("author = ?")
                params.append(author)
            if date is not None:
                update_fields.append("date = ?")
                params.append(date)
            
            if not update_fields:
                return "错误: 没有提供要更新的字段"
            
            params.append(title)
            cursor.execute(f'''
                UPDATE blogs SET {', '.join(update_fields)} WHERE title = ?
            ''', params)
            
            conn.commit()
            conn.close()
            
            if cursor.rowcount > 0:
                return f"成功更新文章: {title}"
            else:
                return f"错误: 未找到标题为 '{title}' 的文章"
                
        except Exception as e:
            return f"错误: 更新文章失败 - {str(e)}"
    
    def delete_blog(self, title):
        """删除文章"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('DELETE FROM blogs WHERE title = ?', (title,))
            conn.commit()
            conn.close()
            
            if cursor.rowcount > 0:
                return f"成功删除文章: {title}"
            else:
                return f"错误: 未找到标题为 '{title}' 的文章"
                
        except Exception as e:
            return f"错误: 删除文章失败 - {str(e)}"
    
    def search_by_author(self, author):
        """根据作者查询文章"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT title, content, author, date FROM blogs WHERE author = ? ORDER BY created_time DESC
        ''', (author,))
        results = cursor.fetchall()
        conn.close()
        
        if results:
            blogs = [Blog(result[0], result[1], result[2], result[3]) for result in results]
            return blogs
        else:
            return f"未找到作者为 '{author}' 的文章"

def main():
    blog_manager = BlogManager()
    
    print("欢迎使用博客管理系统 (数据库版)")
    
    while True:
        print("\n请选择操作:")
        print("1. 添加新文章")
        print("2. 根据标题查询文章")
        print("3. 查看所有文章标题")
        print("4. 根据作者查询文章")
        print("5. 更新文章")
        print("6. 删除文章")
        print("7. 退出")
        
        choice = input("请输入选项 (1-7): ")
        
        if choice == '1':
            title = input("请输入文章标题: ")
            content = input("请输入文章内容: ")
            author = input("请输入作者姓名: ")
            date = input("请输入发布日期 (格式如: 2024-01-01): ")
            print(blog_manager.add_blog(title, content, author, date))
            
        elif choice == '2':
            title = input("请输入要查询的文章标题: ")
            result = blog_manager.search_by_title(title)
            print("\n" + str(result))
            
        elif choice == '3':
            titles = blog_manager.get_all_titles()
            if titles:
                print("\n所有文章标题:")
                for i, title in enumerate(titles, 1):
                    print(f"{i}. {title}")
            else:
                print("暂无文章")
            
        elif choice == '4':
            author = input("请输入要查询的作者姓名: ")
            result = blog_manager.search_by_author(author)
            if isinstance(result, list):
                print(f"\n找到 {len(result)} 篇作者为 '{author}' 的文章:")
                for blog in result:
                    print("\n" + str(blog) + "\n" + "-" * 50)
            else:
                print(result)
                
        elif choice == '5':
            title = input("请输入要更新的文章标题: ")
            print("请输入要更新的内容 (直接回车跳过不更新):")
            content = input("新内容: ")
            author = input("新作者: ")
            date = input("新日期 (格式如: 2024-01-01): ")
            
            # 处理空输入
            content = content if content else None
            author = author if author else None
            date = date if date else None
            
            print(blog_manager.update_blog(title, content, author, date))
            
        elif choice == '6':
            title = input("请输入要删除的文章标题: ")
            confirm = input(f"确定要删除文章 '{title}' 吗? (y/n): ")
            if confirm.lower() == 'y':
                print(blog_manager.delete_blog(title))
            else:
                print("取消删除操作")
            
        elif choice == '7':
            print("感谢使用，再见!")
            break
        
        else:
            print("无效的选项，请重新输入")

if __name__ == "__main__":
    main()