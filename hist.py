import matplotlib.pyplot as plt

marks = [10, 20, 20, 30, 40, 40, 40, 50]

plt.hist(marks, bins=10, color='purple', edgecolor='black')

plt.title("Marks Distribution")
plt.xlabel("Marks Range")
plt.ylabel("Number of Students")

plt.show()