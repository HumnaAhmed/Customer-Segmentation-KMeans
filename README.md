# Customer Segmentation using K-Means

## 📌 Project Overview

This project performs customer segmentation using the K-Means clustering algorithm. The goal is to group customers based on their purchasing behavior.

---

## 📊 Dataset

* Dataset: Mall Customers Dataset (Kaggle)
* Features used:

  * Annual Income
  * Spending Score

---

## ⚙️ Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn

---

## 🔧 Steps Performed

### 1. Data Preprocessing

* Loaded dataset using Pandas
* Checked missing values
* Selected relevant features
* Applied Standard Scaling

### 2. Finding Optimal Clusters

* Used Elbow Method to determine number of clusters

### 3. Model Training

* Applied K-Means clustering
* Number of clusters = 5

### 4. Visualization

* Plotted clusters
* Highlighted centroids

---

## 📈 Results

### Elbow Method

![img_1.png](img_1.png)

### Customer Segments

![img.png](img.png)

---

## 👥 Customer Segments

* High Income, High Spending → Premium Customers
* High Income, Low Spending → Careful Customers
* Low Income, High Spending → Impulsive Buyers
* Low Income, Low Spending → Budget Customers
* Average Customers → Moderate Behavior

---

## ▶️ How to Run

```bash
pip install numpy pandas matplotlib seaborn scikit-learn
```

Run the notebook or Python file.

