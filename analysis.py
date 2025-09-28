# analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===== Step 1: Load CSV =====
data = pd.read_csv("participants.csv")
print("First 5 rows of data:")
print(data.head())

# Check columns
print("\nColumns in CSV:")
print(data.columns)

# ===== Step 2: Attendance Analysis =====
# Year-wise total attendance
attendance_year = data.groupby('Year')['Attendance'].sum()
print("\nTotal Attendance by Year:")
print(attendance_year)

plt.figure(figsize=(6,4))
attendance_year.plot(kind='bar', color='skyblue')
plt.title('Total Attendance by Year')
plt.xlabel('Year')
plt.ylabel('Number of Participants Present')
plt.tight_layout()
plt.savefig("attendance_by_year.png")
plt.show()

# Department-wise total attendance
attendance_dept = data.groupby('Department')['Attendance'].sum()
print("\nTotal Attendance by Department:")
print(attendance_dept)

plt.figure(figsize=(6,6))
attendance_dept.plot(kind='pie', autopct='%1.1f%%', colors=['#ff9999','#66b3ff','#99ff99'])
plt.title('Attendance by Department')
plt.ylabel('')
plt.tight_layout()
plt.savefig("attendance_by_department.png")
plt.show()

# ===== Step 3: Feedback Analysis =====
# Department-wise average feedback
avg_feedback_dept = data.groupby('Department')['FeedbackScore'].mean()
print("\nAverage Feedback per Department:")
print(avg_feedback_dept)

plt.figure(figsize=(6,4))
avg_feedback_dept.plot(kind='barh', color='orange')
plt.title('Average Feedback per Department')
plt.xlabel('Average Feedback Score')
plt.ylabel('Department')
plt.tight_layout()
plt.savefig("feedback_per_department.png")
plt.show()

# Section-wise average feedback
avg_feedback_section = data.groupby('Section')['Feedback_Score'].mean()
print("\nAverage Feedback per Section/Event:")
print(avg_feedback_section)

plt.figure(figsize=(6,4))
avg_feedback_section.plot(kind='bar', color='lightgreen')
plt.title('Average Feedback per Section/Event')
plt.xlabel('Section/Event')
plt.ylabel('Average Feedback Score')
plt.tight_layout()
plt.savefig("feedback_per_section.png")
plt.show()

# ===== Step 4: Sponsorship Analysis =====
sponsorship = data.groupby('Department')['Sponsored'].sum()
print("\nTotal Sponsorship by Department:")
print(sponsorship)

plt.figure(figsize=(6,6))
sponsorship.plot(kind='pie', autopct='%1.1f%%', colors=['#ffcc99','#99ffcc','#ff99cc'])
plt.title('Sponsorship by Department')
plt.ylabel('')
plt.tight_layout()
plt.savefig("sponsorship_by_department.png")
plt.show()