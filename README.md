# Digital Library Flask App

A simple Flask web application for managing a digital library. Users can add, search, sort, and delete books and authors.

## Features

- Add authors and books to the library.
- Search books by title or author.
- Sort books by title or author.
- Delete books and optionally their authors.
- Display book covers using the OpenLibrary API.

## Setup

1. Clone the repository.
2. Install dependencies:
pip install flask flask-sqlalchemy
3. Create a `data` directory in the project root.
4. Run the app:
python app.py
5. Visit `http://localhost:5000` in your browser.

## Usage

- **Add Author:** Go to `/add_author` and fill out the form.
- **Add Book:** Go to `/add_book` and fill out the form.
- **Home Page:** View, search, and sort books on the home page.
- **Delete Book:** Click the "Delete Book" button on the home page.

## Contributing

Feel free to fork and submit pull requests for improvements.

## License

MIT
