import shap
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import PartialDependenceDisplay

data = pd.DataFrame({
    'Rainfall': [100, 200, 150, 300, 250, 180, 220, 270],
    'Temperature': [25, 30, 28, 35, 32, 27, 29, 33],
    'Yield': [20, 30, 25, 35, 33, 26, 31, 34]
})

# ✅ Convert to float to avoid warning
X = data[['Rainfall', 'Temperature']].astype(float)
y = data['Yield']

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

explainer = shap.Explainer(model, X)
shap_values = explainer(X)

shap.plots.beeswarm(shap_values)

PartialDependenceDisplay.from_estimator(
    model,
    X,
    ['Rainfall']
)

plt.title("Rainfall → Crop Yield (PDP)")
plt.show()



