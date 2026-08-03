# Customer Purchase Prediction — Walkthrough

## 1. Project Summary
The **Customer Purchase Prediction** system is a complete, end-to-end Machine Learning project designed to help online retailers identify which browsing sessions are most likely to result in a purchase. 

Using the real **Online Shoppers Purchasing Intention Dataset** (12,330 sessions) from Kaggle, the system automatically:
1. Downloads and cleans the data.
2. Engineers interaction features (like `duration_per_page`).
3. Trains four classification models (Logistic Regression, Random Forest, XGBoost, SVM) with class balancing.
4. Generates a beautiful 11-page academic `.docx` report with embedded visual insights.

To make the AI actionable, the project includes:
- A **Flask REST API** (`app.py`) to serve model predictions in real-time.
- A **Premium Web Frontend** (`frontend/`) featuring a modern glassmorphism design, interactive sliders with tooltips, and an animated probability gauge.

---

## 2. Deploying the Project to GitHub

To store and share your code, you should push it to a GitHub repository.

### Step 2.1: Initialize Git and Commit
Open a terminal in the project folder and run:
```bash
git init
git add .
git commit -m "Initial commit: Customer Purchase Prediction ML project"
```

### Step 2.2: Create and Push to GitHub
1. Go to [github.com/new](https://github.com/new) and create a new repository called `Customer-Purchase-Prediction`. Do NOT initialize it with a README.
2. Link your local folder to GitHub and push the code:
```bash
git remote add origin https://github.com/YOUR_USERNAME/Customer-Purchase-Prediction.git
git branch -M main
git push -u origin main
```

---

## 3. Deploying the Backend API (Flask)
Before the frontend can work on the web, the backend prediction engine must be live.

### Using Render (Free)
1. Go to [Render](https://render.com) and log in with GitHub.
2. Click **New > Web Service** and select your `Customer-Purchase-Prediction` repository.
3. Use the following settings:
   - **Build Command**: `pip install -r requirements.txt && python main.py`
   - **Start Command**: `python app.py`
4. Click **Create Web Service**. 
5. Note your new live API URL (e.g., `https://your-api-name.onrender.com`).

---

## 4. Hosting the Web Frontend (GitHub Pages)

Because the frontend is built purely with HTML, CSS, and JavaScript, you can host it completely for free using **GitHub Pages**.

### Step 4.1: Connect Frontend to Live API
Open `frontend/app.js` and change the `API_URL` at the top of the file to match the URL you got from Render in Step 3.
```javascript
// Change this:
// const API_URL = 'http://localhost:5000/predict';

// To this:
const API_URL = 'https://your-api-name.onrender.com/predict';
```

Commit and push this change to GitHub:
```bash
git add frontend/app.js
git commit -m "Update API URL for production"
git push origin main
```

### Step 4.2: Enable GitHub Pages
1. Go to your repository page on GitHub.
2. Click the **Settings** tab.
3. On the left sidebar, click on **Pages**.
4. Under **Build and deployment**, ensure the Source is set to **Deploy from a branch**.
5. Select the `main` branch, choose the `/ (root)` folder, and click **Save**.

### Step 4.3: View Your Live App
It may take a minute or two for GitHub to build the page. Once it's done, your interactive AI frontend will be live on the internet! 

You can access it at:
`https://YOUR_USERNAME.github.io/Customer-Purchase-Prediction/frontend/index.html`
