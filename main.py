import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Load dataset
customer_data = pd.read_csv('Mall_Customers.csv')

# Preview data
print(customer_data.head())

# Check shape
print("Shape:", customer_data.shape)

# Check info
print(customer_data.info())

# Missing values
print(customer_data.isnull().sum())

# Selecting relevant features (Annual Income & Spending Score)
X = customer_data.iloc[:, [3, 4]].values

# Feature Scaling (important for K-Means)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# -----------------------------
# Elbow Method
# -----------------------------
wcss = []

for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

# Plot Elbow Graph
sns.set()
plt.plot(range(1, 11), wcss, marker='o')
plt.title('Elbow Method')
plt.xlabel('Number of Clusters')
plt.ylabel('WCSS')
plt.show()

# -----------------------------
# Training K-Means Model
# -----------------------------
kmeans = KMeans(n_clusters=5, init='k-means++', random_state=42)

# Predict clusters
Y = kmeans.fit_predict(X_scaled)

# -----------------------------
# Visualization
# -----------------------------
plt.figure(figsize=(8, 8))

plt.scatter(X[Y == 0, 0], X[Y == 0, 1], s=50, label='Cluster 1')
plt.scatter(X[Y == 1, 0], X[Y == 1, 1], s=50, label='Cluster 2')
plt.scatter(X[Y == 2, 0], X[Y == 2, 1], s=50, label='Cluster 3')
plt.scatter(X[Y == 3, 0], X[Y == 3, 1], s=50, label='Cluster 4')
plt.scatter(X[Y == 4, 0], X[Y == 4, 1], s=50, label='Cluster 5')

# Centroids
plt.scatter(kmeans.cluster_centers_[:, 0],
            kmeans.cluster_centers_[:, 1],
            s=200, c='black', label='Centroids')

plt.title('Customer Segments')
plt.xlabel('Annual Income')
plt.ylabel('Spending Score')
plt.legend()
plt.show()