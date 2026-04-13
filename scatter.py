import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5]
marks = [20, 40, 60, 80, 90]

plt.scatter(hours, marks, color='blue', s=100)

plt.title("Study vs Marks")
plt.xlabel("Hours")
plt.ylabel("Marks")

plt.show()