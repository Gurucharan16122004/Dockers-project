from flask import Flask, request, redirect
import pymysql

app = Flask(__name__)

# RDS MySQL connection
db = pymysql.connect(
    host="database-1.cl4m88m8mdp0.us-west-1.rds.amazonaws.com",
    user="admin",
    password="admin-123",
    database="userdb"
)

# Home page
@app.route("/")
def home():
    return """
    <h2>User Registration</h2>
    <form method="POST" action="/register">
        Name: <input type="text" name="name" required><br><br>
        Email: <input type="email" name="email" required><br><br>
        Password: <input type="password" name="password" required><br><br>
        <input type="submit" value="Register">
    </form>
    <br>
    <a href="/users">View Users</a>
    """

# Register user
@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]

    cursor = db.cursor()
    sql = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, email, password))
    db.commit()

    return redirect("/users")

# View users
@app.route("/users")
def users():
    cursor = db.cursor()
    cursor.execute("SELECT id, name, email FROM users")
    data = cursor.fetchall()

    output = """
    <h2>Users List</h2>
    <table border="1">
        <tr><th>ID</th><th>Name</th><th>Email</th></tr>
    """

    for row in data:
        output += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td></tr"
