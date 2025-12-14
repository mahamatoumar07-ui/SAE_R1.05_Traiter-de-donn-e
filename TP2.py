import matplotlib.pyplot as plt

x = [2000, 2005, 2010, 2015, 2020]
y = [50000, 62000, 71000, 85000, 98000]

plt.plot(x, y)
plt.xlabel("Année")
plt.ylabel("Population")
plt.title("Population de la ville")
plt.show()

