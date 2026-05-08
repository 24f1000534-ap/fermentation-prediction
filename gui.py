import tkinter as tk
from tkinter import messagebox
import joblib
import numpy as np

model = joblib.load("scaleup_model.pkl")

def predict_scaleup():
    try:
        volume = float(entry_volume.get())
        rpm = float(entry_rpm.get())
        aeration = float(entry_aeration.get())
        temp = float(entry_temp.get())
        ph = float(entry_ph.get())
        do = float(entry_do.get())
        kla = float(entry_kla.get())

        sample = np.array([[volume, rpm, aeration, temp, ph, do, kla]])

        prediction = model.predict(sample)

        pilot_rpm, pilot_air, ind_rpm, ind_air = prediction[0]

        result.set(
            f"Pilot RPM: {pilot_rpm:.2f}\n"
            f"Pilot Aeration: {pilot_air:.2f}\n\n"
            f"Industrial RPM: {ind_rpm:.2f}\n"
            f"Industrial Aeration: {ind_air:.2f}"
        )

    except:
        messagebox.showerror("Error", "Enter valid values")

root = tk.Tk()
root.title("AI Bioprocess Scale-Up Predictor")
root.geometry("500x650")

tk.Label(root, text="AI Bioprocess Scale-Up Predictor",
         font=("Arial",16,"bold")).pack(pady=20)

labels = [
    "Volume",
    "RPM",
    "Aeration",
    "Temperature",
    "pH",
    "DO",
    "kLa"
]

entries = []

for label in labels:
    tk.Label(root, text=label).pack()
    e = tk.Entry(root)
    e.pack(pady=5)
    entries.append(e)

entry_volume, entry_rpm, entry_aeration, entry_temp, entry_ph, entry_do, entry_kla = entries

tk.Button(root, text="Predict", command=predict_scaleup).pack(pady=20)

result = tk.StringVar()

tk.Label(root, textvariable=result).pack()

root.mainloop()