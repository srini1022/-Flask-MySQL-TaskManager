from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Todo

app = Flask(__name__, template_folder='temp')

# MySQL connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@localhost/newtodo'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key_here'

# Initialize database & login manager
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------------------- Authentication Routes ----------------------

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Check if username already exists
        if User.query.filter_by(username=username).first():
            return "Username already exists. Please choose another."
        
        hashed_pw = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(username=username, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('index'))
        return "Invalid username or password"

    return render_template('login.html')


@app.route('/delete_account', methods=['POST'])
@login_required
def delete_account():
    user = current_user

    # Delete user (todos will delete automatically because of cascade)
    db.session.delete(user)
    db.session.commit()

    logout_user()
    return redirect(url_for('register'))


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


# ---------------------- Todo Routes ----------------------

@app.route('/')
@login_required
def index():
    todo_list = Todo.query.filter_by(user_id=current_user.id).all()
    return render_template('base.html', todo_list=todo_list)


@app.route("/add", methods=["POST"])
@login_required
def add():
    title = request.form.get('title')
    if not title.strip():
        return redirect(url_for("index"))
    new_todo = Todo(title=title, complete=False, user_id=current_user.id)
    db.session.add(new_todo)
    db.session.commit()
    return redirect(url_for("index"))


@app.route("/update/<int:todo_id>")
@login_required
def update(todo_id):
    todo = Todo.query.filter_by(id=todo_id, user_id=current_user.id).first_or_404()
    todo.complete = not todo.complete
    db.session.commit()
    return redirect(url_for("index"))


@app.route("/delete/<int:todo_id>")
@login_required
def delete(todo_id):
    todo = Todo.query.filter_by(id=todo_id, user_id=current_user.id).first_or_404()
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for("index"))


# ---------------------- DB Setup ----------------------

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # Reset auto-increment if table is empty
        if not Todo.query.first():
            db.session.execute(text("ALTER TABLE todo AUTO_INCREMENT = 1;"))
            db.session.commit()

    app.run(debug=True)
