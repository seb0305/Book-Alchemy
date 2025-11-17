from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os
from data_models import db, Author, Book
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'aber5ifoi3emfkw2euwe'
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(basedir, 'data/library.sqlite')}"
db.init_app(app)

# Create the tables (run once, then comment out)
#with app.app_context():
    #db.create_all()

@app.route('/')
def home():
    """
    Home page route.

    Displays all books, allows searching by title or author, and sorting by title or author.
    """
    query = request.args.get('q', '')
    sort = request.args.get('sort', 'title')
    if query:
        books = Book.query.join(Author).filter(
            Book.title.ilike(f'%{query}%') | Author.name.ilike(f'%{query}%')
        )
    else:
        books = Book.query.join(Author)
    if sort == 'author':
        books = books.order_by(Author.name)
    else:
        books = books.order_by(Book.title)

    books = books.all()
    return render_template('home.html', books=books, query=query)

@app.route('/add_author', methods=['GET', 'POST'])
def add_author():
    """
    Add author route.

    Renders a form to add a new author and saves the author to the database.
    """
    if request.method == 'POST':
        name = request.form['name']
        birth_date_str = request.form['birth_date']
        date_of_death_str = request.form['date_of_death']
        # Convert string to date object
        birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d').date() if birth_date_str else None
        date_of_death = datetime.strptime(date_of_death_str, '%Y-%m-%d').date() if date_of_death_str else None
        author = Author(name=name, birth_date=birth_date, date_of_death=date_of_death)
        db.session.add(author)
        db.session.commit()
        flash('Author added successfully!', 'success')
        return redirect(url_for('add_author'))
    return render_template('add_author.html')

@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    """
    Add book route.

    Renders a form to add a new book and saves the book to the database.
    """
    if request.method == 'POST':
        isbn = request.form['isbn']
        title = request.form['title']
        publication_year = request.form['publication_year']
        author_id = request.form['author_id']
        book = Book(isbn=isbn, title=title, publication_year=publication_year, author_id=author_id)
        db.session.add(book)
        db.session.commit()
        flash('Book added successfully!', 'success')
        return redirect(url_for('add_book'))
    authors = Author.query.all()
    return render_template('add_book.html', authors=authors)

@app.route('/book/<int:book_id>/delete', methods=['POST'])
def delete_book(book_id):
    """
    Delete book route.

    Deletes a book from the database and optionally deletes its author if they have no other books.
    """
    book = Book.query.get_or_404(book_id)
    author = book.author
    db.session.delete(book)
    db.session.commit()

    # Optionally delete the author if they have no other books
    if not author.books:
        db.session.delete(author)
        db.session.commit()

    flash('Book deleted successfully!', 'success')
    return redirect(url_for('home'))



if __name__ == '__main__':
    app.run(debug=True)