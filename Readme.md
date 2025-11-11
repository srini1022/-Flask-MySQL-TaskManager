# 🧠 Flask-MySQL Task Manager  

A full-stack **Flask web application** with **MySQL database integration** that allows users to securely register, log in, and manage their personal to-do tasks. Each user maintains a private task list, demonstrating strong skills in **Flask**, **SQLAlchemy**, **authentication**, and **database design**.

---

## 🚀 Features
- 🔐 User Registration & Login (Flask-Login)
- 🧾 Add, Update, Delete personal tasks
- 🧱 MySQL database using SQLAlchemy ORM
- 🧮 Password hashing with Werkzeug for secure authentication
- 🧹 Cascade delete — removes a user’s todos automatically
- 🧠 Clean Flask architecture with modular models and routes

---

## 🧰 Tech Stack
| Layer | Technology |
|-------|-------------|
| Backend | Flask (Python) |
| Database | MySQL |
| ORM | SQLAlchemy |
| Authentication | Flask-Login |
| Frontend | HTML + Jinja Templates |

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/srini1022/Flask-MySQL-TaskManager.git
cd Flask-MySQL-TaskManager
2️⃣ Create a Virtual Environment
bash
Copy code
python -m venv venv
# Activate
source venv/bin/activate       # macOS / Linux
venv\Scripts\activate          # Windows
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Configure the Database
Create a new MySQL database (for example newtodo):

sql
Copy code
CREATE DATABASE newtodo;
Import the provided schema:

bash
Copy code
mysql -u root -p newtodo < todo.sql
Update the DB URI in app.py if needed:

python
Copy code
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@localhost/newtodo'
5️⃣ Run the App
bash
Copy code
python app.py
Open your browser and go to 👉 http://127.0.0.1:5000

📁 Project Structure
pgsql
Copy code
📂 Flask-MySQL-TaskManager
├── app.py              # Main Flask application
├── models.py           # Database models (User, Todo)
├── requirements.txt    # Python dependencies
├── todo.sql            # MySQL schema file
├── temp/               # HTML templates (login, register, base)
└── README.md
🧠 Learning Outcomes
Flask app architecture and route handling

Integrating MySQL with SQLAlchemy ORM

Implementing secure login & session management

Designing and normalizing relational schemas

Managing CRUD operations with user-specific data

👤 Author
Srinidhi M D
💼 Aspiring Full-Stack Developer | Passionate about Python, Flask, and Data-Driven Applications