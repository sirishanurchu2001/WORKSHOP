# 🌍 Multi-Stage Regression Demo for Agricultural Yield Prediction

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# -----------------------------
# STEP 1: Create Dataset
# -----------------------------
np.random.seed(42)

data = pd.DataFrame({
    'Temperature': np.random.uniform(20, 40, 100),
    'Rainfall': np.random.uniform(50, 300, 100),
    'Humidity': np.random.uniform(30, 90, 100),
    'Soil_Moisture': np.random.uniform(10, 60, 100)
})

# Simulated Crop Yield
data['Yield'] = (
    0.3 * data['Temperature'] +
    0.5 * data['Rainfall'] +
    0.2 * data['Humidity'] +
    0.4 * data['Soil_Moisture'] +
    np.random.normal(0, 10, 100)
)

print("\n📊 Sample Data:\n")
print(data.head())

# -----------------------------
# STEP 2: Split Data
# -----------------------------
X = data.drop('Yield', axis=1)
y = data['Yield']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# -----------------------------
# STEP 3: Stage 1 Models
# -----------------------------
lr = LinearRegression()
rf = RandomForestRegressor(n_estimators=100, random_state=42)

lr.fit(X_train, y_train)
rf.fit(X_train, y_train)

# Predictions from Stage 1
lr_train_pred = lr.predict(X_train)
rf_train_pred = rf.predict(X_train)

lr_test_pred = lr.predict(X_test)
rf_test_pred = rf.predict(X_test)

print("\n🔹 Stage 1 Predictions (First 5):\n")
print("Linear Regression:", lr_test_pred[:5])
print("Random Forest:", rf_test_pred[:5])

# -----------------------------
# STEP 4: Stage 2 (Meta Model)
# -----------------------------
meta_X_train = pd.DataFrame({
    'LR_Pred': lr_train_pred,
    'RF_Pred': rf_train_pred
})

meta_X_test = pd.DataFrame({
    'LR_Pred': lr_test_pred,
    'RF_Pred': rf_test_pred
})

meta_model = Ridge()
meta_model.fit(meta_X_train, y_train)

# Final Prediction
final_pred = meta_model.predict(meta_X_test)

# -----------------------------
# STEP 5: Evaluation
# -----------------------------
mse = mean_squared_error(y_test, final_pred)

print("\n🚀 Final Predictions (First 5):\n")
print(final_pred[:5])

print("\n📉 Model Performance:")
print("Mean Squared Error (MSE):", round(mse, 2))

# -----------------------------
# STEP 6: Sample Comparison
# -----------------------------
comparison = pd.DataFrame({
    'Actual': y_test.values[:5],
    'Predicted': final_pred[:5]
})

print("\n📌 Actual vs Predicted:\n")
print(comparison)