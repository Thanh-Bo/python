from flask import Flask, render_template, redirect, url_for, request, flash



app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session security

def get_books_by_category(category_name):
    # Sample data for books in each category
    all_books = {
        'Psychology': [
            {'title': 'Thinking, Fast and Slow', 'author': 'Daniel Kahneman', 'price': 15, 'image': 'images/thinking-fast-and-slow.jpg'},
            {'title': 'The Power of Habit', 'author': 'Charles Duhigg', 'price': 12, 'image': 'images/power-of-habit.jpg'},
            {'title': 'Mindset: The New Psychology of Success', 'author': 'Carol S. Dweck', 'price': 18, 'image': 'images/mindset.jpg'},
        ],
        'Money': [
            {'title': 'Rich Dad Poor Dad', 'author': 'Robert T. Kiyosaki', 'price': 10, 'image': 'images/rich-dad-poor-dad.png'},
            {'title': 'The Psychology of Money', 'author': 'Morgan Housel', 'price': 30, 'image': 'images/money.jpg'},
        ],
        # Add other categories and books
    }
    return all_books.get(category_name, [])


@app.route('/')

def index():
    return render_template('index.html')

@app.route('/category/<category_name>')

def category(category_name):
    books = get_books_by_category(category_name)
    return render_template('category.html', category_name=category_name, books=books)


if __name__ == '__main__':
    app.run(debug=True)