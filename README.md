# Customer Purchase Prediction

A machine learning system that predicts whether an online shopping session will result in a purchase, built using the **Online Shoppers Purchasing Intention Dataset** from Kaggle.

## Overview

Online retailers struggle to identify which browsing sessions are likely to convert into actual purchases. This project builds a complete ML pipeline that analyzes real session level browsing data and predicts purchase intent using four classification algorithms. The system also includes a Flask REST API for serving predictions in production.

## Dataset

**Source**: [Online Shoppers Purchasing Intention Dataset](https://www.kaggle.com/datasets/imakash3011/online-shoppers-purchasing-intention-dataset) (Kaggle)

The dataset contains **12,330 browsing sessions** with 17 features covering:

| Feature Group | Features |
|---|---|
| Page Metrics | Administrative, Informational, ProductRelated (counts and durations) |
| Analytics | BounceRates, ExitRates, PageValues |
| Temporal | SpecialDay, Month, Weekend |
| User Info | OperatingSystems, Browser, Region, TrafficType, VisitorType |
| **Target** | **Revenue** (True/False) |

The dataset is automatically downloaded from Kaggle when you run the pipeline.

## Project Structure

```
Customer_Purchase_Prediction/
├── frontend/                     # Interactive web application interface
│   ├── index.html                # App Layout
│   ├── styles.css                # Glassmorphism Design System
│   └── app.js                    # API Integration Logic
├── src/
│   ├── __init__.py
│   ├── data_loader.py            # Downloads dataset from Kaggle
│   ├── data_preprocessing.py     # Cleans and encodes data
│   ├── eda.py                    # Generates 8 visualization plots
│   ├── feature_engineering.py    # Creates 6 interaction features
│   ├── model_training.py         # Trains 4 models + GridSearchCV
│   └── evaluation.py             # Metrics, ROC curves, comparisons
├── data/                         # Generated CSV files
├── models/                       # Saved .pkl model files
├── plots/                        # EDA and evaluation visualizations
├── main.py                       # Full pipeline entry point
├── app.py                        # Flask API for model serving
├── report_generator.py           # Generates Project_Report.docx
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Prerequisites
Python 3.9 or higher

### Setup

```bash
git clone https://github.com/YOUR_USERNAME/Customer-Purchase-Prediction.git
cd Customer-Purchase-Prediction
pip install -r requirements.txt
```

## Usage

### Run the Full Pipeline

```bash
python main.py
```

This executes the entire 7 step pipeline:
1. Downloads the dataset from Kaggle
2. Preprocesses and encodes the data
3. Runs exploratory data analysis (generates 8 plots)
4. Engineers 23 features (17 original + 6 interaction features)
5. Trains 4 models (Logistic Regression, Random Forest, XGBoost, SVM)
6. Evaluates all models and generates comparison visualizations
7. Generates the project report (`Project_Report.docx`)

### Serve Predictions via API

After running the pipeline (so models are trained):

```bash
python app.py
```

The API starts at `http://localhost:5000`. Send POST requests to `/predict`:

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Administrative": 0,
    "Administrative_Duration": 0,
    "Informational": 0,
    "Informational_Duration": 0,
    "ProductRelated": 53,
    "ProductRelated_Duration": 1482.5,
    "BounceRates": 0.02,
    "ExitRates": 0.05,
    "PageValues": 14.38,
    "SpecialDay": 0,
    "Month_encoded": 7,
    "OperatingSystems": 2,
    "Browser": 2,
    "Region": 1,
    "TrafficType": 1,
    "VisitorType_encoded": 1,
    "Weekend": 0
  }'
