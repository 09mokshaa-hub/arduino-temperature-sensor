import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("temp.csv")

print("Temperature Sensor Analysis")
print("---------------------------")
print(f"Total readings: {len(df)}")
print(f"Average temperature: {df['temp_c'].mean():.2f} °C")
print(f"Minimum temperature: {df['temp_c'].min():.2f} °C")
print(f"Maximum temperature: {df['temp_c'].max():.2f} °C")


plt.figure(figsize=(10, 5))
plt.plot(df["seconds"], df["temp_c"], marker="o")
plt.title("TMP36 Temperature Readings Over Time")
plt.xlabel("Time (seconds)")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.tight_layout()
plt.savefig("temperature_plot.png")
plt.show()
