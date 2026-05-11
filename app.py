from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import matplotlib.pyplot as plt
import io, base64, random
from textblob import TextBlob
import os

app = Flask(__name__)
app.secret_key = "supersecret"

# ---------- Helper Functions ----------
def get_db_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

def generate_timetable(strong, weak):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    slots = ["10–11 AM", "11–12 AM", "12–1 PM", "3–4 PM"]
    timetable = []
    for day in days:
        sessions = []
        for i, slot in enumerate(slots):
            subject = weak if i < 2 else strong
            sessions.append((slot, subject))
        timetable.append((day, sessions))
    return timetable

def generate_chart(marks):
    subjects = ["Subject1", "Subject2", "Subject3"]
    plt.figure(figsize=(4, 3))
    plt.bar(subjects, marks, color=['#0984e3', '#6c5ce7', '#00cec9'])
    plt.title("Marks Performance")
    plt.ylabel("Marks")
    plt.ylim(0, 100)

    img = io.BytesIO()
    plt.tight_layout()
    plt.savefig(img, format='png')
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode()

def predict_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"

def analyze_feedback(feedback_text):
    blob = TextBlob(feedback_text)
    score = blob.sentiment.polarity
    if score > 0.2:
        return "😊 Positive"
    elif score < -0.2:
        return "😞 Negative"
    else:
        return "😐 Neutral"

# ---------- Routes ----------
@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password)).fetchone()
        conn.close()
        if user:
            session['username'] = username
            return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']
    if request.method == 'POST':
        sub1 = int(request.form['subject1'])
        sub2 = int(request.form['subject2'])
        sub3 = int(request.form['subject3'])
        study_hours = float(request.form['study_hours'])

        marks = [sub1, sub2, sub3]
        avg = sum(marks)/3
        grade = predict_grade(avg)
        strong = f"Subject{marks.index(max(marks))+1}"
        weak = f"Subject{marks.index(min(marks))+1}"
        suggestion = f"Focus more on {weak}. You're strong in {strong}."
        performance = "Excellent" if avg > 80 else "Average" if avg > 60 else "Needs Improvement"
        future_prediction = "You are on track for great results ahead!" if avg > 70 else "Work harder for upcoming exams!"

        timetable = generate_timetable(strong, weak)
        chart = generate_chart(marks)

        conn = get_db_connection()
        conn.execute("""INSERT INTO students 
                     (username, subject1, subject2, subject3, study_hours, final_grade, strong_subject, weak_subject, performance, suggestion, future_prediction)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                     (username, sub1, sub2, sub3, study_hours, grade, strong, weak, performance, suggestion, future_prediction))
        conn.commit()

        all_records = conn.execute("SELECT * FROM students WHERE username=?", (username,)).fetchall()
        conn.close()

        return render_template("result.html",
                               record={'performance': performance, 'suggestion': suggestion, 'future_prediction': future_prediction},
                               timetable=timetable,
                               image_data=chart,
                               all_records=all_records)

    return render_template("dashboard.html", username=username)

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']
    sentiment = None
    if request.method == 'POST':
        text = request.form['feedback']
        sentiment = analyze_feedback(text)
        conn = get_db_connection()
        conn.execute("INSERT INTO feedback (username, feedback_text, sentiment) VALUES (?, ?, ?)", (username, text, sentiment))
        conn.commit()
        conn.close()
        return render_template('feedback_result.html', sentiment=sentiment)

    return render_template('feedback.html', username=username)

@app.route('/records')
def records():
    if 'username' not in session:
        return redirect(url_for('login'))
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM students WHERE username=?", (session['username'],)).fetchall()
    conn.close()
    return render_template('view_records.html', rows=rows)

if __name__ == "__main__":
    app.run(debug=True)
