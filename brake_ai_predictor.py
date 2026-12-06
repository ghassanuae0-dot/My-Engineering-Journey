import pandas as pd 
from sklearn.linear_model import LinearRegression

data = pd.read_csv("andromeyda_telemetry.csv")

x = data[["Speed_kmh", "Brake_pressure_bar"]]
y = data["Disc_Temp_c"]

model = LinearRegression()
model.fit(x, y)
print("Ai model trained successfully on ANDROMEYDA tlemetry data\n")

new_scenario = pd.DataFrame({
    "Speed_kmh":[285],
    "Brake_pressure_bar":[85]

})

predicted_temp = model.predict(new_scenario)[0]
print("Scenario: Speed = 285 km/h, Brake pressure = 85 bar")
print(f"Predicted Disc Temperature: {predicted_temp:.1f} °C")

base_thickness = 32
if predicted_temp > 800:
    extra_mm = (predicted_temp - 800) * 0.01 
    new_thickness = base_thickness + extra_mm
    new_vents = int(12 + (predicted_temp - 800)* 0.05)
    print(f"WARNIMG: Overheating risk! Recommeded FreeCAD thickness:{new_thickness:.2f}mm,{new_vents}")
else:
    print(f"SAFE: Standard thickness ({base_thickness}mm) is sufficient.")