```

Response:
```json
{
  "will_purchase": true,
  "purchase_probability": 0.7832,
  "confidence": 0.7832
}
```

## Models and Results

| Model | Accuracy | F1 Score | AUC ROC |
|---|---|---|---|
| Logistic Regression | ~0.87 | ~0.60 | ~0.91 |
| Random Forest | ~0.90 | ~0.68 | ~0.93 |
| XGBoost | ~0.89 | ~0.65 | ~0.92 |
| SVM | ~0.87 | ~0.58 | ~0.90 |
| Random Forest (Tuned) | ~0.90 | ~0.69 | ~0.93 |

*Exact values are generated when you run the pipeline.*

All models use class balancing to handle the ~15% positive rate in the target variable.

## Feature Engineering

Six interaction features are derived from the original 17:

| Feature | Description |
|---|---|
| `product_page_value` | ProductRelated × PageValues |
| `total_pages` | Sum of all page type visit counts |
| `total_duration` | Sum of all page durations |
| `bounce_exit_ratio` | BounceRate / (BounceRate + ExitRate) |
| `page_value_per_product` | PageValues / ProductRelated |
| `duration_per_page` | total_duration / total_pages |

## Deploying to GitHub

### Step 1: Initialize Git Repository

```bash
cd Customer-Purchase-Prediction
git init
git add .
git commit -m "Initial commit: Customer Purchase Prediction ML project"
```

### Step 2: Create GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. Repository name: `Customer-Purchase-Prediction`
3. Set visibility to Public or Private
4. Do NOT initialize with README (we already have one)
5. Click **Create repository**

### Step 3: Push to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/Customer-Purchase-Prediction.git
git branch -M main
git push -u origin main
```

### Step 4: Deploy the Prediction API

#### Option A: Deploy on Render (Free Tier)

1. Go to [render.com](https://render.com) and sign up with GitHub
2. Click **New > Web Service**
3. Connect your GitHub repository
4. Configure:
   - **Build Command**: `pip install -r requirements.txt && python main.py`
   - **Start Command**: `python app.py`
5. Click **Create Web Service**
6. Your API will be live at `https://your-app.onrender.com`

#### Option B: Deploy on Railway

1. Go to [railway.app](https://railway.app) and sign in with GitHub
2. Click **New Project > Deploy from GitHub Repo**
3. Select your repository
4. Add a `Procfile` to your project root:
   ```
   web: python app.py
   ```
5. Railway will automatically detect Python and deploy

#### Option C: Deploy with Docker

Create a `Dockerfile` in your project root:

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN python main.py

EXPOSE 5000
CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t purchase-prediction .
docker run -p 5000:5000 purchase-prediction
```

### Step 5: Deploy the Frontend to GitHub Pages

Since the web application is pure HTML/CSS/JS, it can be hosted for free on GitHub Pages.

1. Ensure the backend API is deployed and you have its public URL (e.g., `https://your-app.onrender.com`).
2. Open `frontend/app.js` and change `const API_URL = 'http://localhost:5000/predict';` to point to your live API URL:
   ```javascript
   const API_URL = 'https://your-app.onrender.com/predict';
   ```
3. Commit and push the change:
   ```bash
   git add frontend/app.js
   git commit -m "Update API URL for production"
   git push origin main
   ```
4. On your GitHub repository page, go to **Settings** > **Pages**.
5. Under **Build and deployment**, set the source to **Deploy from a branch**.
6. Select the `main` branch, and select the `/ (root)` directory, then click **Save**.
7. *Note*: Since the HTML file is inside the `frontend/` folder, your site will be live at `https://YOUR_USERNAME.github.io/Customer-Purchase-Prediction/frontend/index.html`.

### Step 6: Updating Your Deployment

After making changes locally:
```bash
git add .
git commit -m "description of changes"
git push origin main
```

If you deployed on Render or Railway, they will automatically redeploy when you push to GitHub.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.9+ |
| Data Processing | pandas, numpy |
| Machine Learning | scikit-learn, XGBoost |
| Visualization | matplotlib, seaborn |
| API Framework | Flask |
| Report Generation | python-docx |
| Dataset Source | Kaggle (via kagglehub) |
| Model Persistence | joblib |

## References

1. Sakar, C.O., et al. "Real time prediction of online shoppers purchasing intention using multilayer perceptron and LSTM recurrent neural networks." Neural Computing and Applications, 2019.
2. Chen, T. and Guestrin, C. "XGBoost: A Scalable Tree Boosting System." KDD 2016.
3. Breiman, L. "Random Forests." Machine Learning, 2001.
4. Pedregosa, F., et al. "Scikit learn: Machine Learning in Python." JMLR, 2011.

## License

This project is for educational purposes.
