import matplotlib.pyplot as plt

times = [82,115,147,160,249,333,460,507,507]

plt.hist(times, bins=5)
plt.xlabel("Latency (ms)")
plt.ylabel("Frequency")
plt.title("Latency Histogram")

plt.show()