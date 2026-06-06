import os
import pandas as pd
import numpy as np

def generate_mock_portfolio_data():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.normpath(os.path.join(current_dir, "..", "data"))
    os.makedirs(data_dir, exist_ok=True)
    
    np.random.seed(42)
    
    # 1. Project 2: Student Performance Dataset
    n_students = 500
    attendance = np.random.uniform(60, 100, n_students)
    
    grades = attendance * 0.8 + np.random.normal(15, 7, n_students)
    grades = np.clip(grades, 0, 100)
    
    student_df = pd.DataFrame({
        'Student_ID': [f"STU{i:04d}" for i in range(1, n_students + 1)],
        'Attendance_Rate': np.round(attendance, 2),
        'Final_Exam_Score': np.round(grades, 2),
        'Study_Hours_Per_Week': np.round(np.random.gamma(shape=5, scale=2, size=n_students), 1),
        'Passed': np.where(grades >= 40, 'Yes', 'No')
    })
    student_df.to_csv(os.path.join(data_dir, "student_performance.csv"), index=False)

    # 2. Project 3: Meteorological Weather Dataset
    dates = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")
    n_days = len(dates)
    
    temp = 25 + 12 * np.sin(2 * np.pi * (dates.dayofyear - 120) / 365) + np.random.normal(0, 3, n_days)
    rainfall = np.random.exponential(scale=3, size=n_days)
    rainfall[np.random.choice(n_days, size=int(n_days*0.6), replace=False)] = 0 # 60% dry days
    
    weather_df = pd.DataFrame({
        'Date': dates,
        'Temperature_C': np.round(temp, 1),
        'Rainfall_mm': np.round(rainfall, 1),
        'Humidity_Pct': np.clip(np.random.normal(65, 15, n_days), 20, 100).astype(int),
        'Wind_Speed_kmh': np.round(np.random.lognormal(mean=2.3, sigma=0.4, size=n_days), 1)
    })
    weather_df.to_csv(os.path.join(data_dir, "weather_data.csv"), index=False)

    
    n_patients = 600
    age = np.random.randint(18, 90, n_patients)
    stay_days = np.random.poisson(lam=4, size=n_patients) + 1
    
    healthcare_df = pd.DataFrame({
        'Patient_ID': [f"PAT{i:04d}" for i in range(1, n_patients + 1)],
        'Age': age,
        'Admission_Type': np.random.choice(['Emergency', 'Elective', 'Urgent'], size=n_patients, p=[0.4, 0.4, 0.2]),
        'Length_of_Stay_Days': stay_days,
        'Treatment_Cost_USD': np.round((stay_days * 1200) + np.random.normal(500, 200, n_patients), 2),
        'Recovery_Rating': np.random.choice([1, 2, 3, 4, 5], size=n_patients, p=[0.05, 0.1, 0.25, 0.4, 0.2])
    })
    healthcare_df.to_csv(os.path.join(data_dir, "healthcare_trends.csv"), index=False)
    
    print(f"📦 Successfully generated missing data profiles directly to: /{os.path.basename(data_dir)}/")

if __name__ == "__main__":
    generate_mock_portfolio_data()