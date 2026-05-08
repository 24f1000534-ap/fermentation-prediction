import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

data = pd.read_csv("fermentation_data.csv")

X = data[['volume','rpm','aeration','temp','ph','do','kla']]
y = data[['pilot_rpm','pilot_air','industrial_rpm','industrial_air']]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=150)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, pred))

joblib.dump(model, "scaleup_model.pkl")

print("Model trained successfully")