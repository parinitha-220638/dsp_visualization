import matplotlib.pyplot as plt

data = [50, 25, 15, 10]
labels = ["Study", "Sleep", "Games", "Others"]

plt.pie(data, labels=labels, autopct='%1.1f%%')

plt.title("Daily Activity")

plt.show()