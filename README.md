
# 📌 Online Payment Fraud Detection using Machine Learning

## 📖 Project Overview

Online payment systems process millions of transactions every day. Among these transactions, a small number may be fraudulent, causing financial losses for banks and customers.

This project develops a **Machine Learning based fraud detection system** that predicts whether a transaction is **Fraudulent or Legitimate** based on transaction details.

The trained model is deployed using a **Flask web application** where users can input transaction details and receive real-time fraud prediction.

---

# 🎯 Project Goal

The main goal of this project is to build a **machine learning model that detects fraudulent online payment transactions** and deploy it using a web application for real-time prediction.

---

# 📂 Dataset

Dataset used: **PaySim Online Payment Fraud Dataset**

File:

```
PS_20174392719_1491204439457_log.csv
```

### Dataset Features

| Feature        | Description                                 |
| -------------- | ------------------------------------------- |
| step           | Time step of transaction                    |
| type           | Type of transaction                         |
| amount         | Transaction amount                          |
| oldbalanceOrg  | Sender balance before transaction           |
| newbalanceOrig | Sender balance after transaction            |
| oldbalanceDest | Receiver balance before transaction         |
| newbalanceDest | Receiver balance after transaction          |
| isFraud        | Target variable (1 = Fraud, 0 = Legitimate) |

---

# 🛠 Technologies Used

### Programming

* Python

### Libraries

* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Pickle

### Deployment

* Flask
* HTML
* CSS

---

# ⚙️ Project Workflow

### 1️⃣ Data Collection

Load the transaction dataset.

### 2️⃣ Data Preprocessing

* Remove unnecessary columns
* Encode categorical variables
* Handle missing values

### 3️⃣ Exploratory Data Analysis (EDA)

Visualize transaction patterns such as:

* Fraud distribution
* Transaction types
* Transaction amounts
* Balance relationships

### 4️⃣ Model Training

Train a **Random Forest Classifier** to detect fraud.

### 5️⃣ Model Evaluation

Evaluate model performance using:

* Accuracy
* Precision
* Recall
* ROC-AUC

### 6️⃣ Model Saving

Save trained model using **Pickle (.pkl)**.

```
fraud_model.pkl
type_encoder.pkl
```

### 7️⃣ Model Deployment

Create a **Flask web application** where users enter transaction details and get predictions.

---

# 📁 Project Structure

```
Online_Payment_Fraud_Detection
│
├── app.py
├
├── fraud_model.pkl
├── type_encoder.pkl
├── PS_20174392719_1491204439457_log.csv
│
├── templates
│      └── index.html
│
└── README.md
```

---

# ▶️ Steps to Execute the Project

### Step 1: Install Required Libraries

```
pip install pandas numpy scikit-learn flask matplotlib seaborn
```

---

### Step 2: Train the Model

Run the Jupyter Notebook or Python script to train the model and generate `.pkl` files.

```
Online_Payment_Fraud_Detection.ipynb
```

This will create:

```
fraud_model.pkl
type_encoder.pkl
```

---

### Step 3: Run EDA Analysis (Optional)

```
python eda.py
```

This will generate various data visualization graphs.

---

### Step 4: Run Flask Application

```
python app.py
```

---

### Step 5: Open Web Application

Open browser and go to:

```
http://127.0.0.1:5000/
```

---

# 📥 Sample Input

```
Step: 120
Transaction Type: PAYMENT
Amount: 1800
Old Balance Org: 6000
New Balance Org: 4200
Old Balance Dest: 2500
New Balance Dest: 4300
```

---

# 📤 Sample Output

```
Prediction: Legitimate Transaction
Probability: 0.03
```

---

# 📥 Sample Fraud Input

```
Step: 360
Transaction Type: TRANSFER
Amount: 250000
Old Balance Org: 250000
New Balance Org: 0
Old Balance Dest: 0
New Balance Dest: 0
```

---

# 📤 Fraud Output

```
Prediction: Fraud Transaction
Probability: 0.92
```

---

# 📊 EDA Visualizations

The project includes several exploratory analysis graphs:

* Transaction Type Distribution
* Fraud vs Non-Fraud Count
* Transaction Amount Distribution
* Fraud by Transaction Type
* Sender Balance vs Transaction Amount
* Correlation Heatmap

---

# 🚀 Applications

* Online Banking Fraud Detection
* Payment Gateway Security
* E-commerce Transaction Monitoring
* Financial Risk Management

---

# ⚠️ Limitations

* Dataset is synthetic
* Highly imbalanced data
* Model requires periodic retraining

---

# 🔮 Future Enhancements

* Use Deep Learning models
* Implement real-time streaming fraud detection
* Deploy on cloud platforms (AWS / Azure)
* Add advanced anomaly detection models

---

# 📚 References

* Kaggle PaySim Dataset
* Scikit-learn Documentation
* Flask Documentation
* Research papers on Fraud Detection





## ✅ Test case 1 – Normal transaction

```
step            : 120
type            : PAYMENT
amount          : 1800
oldbalanceOrg   : 6000
newbalanceOrig  : 4200
oldbalanceDest  : 2500
newbalanceDest  : 4300
```

---

## ✅ Test case 2 – Fraud-like transaction (very common in this dataset)

```
step            : 360
type            : TRANSFER
amount          : 250000
oldbalanceOrg   : 250000
newbalanceOrig  : 0
oldbalanceDest  : 0
newbalanceDest  : 0
```

---

## ✅ Test case 3 – Another fraud-like pattern

```
step            : 410
type            : CASH_OUT
amount          : 180000
oldbalanceOrg   : 180000
newbalanceOrig  : 0
oldbalanceDest  : 0
newbalanceDest  : 0
```




