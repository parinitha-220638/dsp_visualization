import matplotlib.pyplot as plt

students = ["A", "B", "C", "D"]
scores = [60, 75, 85, 90]

plt.barh(students, scores, color='orange')

plt.title("Student Scores")
plt.xlabel("Students")
plt.ylabel("Scores")

plt.show()