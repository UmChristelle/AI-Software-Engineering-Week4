from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
USERS = {
    "valid_user": "valid_pass",
    "admin": "admin123"
}

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    message = ""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username in USERS and USERS[username] == password:
            return f"<h2>Welcome, {username}!</h2><a id='logout' href='/login'>Logout</a>"
        else:
            message = "Invalid credentials"
    return f"""
    <html>
    <head><title>Login Page</title></head>
    <body>
        <h2>Login</h2>
        <form method="post">
            <label>Username: <input type="text" name="username"></label><br><br>
            <label>Password: <input type="password" name="password"></label><br><br>
            <button type="submit">Login</button>
        </form>
        <p class='error'>{message}</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
