from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

books = []

@app.route("/", methods=["GET", "POST"])
def home():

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

    return render_template_string("""
    <html>
    <head>
        <title>Library Book Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Library Book Tracker</h1>

        <form method="POST">
            <input name="title"
                   placeholder="Book Title" required>

            <input name="author"
                   placeholder="Author Name" required>

            <button type="submit">Add Book</button>
        </form>

        <h2>Library Books</h2>

        <table border="1" cellpadding="10">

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
                <td>{{ book.status }}</td>
                <td>
                    {% if book.status == "Available" %}
                    <form method="POST"
                          action="/issue/{{ book.id }}">
                        <button>Issue</button>
                    </form>
                    {% else %}
                    <form method="POST"
                          action="/return/{{ book.id }}">
                        <button>Return</button>
                    </form>
                    {% endif %}
                </td>
            </tr>
            {% endfor %}

        </table>
    </body>
    </html>
    """, books=books)


@app.route("/issue/<int:id>", methods=["POST"])
def issue(id):

    for book in books:
        if book["id"] == id and book["status"] == "Available":
            book["status"] = "Issued"
            break

    return redirect("/")


@app.route("/return/<int:id>", methods=["POST"])
def return_book(id):

    for book in books:
        if book["id"] == id and book["status"] == "Issued":
            book["status"] = "Available"
            break

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)