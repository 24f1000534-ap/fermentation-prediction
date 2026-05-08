import joblib
import numpy as np

model = joblib.load("scaleup_model.pkl")

volume = float(input("Enter lab volume (L): "))
rpm = float(input("Enter RPM: "))
aeration = float(input("Enter aeration rate: "))
temp = float(input("Enter temperature: "))
ph = float(input("Enter pH: "))
do = float(input("Enter dissolved oxygen: "))
kla = float(input("Enter kLa: "))

sample = np.array([[volume, rpm, aeration, temp, ph, do, kla]])

prediction = model.predict(sample)

pilot_rpm, pilot_air, ind_rpm, ind_air = prediction[0]

print("\n--- RESULTS ---")
print("Pilot RPM:", round(pilot_rpm, 2))
print("Pilot Aeration:", round(pilot_air, 2))
print("Industrial RPM:", round(ind_rpm, 2))
print("Industrial Aeration:", round(ind_air, 2))