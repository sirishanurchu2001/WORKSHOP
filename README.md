# 🌍 Geospatial Data Analysis Workshop Project

---

## 📌 Overview
This project demonstrates a **complete geospatial data analysis pipeline** using Python. It simulates environmental data and applies data preprocessing, vegetation analysis, and dimensionality reduction techniques.

The project is designed for **beginners and workshop participants** to understand how geospatial data is processed and analyzed.

---

## 🎯 Objective
The main objectives of this project are:

- Understand satellite data (NIR & Red bands)
- Handle missing environmental data
- Calculate vegetation health using NDVI
- Classify crop/field conditions
- Reduce dataset complexity using PCA

---

## 📊 Dataset Description
A synthetic dataset is created with the following features:

| Feature        | Description                              |
|----------------|------------------------------------------|
| Location       | Field name                               |
| NIR            | Near Infrared value (satellite data)     |
| Red            | Red band value (satellite data)          |
| Soil Moisture  | Soil water content (contains missing values) |
| Temperature    | Environmental temperature                |

---

## 🌱 NDVI (Normalized Difference Vegetation Index)

NDVI is used to measure vegetation health:

```text
NDVI = (NIR - Red) / (NIR + Red)
```

### 📈 Interpretation

| NDVI Range | Health Status |
|------------|--------------|
| > 0.5      | Healthy 🌿    |
| 0.3 – 0.5  | Moderate 🌾   |
| < 0.3      | Poor 🌵       |

---

## ⚙️ Workflow

### 🔹 Step 1: Data Creation
- Generate environmental dataset

### 🔹 Step 2: Data Preprocessing
- Identify missing values
- Replace missing values using mean

### 🔹 Step 3: Data Filtering
- Remove unrealistic temperature values

### 🔹 Step 4: Feature Engineering
- Calculate NDVI
- Classify health status

### 🔹 Step 5: Dimensionality Reduction
- Apply PCA (Principal Component Analysis)
- Convert 4 features into 2 components

---

## 🛠️ Requirements

Make sure Python (3.x) is installed.

Install dependencies:

```bash
pip install pandas numpy scikit-learn
```

---

## ▶️ How to Run

### 1️⃣ Save the Code
Save the Python file as:

```text
geo.py
```

### 2️⃣ Open Terminal / Command Prompt
Navigate to your project folder:

```bash
cd path_to_your_folder
```

### 3️⃣ Run the Script

```bash
python geo.py
```

---

## 📌 Output Details

### 🔹 Original Dataset
- Displays raw data with missing values

### 🔹 Missing Values
- Shows count of null values per column

### 🔹 Final Dataset
Includes:
- Cleaned data  
- NDVI values  
- Health status classification  

**Example:**
- Field1 → NDVI = 0.45 → Moderate  
- Field3 → NDVI = 0.55 → Healthy  

---

### 🔹 PCA Output
- Converts 4 features into 2 principal components  
- Helps in reducing data complexity  

**Example:**
- Field1 → (-6.81, -0.07)  
- Field2 → (0.11, 0.60)  

---

### 🔹 Explained Variance Ratio
- Indicates how much information each principal component retains

---

## 🚀 Applications

This project can be applied in:

- Precision Agriculture 🌾  
- Crop Health Monitoring  
- Environmental Analysis 🌍  
- Remote Sensing Projects  
- Satellite Data Processing  

---

## 📈 Future Enhancements

- 📊 Add visualization (NDVI graphs, PCA plots)  
- 🌍 Use real satellite datasets  
- 🤖 Apply Machine Learning models (XGBoost, Random Forest)  
- 🛰️ Integrate GIS tools  
- 📍 Perform spatial validation  

---

## 💡 Key Learning Outcomes

- Data Cleaning Techniques  
- Feature Engineering  
- NDVI Calculation  
- Classification Logic  
- PCA (Dimensionality Reduction)  

---

## 👩‍💻 Author

Developed as part of a **Geospatial AI Workshop**

---

## ⭐ Conclusion

This project provides a strong foundation in:

- Geospatial Data Analysis  
- Remote Sensing Concepts  
- Data Preprocessing  
- Machine Learning Basics  

It is a beginner-friendly project that can be extended into advanced AI-based geospatial applications.
