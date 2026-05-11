import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Sample training data (for demonstration)
data = {
    'subject1': [70, 85, 60, 90, 50, 88, 77, 69],
    'subject2': [80, 75, 65, 95, 55, 82, 70, 72],
    'subject3': [78, 60, 58, 92, 52, 85, 73, 68],
    'study_hours': [2, 4, 1.5, 5, 1, 4.5, 3, 2.5],
    'final_score': [75, 82, 62, 94, 53, 88, 73, 70]
}

df = pd.DataFrame(data)

# Train model
X = df[['subject1', 'subject2', 'subject3', 'study_hours']]
y = df['final_score']

model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, 'student_model.pkl')

print("✅ Model trained and saved successfully!")
