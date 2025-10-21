# タスク管理アプリ

Flaskを使用したシンプルなタスク管理Webアプリケーションです。

## 機能

- タスクの追加
- タスクの一覧表示
- タスクの完了/未完了の切り替え
- タスクの編集
- タスクの削除
- レスポンシブデザイン（モバイル対応）
- REST API エンドポイント

## 技術スタック

- **バックエンド**: Flask (Python)
- **データベース**: SQLite + SQLAlchemy
- **フロントエンド**: Bootstrap 5, Bootstrap Icons
- **言語**: Python 3.x

## セットアップ

### 1. 必要な環境

- Python 3.7以上

### 2. インストール

```bash
# リポジトリをクローン
git clone <repository-url>
cd cloud-flask

# 仮想環境を作成（推奨）
python -m venv venv

# 仮想環境を有効化
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 依存パッケージをインストール
pip install -r requirements.txt
```

### 3. アプリケーションの起動

```bash
python app.py
```

ブラウザで `http://localhost:5000` にアクセスしてください。

## 使い方

### タスクの追加
1. トップページの「新しいタスクを追加」フォームにタスク名を入力
2. 必要に応じて詳細を入力
3. 「タスクを追加」ボタンをクリック

### タスクの管理
- **完了/未完了の切り替え**: チェックボックスアイコンをクリック
- **編集**: 鉛筆アイコンをクリックして編集モーダルを開く
- **削除**: ゴミ箱アイコンをクリック（確認ダイアログが表示されます）

## API エンドポイント

### 全タスクを取得
```
GET /api/tasks
```

レスポンス例:
```json
[
  {
    "id": 1,
    "title": "タスク1",
    "description": "タスクの詳細",
    "completed": false,
    "created_at": "2025-10-21T10:30:00",
    "updated_at": "2025-10-21T10:30:00"
  }
]
```

### 特定のタスクを取得
```
GET /api/tasks/<task_id>
```

## プロジェクト構成

```
cloud-flask/
├── app.py              # メインアプリケーション
├── models.py           # データベースモデル
├── requirements.txt    # Python依存パッケージ
├── tasks.db           # SQLiteデータベース（自動生成）
├── templates/         # HTMLテンプレート
│   ├── base.html     # ベーステンプレート
│   └── index.html    # メインページ
└── static/           # 静的ファイル
    └── style.css     # カスタムCSS
```

## ライセンス

MIT License

## 開発者

Created with Flask and Bootstrap
