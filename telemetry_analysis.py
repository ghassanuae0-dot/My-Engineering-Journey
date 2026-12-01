import pandas as pd

race_data = {
    "Lap": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Speed_kmh": [210, 225, 238, 245, 252, 260, 248, 255, 263, 230],
    "Brake_pressure_bar": [45, 52, 58, 63, 68, 72, 65, 74, 78, 55],
    "Disc_Temp_c": [420, 510, 630, 740, 815, 860, 780, 895, 920, 790]

}

df = pd.DataFrame(race_data)
df.to_csv("andromeyda_telemetry.csv", index=False)
print("File created successfully: andromeyda_telemetry.csv\n")

telemetry = pd.read_csv("andromeyda_telemetry.csv")

print("--- Race Telemetry Summary ---")
print(telemetry.describe().round(1))

danger_laps = telemetry[telemetry["Disc_Temp_c"] > 800]

