import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5]
marks = [20, 40, 60, 80, 90]
attempts = [10, 20, 30, 40, 50]

plt.scatter(hours, marks, s=[a*10 for a in attempts], color='green')

plt.title("Bubble Plot Example")
plt.xlabel("Hours")
plt.ylabel("Marks")

plt.show()