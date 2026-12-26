
🎓 Secure Student Management Portal (Flask & SQLite)

A full-stack web application built using Python Flask and SQLite to manage student records securely. This project demonstrates complete CRUD (Create, Read, Update, Delete) functionality along with essential web security implementations.

✨ Key Features

• Admin Authentication: Secure login and logout system using Flask sessions (session & secret_key).
• Full CRUD Operations: Add new students, view all registered students, edit existing records, and safely delete entries.
• Database Integration: Lightweight and fast local database storage using SQLite3.
• Responsive & Clean UI: Simple, user-friendly interface built with HTML5 and CSS3.

🛡️ Security Vulnerabilities Identified & Fixed

During development, common web vulnerabilities were identified and mitigated:
1. Broken Access Control Fix: Protected all dashboard and record routes behind session-based authentication so unauthorized users cannot view or modify data.
2. Debug Mode Disabled: Set debug=False to prevent Werkzeug interactive console exposure in production.
3. SQL Injection Prevention: Used parameterized SQL queries (?) across all database operations (INSERT, UPDATE, DELETE) to neutralize SQL injection risks.
4. Server-Side Input Validation: Added backend validation using .strip() and empty-field checks to prevent malformed data entry.
5. Safe Deletion via POST: Implemented record deletion using POST requests instead of GET links to prevent accidental or unauthorized URL-based deletions.

🛠️ Tech Stack

• Backend: Python 3, Flask
• Database: SQLite3
• Frontend: HTML5, CSS3, Jinja2 Templates

🚀 How to Run Locally

1. Clone the repository:bash
git clone https://github.com/mhafeez9852-ship-it/Student-Portal-Flask-Lab-Project---Security-Vulnerabilities-.git
cd Student-Portal-Flask-Lab-Project---Security-Vulnerabilities-
Use code with caution.
2. Install Flask:bash
pip install flask
Use code with caution.
3. Run the application:bash
python app.py
Use code with caution.
4. Open in Browser:
Go to http://127.0.0.1:5000 and log in using the default test credentials:
	• Username: admin
	• Password: admin123
