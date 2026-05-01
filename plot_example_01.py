import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
response = [2.1, 2.4, 2.2, 2.8, 3.0]

plt.plot(days, response, marker="o")
plt.xlabel("Day")
plt.ylabel("Structural response")
plt.title("Example Civil Engineering Time-Series Plot")
plt.grid(True)
plt.show()
