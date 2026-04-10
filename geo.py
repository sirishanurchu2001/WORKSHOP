# Geospatial Workshop Full Code (Final Version)

import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# -------------------------------
# 1. Create Dataset
# -------------------------------
data = pd.DataFrame({
    'Location': ['Field1','Field2','Field3','Field4','Field5'],
    'NIR': [0.8, 0.6, 0.7, 0.4, 0.9],
    'Red': [0.3, 0.5, 0.2, 0.3, 0.4],
    'Soil Moisture': [45, np.nan, 50, 20, np.nan],
    'Temperature': [30, 32, 29, 35, 31]
})

print("Original Dataset:\n", data)

# -------------------------------
# 2. Check Missing Values
# -------------------------------
print("\nMissing Values:\n", data.isnull().sum())

# -------------------------------
# 3. Handle Missing Values (Fixed)
# -------------------------------
data['Soil Moisture'] = data['Soil Moisture'].fillna(data['Soil Moisture'].mean())

# -------------------------------
# 4. Filter Data
# -------------------------------
data = data[data['Temperature'] < 40]

# -------------------------------
# 5. Calculate NDVI
# -------------------------------
data['NDVI'] = (data['NIR'] - data['Red']) / (data['NIR'] + data['Red'])

# -------------------------------
# 6. Health Status Classification
# -------------------------------
def health_status(ndvi):
    if ndvi > 0.5:
        return "Healthy"
    elif ndvi > 0.3:
        return "Moderate"
    else:
        return "Poor"

data['Health Status'] = data['NDVI'].apply(health_status)

# -------------------------------
# 7. Feature Selection for PCA
# -------------------------------
features = data[['NIR','Red','Temperature','Soil Moisture']]

# -------------------------------
# 8. Feature Scaling (IMPORTANT)
# -------------------------------
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# -------------------------------
# 9. Apply PCA
# -------------------------------
pca = PCA(n_components=2)
reduced_data = pca.fit_transform(scaled_features)

# -------------------------------
# 10. Output Results
# -------------------------------
print("\nFinal Dataset:\n", data)

print("\nPCA Output:\n", reduced_data)

# -------------------------------
# 11. Explained Variance (Optional)
# -------------------------------
print("\nPCA Explained Variance Ratio:\n", pca.explained_variance_ratio_)