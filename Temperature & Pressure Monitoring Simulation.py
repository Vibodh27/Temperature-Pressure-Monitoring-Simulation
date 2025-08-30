import random
import time
import matplotlib.pyplot as plt

# --- Beginner Friendly Simulation ---

# Parameters
num_readings = 20   # how many simulated readings to take
safe_temp_range = (20, 80)  # in degree Celsius
safe_pressure_range = (1, 5)  # in bar

# Lists to store data
temperatures = []
pressures = []
alerts = []

print("Starting Temperature & Pressure Monitoring Simulation...\n")

for i in range(num_readings):
    # Generate simulated readings
    temp = random.uniform(10, 100)  # random temperature
    pressure = random.uniform(0.5, 6)  # random pressure

    temperatures.append(temp)
    pressures.append(pressure)

    # Check if values are safe
    if not (safe_temp_range[0] <= temp <= safe_temp_range[1]):
        alerts.append(f"ALERT: Temperature {temp:.2f}C out of safe range!")
    if not (safe_pressure_range[0] <= pressure <= safe_pressure_range[1]):
        alerts.append(f"ALERT: Pressure {pressure:.2f} bar out of safe range!")

    print(f"Reading {i+1}: Temperature = {temp:.2f}C | Pressure = {pressure:.2f} bar")
    time.sleep(0.3)  # small delay for effect

# Print alerts if any
print("\n--- Alerts Generated ---")
if alerts:
    for alert in alerts:
        print(alert)
else:
    print("All readings within safe range.")

# Plot the simulated data
plt.figure(figsize=(8,5))
plt.plot(temperatures, label='Temperature (C)', marker='o')
plt.plot(pressures, label='Pressure (bar)', marker='s')
plt.title('Simulated Temperature & Pressure Readings')
plt.xlabel('Reading Number')
plt.ylabel('Value')
plt.legend()
plt.grid(True)
plt.show()
