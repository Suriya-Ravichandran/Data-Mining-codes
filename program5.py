import matplotlib.pyplot as plt

data = [10, 25, 15, 30, 20]

plt.bar(range(len(data)), data)
plt.title("Bar Chart")
plt.xlabel("Index")
plt.ylabel("Values")
plt.show()
