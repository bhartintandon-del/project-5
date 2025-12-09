from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Sample data for a simple blog/portfolio website
posts = [
    {
        'id': 1,
        'title': 'Welcome to My Website',
        'author': 'John Doe',
        'date': '2025-12-09',
        'content': 'This is my first blog post. Welcome to my simple Flask website!'
    },
    {
        'id': 2,
        'title': 'Getting Started with Flask',
        'author': 'John Doe',
        'date': '2025-12-08',
        'content': 'Flask is a lightweight and flexible web framework for Python. It makes it easy to build web applications.'
    },
    {
        'id': 3,
        'title': 'Web Development Tips',
        'author': 'John Doe',
        'date': '2025-12-07',
        'content': 'Here are some useful tips for web development: keep your code organized, test thoroughly, and always optimize for performance.'
    }
]

@app.route('/')
def home():
    """Home page with all blog posts"""
    return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def post(post_id):
    """Display a single blog post"""
    post = next((p for p in posts if p['id'] == post_id), None)
    if post:
        return render_template('post.html', post=post)
    return render_template('404.html'), 404

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/api/posts')
def api_posts():
    """API endpoint to get all posts"""
    return jsonify(posts)

@app.route('/api/posts/<int:post_id>')
def api_post(post_id):
    """API endpoint to get a single post"""
    post = next((p for p in posts if p['id'] == post_id), None)
    if post:
        return jsonify(post)
    return jsonify({'error': 'Post not found'}), 404

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page"""
    if request.method == 'POST':
        data = request.form
        # In a real app, you'd save this to a database
        print(f"Message from {data.get('name')}: {data.get('message')}")
        return render_template('contact.html', success=True)
    return render_template('contact.html')

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
