from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, Task
import os

app = Flask(__name__)

# データベース設定
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'tasks.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# データベース初期化
db.init_app(app)

# データベーステーブル作成
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    """メインページ - タスク一覧を表示"""
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """タスクを追加"""
    title = request.form.get('title')
    description = request.form.get('description', '')

    if not title:
        return redirect(url_for('index'))

    new_task = Task(title=title, description=description)
    db.session.add(new_task)
    db.session.commit()

    return redirect(url_for('index'))

@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    """タスクの完了/未完了を切り替え"""
    task = Task.query.get_or_404(task_id)
    task.completed = not task.completed
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    """タスクを削除"""
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/edit/<int:task_id>', methods=['POST'])
def edit_task(task_id):
    """タスクを編集"""
    task = Task.query.get_or_404(task_id)
    task.title = request.form.get('title', task.title)
    task.description = request.form.get('description', task.description)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """API: 全タスクを取得"""
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return jsonify([task.to_dict() for task in tasks])

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """API: 特定のタスクを取得"""
    task = Task.query.get_or_404(task_id)
    return jsonify(task.to_dict())

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
