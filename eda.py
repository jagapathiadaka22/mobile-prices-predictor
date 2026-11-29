import pandas as pd
import matplotlib.pyplot as plt

# Nee Data Load
df = pd.read_csv("mobile.csv")
print("Total Rows:", df.shape)
print(df.head())

# Graph 1 - RAM vs Price
plt.figure()
df.groupby("RAM")["Price"].mean().plot(kind="bar", color="skyblue")
plt.title("RAM vs Price")
plt.xlabel("RAM (GB)")
plt.ylabel("Average Price")
plt.show()

# Graph 2 - Brand vs Price - OPPO kuda untundi
plt.figure()
df.groupby("Brand")["Price"].mean().plot(kind="bar", color="orange")
plt.title("Brand vs Price")
plt.xlabel("Brand")
plt.ylabel("Average Price")
plt.show()

# Graph 3 - Storage vs Price
plt.figure()
plt.scatter(df["Storage"], df["Price"], color="green")
plt.title("Storage vs Price")
plt.xlabel("Storage (GB)")
plt.ylabel("Price")
plt.show()

print("EDA Done!")