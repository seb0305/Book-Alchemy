# Digital Library Flask App
**Full-Stack Flask Web Application for Managing Books & Authors with Search, Sort & OpenLibrary Covers**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0%2B-blueviolet)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3.40%2B-brightgreen)](https://www.sqlite.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%2B-orange)](https://www.sqlalchemy.org/)
[![HTML](https://img.shields.io/badge/HTML5-CSS3-yellow)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3%2B-purple)](https://getbootstrap.com/)

## 🎯 Features

| Feature | Description |
|---------|-------------|
| **Author Management** | Add authors with name, birth/death dates  |
| **Book Catalog** | Add books by ISBN, title, year + assign authors  |
| **Smart Search** | Query books by title OR author name  |
| **Sorting Options** | Sort by title or author alphabetically  |
| **Book Deletion** | Delete books + auto-remove orphan authors  |
| **Book Covers** | Dynamic covers via OpenLibrary API  |
| **Flash Messages** | Success/error feedback on actions  |

## 🏗️ Tech Stack

**Backend:** Flask + Flask-SQLAlchemy + SQLite  
**Frontend:** HTML Templates + Bootstrap CSS + Jinja2  
**Database:** SQLite (`data/library.sqlite`) with Author/Book models 
**External:** OpenLibrary API for ISBN covers  
**Deployment:** Ready for Render/Heroku/PythonAnywhere

## 🚀 Quick Start

```bash
# Clone & install
git clone <your-repo-url>
cd digital-library
pip install flask flask-sqlalchemy

# Create data dir
mkdir data

# Run
python app.py
# Visit http://localhost:5000
```

## 🎮 How to Use
1. Add Authors

    /add_author → Name + Birth/Death dates → Submit

2. Add Books

    /add_book → ISBN + Title + Year + Select Author → Submit

3. Browse & Manage

    Home (/) → Search "Tolkien" → Sort by author → Delete books

Example Workflow:
Add J.R.R. Tolkien (1957-) → Add "The Hobbit" (ISBN: 9780547928227) → Search "Hobbit" → View cover!

## 🧠 Core Mechanics
- Models: Author (name, dates) → Book (isbn, title, year, author_id)

- Queries: Book.query.join(Author).filter(...) for search/sort

- Deletion: Remove book → Check author.books → Delete orphan

- Covers: https://covers.openlibrary.org/b/isbn/{isbn}-M.jpg

## 📊 Database Schema
```text
erDiagram
    Author {
        int id PK
        string name
        date birthdate
        date dateofdeath
    }
    Book {
        int id PK
        string isbn UK
        string title
        int publicationyear
        int author_id FK
    }
    Author ||--o{ Book : "has"
```

## 📝 Development
```bash
# Debug mode (auto-reload)
export FLASK_ENV=development
flask run

# Create/migrate DB
flask shell
>>> from data_models import db; db.create_all()

# Test routes
curl http://localhost:5000/?q=hobbit
```

## 🙌 Contributing
- Fork & clone

- Add features (e.g., edit forms, genres)

- Test add/search/delete cycle

- Submit PR!

## 📄 License
MIT - Free for educational use!
