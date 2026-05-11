# Student Performance Analytics & Prediction System 📊

A web-based student performance dashboard built with Flask and SQLite that predicts grades, identifies strong/weak subjects, generates personalized study timetables, and analyzes feedback sentiment using NLP.

---

## Features

| Feature | Description |
|---|---|
| 📈 Grade Prediction | Predicts grade (A+/A/B/C/D) based on subject marks and study hours |
| 💪 Strong/Weak Subject Detection | Automatically identifies best and worst performing subjects |
| 🗓️ Auto Study Timetable | Generates a personalized weekly timetable prioritizing weak subjects |
| 📊 Performance Chart | Visual bar chart of subject-wise marks using Matplotlib |
| 💬 Sentiment Analysis | Analyzes student feedback using TextBlob NLP (Positive/Negative/Neutral) |
| 📁 Records History | Stores and displays all past performance entries per student |
| 🔐 User Auth | Register/login system with Flask session management |

---

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite (`students.db`)
- **ML / Prediction:** Custom grade prediction logic, Scikit-learn (`student_model.pkl`)
- **NLP:** TextBlob (sentiment analysis on student feedback)
- **Data Visualization:** Matplotlib (base64-encoded charts rendered in browser)
- **Frontend:** HTML5, CSS3
- **Model Training:** `train_model.py` (separate training script)

---

## Project Structure

```
student-performance-analytics/
├── app.py               # Main Flask app — all routes and logic
├── db_setup.py          # Database initialization script
├── train_model.py       # ML model training script
├── student_model.pkl    # Trained Scikit-learn model
├── requirement.txt      # Python dependencies
├── students.db          # SQLite database
├── static/              # CSS and static assets
└── templates/
    ├── login.html           # Login page
    ├── signup.html          # Registration page
    ├── dashboard.html       # Input form for marks
    ├── result.html          # Results, chart, timetable
    ├── feedback.html        # Feedback input
    ├── feedback_result.html # Sentiment result
    └── view_records.html    # Past performance records
```

---

## How It Works

### Performance Analysis Flow

```
Student enters marks (Subject 1, 2, 3) + Study Hours
        ↓
Average calculated → Grade predicted (A+/A/B/C/D)
        ↓
Strong subject (highest marks) identified
Weak subject (lowest marks) identified
        ↓
Personalized weekly timetable generated
(2 slots/day for weak subject, 2 for strong)
        ↓
Bar chart generated via Matplotlib
        ↓
All data saved to SQLite database
```

### Grade Bands

| Average Marks | Grade |
|---|---|
| 90+ | A+ |
| 80–89 | A |
| 70–79 | B |
| 60–69 | C |
| Below 60 | D |

### Sentiment Analysis

Student feedback is analyzed using TextBlob:
- Score > 0.2 → 😊 Positive
- Score < -0.2 → 😞 Negative
- In between → 😐 Neutral

---

## Getting Started

### Requirements

```
Python 3.x
Flask
Matplotlib
TextBlob
Scikit-learn
```

### Installation

```bash
git clone https://github.com/anshimishra417/student-performance-analytics.git
cd student-performance-analytics
pip install -r requirement.txt
```

### Setup Database

```bash
python db_setup.py
```

### Train the Model (optional)

```bash
python train_model.py
```

### Run the App

```bash
python app.py
```

Then open `http://localhost:5000` in your browser.

---

## Usage

1. Register a new account or login
2. Enter your marks for 3 subjects and daily study hours
3. View your predicted grade, strong/weak subjects, and performance chart
4. Get your personalized weekly study timetable
5. Submit feedback — get instant sentiment analysis
6. View all past records under the Records section

---

## Future Improvements

- [ ] Add more subjects (currently limited to 3)
- [ ] Use actual ML model prediction for grade (currently rule-based)
- [ ] Add attendance tracking
- [ ] Deploy on Render or Railway for public access
- [ ] Add visual trend graph across multiple attempts

---

## Author

**Anshi Mishra**
B.Tech Computer Science — Graphic Era Hill University
[LinkedIn](https://www.linkedin.com/in/anshi-mishra-0718682b5/) • [GitHub](https://github.com/anshimishra417)

---

## License

MIT License — free to use, modify, and build upon.
