# CardioGuard-AI-Heart-Disease-Risk-Prediction-Using-Machine-Learning-KNN-
🫀 CardioGuard AI | Heart Disease Risk Screening — A Streamlit-based ML application powered by a K-Nearest Neighbors (KNN) model. 🩺 Evaluates 11 clinical features, applies preprocessing, and generates estimated cardiovascular risk scores with an interactive screening report. ⚕️ Built with Python &amp; Scikit-learn.

# CardioGuard AI — Heart Disease Risk Prediction

**An end-to-end machine learning project that screens for heart disease risk using clinical and physiological features. The application is built with Python and deployed as an interactive Streamlit web app.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-KNN-orange?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![Accuracy](https://img.shields.io/badge/Accuracy-88.6%25-brightgreen)
![F1 Score](https://img.shields.io/badge/F1--Score-0.90-brightgreen)

**Live Application:** [CardioGuard AI — Open App](https://cardioguard-ai-heart-risk-mt.streamlit.app/)

---

## Table of Contents

- [Problem Statement](#problem-statement)
- [Live Demo](#live-demo)
- [Dataset](#dataset)
- [Project Workflow](#project-workflow)
- [Model Results](#model-results)
- [Key Insights from EDA](#key-insights-from-eda)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Run Locally](#run-locally)
- [How the App Works](#how-the-app-works)
- [Future Improvements](#future-improvements)
- [Disclaimer](#disclaimer)
- [Author](#author)

---

## Problem Statement

Heart disease is one of the leading causes of death worldwide, and early detection can help improve patient outcomes.

This project builds a **binary classification model** to predict the presence of heart disease using 11 clinical and physiological features, including age, blood pressure, cholesterol, and exercise response.

The trained model is integrated into a Streamlit application that allows users to enter clinical parameters and view an estimated risk prediction.

---

## Live Demo

The application is deployed using Streamlit Community Cloud.

**Application URL:**  
https://cardioguard-ai-heart-risk-mt.streamlit.app/

### Application Screenshots

Add screenshots to the `assets/` folder and update the paths below.

| Input Form | Prediction Report |
|:---:|:---:|
| ![Input form](assets/app_input.png) | ![Prediction result](assets/app_result.png) |

---

## Dataset

- **Records:** 918 patients
- **Features:** 11 input features + 1 target (`HeartDisease`)
- **Types:** 6 numerical, 5 categorical
- **Missing values / duplicates:** None (but see the zero-value note below)
- **Target:** `1` = heart disease present, `0` = normal

| Feature | Type | Description |
|:---|:---|:---|
| `Age` | Numerical | Age in years |
| `Sex` | Categorical | `M` / `F` |
| `ChestPainType` | Categorical | `TA` Typical Angina, `ATA` Atypical Angina, `NAP` Non-Anginal Pain, `ASY` Asymptomatic |
| `RestingBP` | Numerical | Resting blood pressure (mm Hg) |
| `Cholesterol` | Numerical | Serum cholesterol (mg/dl) |
| `FastingBS` | Binary | `1` if fasting blood sugar > 120 mg/dl, else `0` |
| `RestingECG` | Categorical | `Normal`, `ST` (ST-T wave abnormality), `LVH` (left ventricular hypertrophy) |
| `MaxHR` | Numerical | Maximum heart rate achieved (bpm) |
| `ExerciseAngina` | Categorical | `Y` / `N` |
| `Oldpeak` | Numerical | ST depression induced by exercise relative to rest |
| `ST_Slope` | Categorical | `Up`, `Flat`, `Down` |
| `HeartDisease` | Target | `1` = disease, `0` = normal |

> **Data quality note:** `RestingBP` and `Cholesterol` contain `0` values, which are physiologically impossible and represent missing readings. These are imputed using the mean of valid (non-zero) training values.

---

## Project Workflow

```text
Raw Data → EDA → Train/Test Split → Zero Imputation
         → One-Hot Encoding → Standard Scaling
         → Train 5 Models → Model Comparison
         → Save Best Model (KNN) → Streamlit Deployment
```

1. **Exploratory Data Analysis:** Analyzed distributions, class balance, categorical features, target relationships, and correlation patterns.
2. **Train-Test Split:** Used a stratified 80/20 split (`random_state=42`) before preprocessing to prevent data leakage.
3. **Zero Imputation:** Calculated the mean of non-zero values using training data and applied it to both training and test sets.
4. **Encoding:** Applied one-hot encoding with `drop_first=True` and aligned test columns with training columns.
5. **Scaling:** Used `StandardScaler`, fitted only on training data. This is important for distance-based algorithms such as KNN.
6. **Model Comparison:** Trained and evaluated five classification models using the same data split.
7. **Deployment:** Saved the KNN model, scaler, feature columns, and imputation means using Joblib and integrated them into the Streamlit application.

---

## Model Results

| Rank | Model | Accuracy | F1 Score |
|:---:|:---|:---:|:---:|
| 1 | **K-Nearest Neighbors** | **0.8859** | **0.8986** |
| 2 | Logistic Regression | 0.8804 | 0.8922 |
| 3 | SVM (RBF Kernel) | 0.8641 | 0.8804 |
| 4 | Naive Bayes | 0.8696 | 0.8788 |
| 5 | Decision Tree | 0.7554 | 0.7692 |

**K-Nearest Neighbors (KNN)** was selected because it achieved the best F1 score among the evaluated models.

Model configuration:
- `n_neighbors = 5`
- Distance metric: Euclidean
- Weights: Uniform

---

## Key Insights from EDA

- **Age:** Patients with heart disease tend to be older (median approximately 57–58 compared with 51–52 for healthy patients).
- **Sex:** Males show a higher count of heart disease cases than females in this dataset.
- **Strongest correlations with the target:** `Oldpeak` (+0.40) and `Age` (+0.28) are positively correlated, while `MaxHR` (-0.40) is negatively correlated.
- **Weak linear signals:** `Cholesterol` (0.09) and `RestingBP` (0.12) show relatively weak individual correlations. Categorical features such as chest pain type and ST slope also contribute to the model.

---

## Tech Stack

| Category | Tools |
|:---|:---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | scikit-learn |
| Model Persistence | Joblib |
| Web Application | Streamlit |
| Deployment | Streamlit Community Cloud |

---

## Project Structure

```text
├── app.py                          # Streamlit web application
├── HeartDisease_Cls_PROJECT.ipynb  # EDA, preprocessing, model training and comparison
├── KNN_heart.pkl                   # Trained KNN model
├── scaler.pkl                      # Fitted StandardScaler
├── columns.pkl                     # Feature column order used in training
├── imputation_means.pkl            # Training means for RestingBP and Cholesterol
├── requirements.txt                # Python dependencies
├── assets/                         # Application screenshots
└── README.md
```

> **Dataset:** `heart.csv` (Heart Failure Prediction dataset). Add it to the repository or download it from its source before rerunning the notebook.

---

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## How the App Works

1. Users enter 11 clinical inputs through a grouped form covering profile details, vitals, laboratory results, ECG, and stress metrics.
2. If `RestingBP` or `Cholesterol` is entered as `0`, the application automatically imputes the corresponding training mean.
3. Input features are one-hot encoded, aligned with the saved training columns, and scaled using the saved scaler.
4. The trained KNN model generates a class prediction and estimated probability.
5. The application displays a color-coded screening report with a suggested next step and a summary of the entered clinical parameters.

---

## Future Improvements

- Hyperparameter tuning using `GridSearchCV` and cross-validation.
- Evaluate ensemble models such as Random Forest and XGBoost.
- Add ROC-AUC, precision, recall, and confusion matrix analysis.
- Implement SHAP-based model explainability.
- Integrate preprocessing and model prediction into a single scikit-learn Pipeline.

---

## Disclaimer

CardioGuard AI is an **educational decision-support prototype** trained on a public dataset. Its predictions are not a substitute for professional medical diagnosis or clinical evaluation.

The displayed risk probability is a model output and should not be interpreted as a clinically calibrated estimate. Always consult a qualified healthcare professional for medical decisions.

---

## Author

**Mahesh Thakare**

- GitHub: [@mahesh735-ai](https://github.com/mahesh735-ai)
- LinkedIn: [Your LinkedIn Profile](www.linkedin.com/in/mahesh-thakare-75817b2a7)
- Email: your.email@example.com

