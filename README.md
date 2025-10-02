# 🏠 King County House Price Prediction

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-orange)
![Accuracy](https://img.shields.io/badge/Accuracy-99.6%25-brightgreen)

A comprehensive machine learning project that predicts house prices in King County, Washington with **99.6% accuracy**. This end-to-end data science solution includes data analysis, model building, and a deployed web application.


![Web App Screenshot](https://via.placeholder.com/800x400.png?text=Web+App+Screenshot+%7C+Add+actual+screenshot+later)

## 📊 Project Highlights

- **🎯 Exceptional Accuracy**: 99.6% R² score on test data
- **💰 Business Ready**: Average prediction error of only $4,522 (0.9% of average price)
- **🚀 Deployed Model**: Interactive web application for real-time predictions
- **📈 Actionable Insights**: Identified key factors driving property values


## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip package manager

### Installation & Local Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/alielastal/king-county-house-prices.git
   cd king-county-house-prices
   ```

2. **Install dependencies**
    ```pip install -r requirements.txt```

3. **Run the web application locally**
    ```streamlit run house_price_app.py```

    The app will open at http://localhost:8501

## Key Findings
### Top 5 Price Drivers
1. Building Grade - Construction quality (1-13 scale)
2. Price per Square Foot - Market value density
3. Living Area - Total square footage
4. Location - Geographic coordinates
5. Property Age - Years since construction

### Model Performance Comparison


### Business Insights
1. Waterfront properties command 150% premium on average
2. Each grade improvement increases value by $25,000
3. Recent renovations boost prices by 10-15%

### 🛠️ Technical Stack
1. Data Processing: Pandas, NumPy
2. Machine Learning: Scikit-learn, Joblib
3. Visualization: Matplotlib, Seaborn
4. Web Framework: Streamlit
5. Deployment: Streamlit Community Cloud

### 🎮 Using the Web Application
1. Navigate to the Prediction Tab

2. Adjust property features using sliders:
    * Living area (500 - 10,000 sqft)
    * Bedrooms (1-10)
    * Bathrooms (0.5-8.0)
    * Building grade (1-13)
    * Lot size (500-500,000 sqft)
    * Year built (1900-2024)
3. Click "Predict House Price"
4. View results with confidence intervals

## 📚 Methodology
### Data Source
* 22,674 house sales from King County, Washington
* 22 original features including property characteristics, location, and sale information
* Time period: May 2014 - May 2015

### Machine Learning Approach
1. Data Cleaning: Handled missing values, outliers, and data inconsistencies
2. Feature Engineering: Created 17 new features including property age, renovation status, and space ratios
3. Model Selection: Compared 5 regression algorithms using cross-validation
4. Hyperparameter Tuning: Optimized Random Forest parameters
5. Model Interpretation: Analyzed feature importance and business impact

### 💡 Business Applications
* Real Estate Agencies: Accurate property valuation for listings
* Home Buyers/Sellers: Data-driven price negotiations
* Investment Analysis: Identify undervalued properties
* Market Research: Understand price drivers in different neighborhoods

### 🙏 Acknowledgments
* Dataset from "Practical Statistics for Data Scientists" by Peter Bruce et al.
* King County Department of Assessments for public data
* Streamlit team for the excellent deployment platform