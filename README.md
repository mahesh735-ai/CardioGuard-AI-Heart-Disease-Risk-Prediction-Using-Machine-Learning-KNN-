# CardioGuard-AI-Heart-Disease-Risk-Prediction-Using-Machine-Learning-KNN-
🫀 CardioGuard AI | Heart Disease Risk Screening — A Streamlit-based ML application powered by a K-Nearest Neighbors (KNN) model. 🩺 Evaluates 11 clinical features, applies preprocessing, and generates estimated cardiovascular risk scores with an interactive screening report. ⚕️ Built with Python &amp; Scikit-learn.

<div align="center">

# 🫀 CardioGuard AI — Heart Disease Prediction

**An end-to-end machine learning project that screens for heart disease risk from clinical biomarkers, deployed as an interactive Streamlit web app.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-KNN-orange?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![Accuracy](https://img.shields.io/badge/Accuracy-88.6%25-brightgreen)
![F1](https://img.shields.io/badge/F1--Score-0.90-brightgreen)

### 🚀 [**Live Demo → Open the App**](YOUR_STREAMLIT_APP_LINK_HERE)

<!-- Replace YOUR_STREAMLIT_APP_LINK_HERE with your deployed URL, e.g. https://your-app-name.streamlit.app -->

</div>

---

## 📌 Table of Contents

- [Problem Statement](#-problem-statement)
- [Live Demo](#-live-demo)
- [Dataset](#-dataset)
- [Project Workflow](#-project-workflow)
- [Model Results](#-model-results)
- [Key Insights from EDA](#-key-insights-from-eda)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Run Locally](#-run-locally)
- [How the App Works](#-how-the-app-works)
- [Future Improvements](#-future-improvements)
- [Disclaimer](#-disclaimer)
- [Author](#-author)

---

## 🎯 Problem Statement

Heart disease is one of the leading causes of death worldwide, and early detection greatly improves patient outcomes. This project builds a **binary classification model** that predicts whether a patient has heart disease from 11 clinical and physiological features such as age, blood pressure, cholesterol, and exercise response.

---

## 🌐 Live Demo

| | |
|---|---|
| **Deployed App** | 🔗 [YOUR_STREAMLIT_APP_LINK_HERE](YOUR_STREAMLIT_APP_LINK_HERE) |

### Screenshots

<!-- Add screenshots to an `assets/` folder and update the paths below -->

| Input Form | Prediction Report |
|:---:|:---:|
| ![Input form](assets/app_input.png) | ![Prediction result](assets/app_result.png) |

---

## 📊 Dataset

- **Records:** 918 patients
- **Features:** 11 input features + 1 target (`HeartDisease`)
- **Types:** 6 numerical, 5 categorical
- **Missing values / duplicates:** none (but see the zero-value note below)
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

> **Data quality note:** `RestingBP` and `Cholesterol` contain `0` values, which are physiologically impossible and represent missing readings. These are imputed with the mean of the valid (non-zero) training values.

---

## 🔄 Project Workflow

```
Raw Data → EDA → Train/Test Split → Zero Imputation → One-Hot Encoding
        → Standard Scaling → Train 5 Models → Compare → Save Best (KNN) → Streamlit App
```

1. **Exploratory Data Analysis**: distributions, class balance, categorical vs target plots, correlation heatmap.
2. **Split first, then preprocess**: stratified 80/20 split (`random_state=42`) before any transformation, so that **no information leaks from the test set**.
3. **Zero imputation**: mean of non-zero values, computed on `X_train` only and applied to both splits.
4. **Encoding**: one-hot encoding with `drop_first=True`; test columns aligned to the training columns.
5. **Scaling**: `StandardScaler` fitted on training data only (essential for distance-based models like KNN).
6. **Model comparison**: five classifiers trained and evaluated on the same split.
7. **Deployment**: KNN model, scaler, feature columns, and imputation means saved with `joblib` and served through Streamlit.

---

## 🏆 Model Results

| Rank | Model | Accuracy | F1 Score |
|:---:|:---|:---:|:---:|
| 🥇 | **K-Nearest Neighbors** | **0.8859** | **0.8986** |
| 🥈 | Logistic Regression | 0.8804 | 0.8922 |
| 🥉 | SVM (RBF Kernel) | 0.8641 | 0.8804 |
| 4 | Naive Bayes | 0.8696 | 0.8788 |
| 5 | Decision Tree | 0.7554 | 0.7692 |

**KNN** (`n_neighbors=5`, Euclidean distance, uniform weights) was selected because it achieved the best F1 score and is deployed in the app.

---

## 💡 Key Insights from EDA

- **Age:** patients with heart disease tend to be older (median ~57–58 vs ~51–52 for healthy patients).
- **Sex:** males show a much higher count of heart disease cases than females in this dataset.
- **Strongest correlations with the target:** `Oldpeak` (+0.40) and `Age` (+0.28) are positive, while `MaxHR` (−0.40) is negative.
- **Weak linear signals:** `Cholesterol` (0.09) and `RestingBP` (0.12) are weak on their own, so categorical features such as chest pain type and ST slope play an important role.

---

## 🛠 Tech Stack

| Category | Tools |
|:---|:---|
| Language | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | scikit-learn |
| Model Persistence | Joblib |
| Web App & Deployment | Streamlit, Streamlit Community Cloud |

---

## 📁 Project Structure

```
├── app.py                          # Streamlit web application
├── HeartDisease_Cls_PROJECT.ipynb  # EDA, preprocessing, model training & comparison
├── KNN_heart.pkl                   # Trained KNN model
├── scaler.pkl                      # Fitted StandardScaler
├── columns.pkl                     # Feature column order used in training
├── imputation_means.pkl            # Training means for RestingBP & Cholesterol
├── requirements.txt                # Python dependencies
├── assets/                         # App screenshots for this README
└── README.md
```

> **Dataset:** `heart.csv` (Heart Failure Prediction dataset). Add it to the repo or download it from its source before re-running the notebook.

---

## ⚙️ Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

**2. Create a virtual environment (recommended)**

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Launch the app**

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## 🧠 How the App Works

1. The user enters 11 clinical inputs through a grouped form (profile, vitals and labs, ECG and stress metrics).
2. If `RestingBP` or `Cholesterol` is entered as `0` (unrecorded), the app **auto-imputes** the training mean.
3. Inputs are one-hot encoded, aligned to the saved training columns, and scaled with the saved scaler.
4. The KNN model returns a class prediction and a risk probability.
5. The app displays a color-coded risk report with a recommended action and a vitals snapshot.

---

## 🔮 Future Improvements

- Hyperparameter tuning (`GridSearchCV`) and cross-validation for more robust estimates
- Try ensemble models (Random Forest, XGBoost) and compare against KNN
- Add ROC-AUC, precision, recall and a confusion matrix, since recall matters in medical screening
- Add model explainability (SHAP) to show which features drive each prediction
- Wrap preprocessing and model in a single scikit-learn `Pipeline`

---

## ⚠️ Disclaimer

CardioGuard AI is an **educational decision-support prototype**. It is trained on a small public dataset and **does not replace professional medical diagnosis**. Always consult a qualified healthcare professional for medical decisions.

---

## 👨‍💻 Author

**Mahesh Thakare**

- GitHub: [@YOUR_GITHUB_USERNAME](https://github.com/YOUR_GITHUB_USERNAME)
- LinkedIn: [Your LinkedIn](https://www.linkedin.com/in/YOUR_LINKEDIN)
- Email: your.email@example.com

⭐ If you found this project useful, consider giving it a star!
