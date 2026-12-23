
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
books = []


@app.route("/", methods=["GET", "POST"])
def home():

    # Add new book
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()

        if title and author:
            books.append({
                "id": len(books) + 1,
                "title": title,
                "author": author,
                "status": "Available"
            })

        return redirect("/")

    # Search book
    search = request.args.get("search", "").strip()
    filtered_books = []

    for book in books:
        if search.lower() in book["title"].lower():
            filtered_books.append(book)

    # Book count dashboard
    total = len(books)
    available = 0
    issued = 0

    for book in books:
        if book["status"] == "Available":
            available += 1
        else:
            issued += 1

    # Website design
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Library Book Tracker</title>

        <meta name="viewport"
              content="width=device-width, initial-scale=1">

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #e0e7ff, #fce7f3);
                margin: 0;
                min-height: 100vh;
                color: #1e293b;
            }

            header {
                background: linear-gradient(120deg, #4338ca, #9333ea);
                color: white;
                text-align: center;
                padding: 35px 20px;
            }

            header h1 {
                margin: 0;
                font-size: 34px;
            }

            .container {
                width: 90%;
                max-width: 1000px;
                margin: 30px auto;
            }

            .dashboard {
                display: flex;
                gap: 15px;
                margin-bottom: 25px;
                flex-wrap: wrap;
            }

            .count-card {
                flex: 1;
                min-width: 150px;
                padding: 25px;
                color: white;
                border-radius: 15px;
                box-shadow: 0 5px 15px #00000015;
            }

            .count-card h1 {
                margin: 12px 0 0;
                font-size: 38px;
            }

            .total-card {
                background: #4f46e5;
            }

            .available-card {
                background: #059669;
            }

            .issued-card {
                background: #ea580c;
            }

            .card {
                background: white;
                padding: 25px;
                margin-bottom: 25px;
                border-radius: 15px;
                box-shadow: 0 5px 20px #00000015;
            }

            h2 {
                color: #4338ca;
                margin-top: 0;
            }

            input {
                padding: 12px;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                margin: 5px;
                font-size: 15px;
                max-width: 100%;
            }

            input:focus {
                outline: 2px solid #818cf8;
            }

            button, .show-all {
                background: #4f46e5;
                color: white;
                border: none;
                padding: 12px 20px;
                border-radius: 8px;
                cursor: pointer;
                text-decoration: none;
                display: inline-block;
                margin: 4px;
            }

            button:hover, .show-all:hover {
                opacity: 0.85;
            }

            .table-wrapper {
                overflow-x: auto;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                margin-top: 20px;
            }

            th {
                background: #4338ca;
                color: white;
                padding: 15px;
                text-align: left;
            }

            td {
                padding: 15px;
                border-bottom: 1px solid #e2e8f0;
            }

            tr:nth-child(even) {
                background: #f5f3ff;
            }

            .available {
                background: #dcfce7;
                color: #166534;
                padding: 7px 12px;
                border-radius: 20px;
            }

            .issued {
                background: #ffedd5;
                color: #9a3412;
                padding: 7px 12px;
                border-radius: 20px;
            }

            .issue-btn {
                background: #059669;
            }

            .return-btn {
                background: #ea580c;
            }

            footer {
                text-align: center;
                padding: 20px;
                color: #64748b;
            }
        </style>
    </head>

    <body>

        <header>
            <h1>📚 Library Book Tracker</h1>
            <p>Manage your library in one place</p>
        </header>

        <div class="container">

            <!-- Dashboard -->

            <div class="dashboard">

                <div class="count-card total-card">
                    📚 Total Books
                    <h1>{{ total }}</h1>
                </div>

                <div class="count-card available-card">
                    ✅ Available Books
                    <h1>{{ available }}</h1>
                </div>

                <div class="count-card issued-card">
                    📖 Issued Books
                    <h1>{{ issued }}</h1>
                </div>

            </div>

            <!-- Add Book -->

            <div class="card">

                <h2>➕ Add New Book</h2>

                <form method="POST" action="/">

                    <input name="title"
                           placeholder="Book Title"
                           required>

                    <input name="author"
                           placeholder="Author Name"
                           required>

                    <button type="submit">
                        Add Book
                    </button>

                </form>

            </div>

            <!-- Search and Display Books -->

            <div class="card">

                <h2>📖 Library Collection</h2>

                <form method="GET" action="/">

                    <input name="search"
                           placeholder="Search Book"
                           value="{{ search }}">

                    <button type="submit">
                        Search
                    </button>

                    <a href="/" class="show-all">
                        Show All
                    </a>

                </form>

                <div class="table-wrapper">

                    <table>

                        <tr>
                            <th>ID</th>
                            <th>Title</th>
                            <th>Author</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>

                        {% for book in books %}

                        <tr>

                            <td>{{ book.id }}</td>

                            <td>{{ book.title }}</td>

                            <td>{{ book.author }}</td>

                            <td>

                                {% if book.status == "Available" %}

                                <span class="available">
                                    Available
                                </span>

                                {% else %}

                                <span class="issued">
                                    Issued
                                </span>

                                {% endif %}

                            </td>

                            <td>

                                {% if book.status == "Available" %}

                                <form method="POST"
                                      action="/issue/{{ book.id }}">

                                    <button class="issue-btn">
                                        Issue
                                    </button>

                                </form>

                                {% else %}

                                <form method="POST"
                                      action="/return/{{ book.id }}">

                                    <button class="return-btn">
                                        Return
                                    </button>

                                </form>

                                {% endif %}

                            </td>

                        </tr>

                        {% else %}

                        <tr>
                            <td colspan="5"
                                style="text-align:center;">
                                No books found
                            </td>
                        </tr>

                        {% endfor %}

                    </table>

                </div>

            </div>

        </div>

        <footer>
            Library Management System | Flask & Docker
        </footer>

    </body>
    </html>

    """,
    books=filtered_books,
    search=search,
    total=total,
    available=available,
    issued=issued)


# Issue book

@app.route("/issue/<int:id>", methods=["POST"])
def issue(id):

    for book in books:
        if book["id"] == id and book["status"] == "Available":
            book["status"] = "Issued"
            break

    return redirect("/")


# Return book

@app.route("/return/<int:id>", methods=["POST"])
def return_book(id):

    for book in books:
        if book["id"] == id and book["status"] == "Issued":
            book["status"] = "Available"
            break

    return redirect("/")


# Run application

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
