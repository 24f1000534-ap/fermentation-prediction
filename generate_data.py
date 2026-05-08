import pandas as pd
import numpy as np

np.random.seed(42)

data = []

for _ in range(1000):
    volume = np.random.uniform(2, 10)
    rpm = np.random.uniform(200, 500)
    aeration = np.random.uniform(0.5, 2.0)
    temp = np.random.uniform(28, 38)
    ph = np.random.uniform(5.5, 7.5)
    do = np.random.uniform(20, 80)
    kla = np.random.uniform(50, 200)

    pilot_rpm = rpm * (volume / 100)**0.2
    pilot_air = aeration * 1.5

    industrial_rpm = rpm * (volume / 10000)**0.2
    industrial_air = aeration * 2.0

    data.append([
        volume, rpm, aeration, temp, ph, do, kla,
        pilot_rpm, pilot_air,
        industrial_rpm, industrial_air
    ])

columns = [
    'volume','rpm','aeration','temp','ph','do','kla',
    'pilot_rpm','pilot_air',
    'industrial_rpm','industrial_air'
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("fermentation_data.csv", index=False)

print("Dataset generated successfully")