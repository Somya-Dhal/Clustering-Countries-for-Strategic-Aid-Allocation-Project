# Clustering Countries for Strategic Aid Allocation

## Project Overview
HELP International is a humanitarian NGO focused on fighting poverty and providing relief to underdeveloped countries during disasters and crises. With a limited budget of **$10 million**, the organization aims to **strategically allocate aid to countries that need it the most**.

This project applies **exploratory data analysis (EDA), hypothesis testing, and unsupervised machine learning** to segment countries based on **socio-economic and health indicators**, enabling **data-driven decision-making** for aid prioritization.

---

## Problem Statement
To **categorize countries into meaningful clusters** based on socio-economic and health factors so that HELP International can:
- Identify countries in critical need of aid
- Prioritize funding allocation effectively
- Support strategic planning using data-backed insights

---

## Target Metric
Since this is an **unsupervised learning problem**, traditional accuracy metrics are not applicable.

Primary evaluation metric:
- **Silhouette Score** - measures cluster cohesion and separation

Additional validation techniques:
- Elbow Method for optimal cluster selection
- Cluster interpretability using domain knowledge
- Visualization using PCA

---

## Dataset Description
The dataset contains **167 countries** with the following key indicators:
- Child Mortality
- Life Expectancy
- Income per capita
- GDP per capita
- Inflation
- Health expenditure (% of GDP)
- Total fertility rate
- Imports and exports

---

## Methodology

### 1. Exploratory Data Analysis (EDA)
- Analyzed dataset shape, data types, missing values, and duplicates
- Identified right-skewed distributions in income, GDP, and child mortality
- Used boxplots, histograms, KDE plots, and scatter plots
- Conducted correlation analysis:
  - Strong negative correlation between income and child mortality
  - Strong positive correlation between income and GDP
  - Strong negative correlation between fertility rate and income

**Key Insight:**  
Socio-economic and health indicators are strongly interrelated and suitable for clustering.

---

### 2. Data Preprocessing & Outlier Treatment
- Detected extreme values using the IQR method
- Applied winsorization to cap outliers instead of removing them
- Standardized numerical features using `StandardScaler`
- Selected relevant numerical features for clustering

---

### 3. Hypothesis Testing
Statistical tests were conducted to validate domain assumptions:

| Hypothesis | Test Used | Result |
|-----------|----------|--------|
| Higher health spending leads to higher life expectancy | Independent t-test | Accepted |
| Higher fertility rates lead to lower income | Independent t-test | Accepted |
| Higher income leads to lower child mortality | Spearman correlation | Accepted |
| Higher inflation leads to lower GDP per capita | Spearman correlation & t-test | Accepted |

**Insight:**  
Statistical evidence supports the use of selected indicators to measure development levels.

---

### 4. Machine Learning Modeling

#### Models Evaluated
- K-Means Clustering
- DBSCAN (for comparison)

#### Model Selection
- Elbow Method suggested **K = 3**
- Silhouette Scores:
  - K = 2 -> 0.338
  - K = 3 -> 0.316
  - K >= 4 -> Declining scores

**Final Model:**  
K-Means with **3 clusters**, chosen for balance between statistical quality and interpretability.

---

### 5. Cluster Interpretation
Clusters were analyzed using mean feature values:

- **Cluster 0 (High Priority)**  
  - High child mortality  
  - Low income and GDP  
  - Low life expectancy  
  Countries requiring immediate aid

- **Cluster 1 (Medium Priority)**  
  - Moderate socio-economic indicators  
  Countries needing developmental support

- **Cluster 2 (Low Priority)**  
  - High income and GDP  
  - Low child mortality  
  Self-sustaining countries

---

## Final Results
- Best Silhouette Score: ~0.32 (K-Means, K = 3)
- Clear and interpretable clusters
- Cluster segmentation aligned with real-world development patterns

---

## Deployment
- Trained models were serialized using **Joblib**
- A **Flask-based REST API** was developed to:
  - Load models at application startup
  - Accept scaled feature inputs
  - Return cluster predictions for new data
- Enables easy integration with dashboards and decision-support tools

---

## Business Insights & Recommendations
- Prioritize **Cluster 0 countries** for immediate aid allocation
- Focus funding on healthcare, maternal care, and child welfare
- Monitor inflation and fertility rates as early warning indicators
- Re-run clustering periodically to reassess country priorities

---

## Tech Stack
- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- SciPy
- Flask
- Joblib

---

## Conclusion
This project demonstrates how **EDA, statistical validation, and unsupervised machine learning** can be combined to solve a real-world humanitarian problem. The resulting framework provides HELP International with a **scalable, data-driven approach** for strategic aid allocation.
