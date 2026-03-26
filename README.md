# Heart Disease Classification Project

This project provides a comprehensive solution for heart disease risk assessment, featuring a **FastAPI** backend, a **Streamlit** frontend, and a **Random Forest** machine learning model for prediction. 

## 🩺 Project Overview

The primary goal of this application is to assist in predicting the likelihood of heart disease in patients based on a set of clinical features such as age, cholesterol, maximum heart rate, and more. 

### Key Features:
*   **Predictive Inference**: Real-time heart disease risk assessment with confidence scoring.
*   **User-Friendly Interface**: An interactive Streamlit dashboard for easy clinical data entry.
*   **Data Persistence**: Automatic logging of user inputs and predictions into a localized JSON file (`heart.json`).
*   **Containerized Deployment**: Fully Dockerized for easy setup and deployment across environments.

---

## 🏗️ System Architecture

The application follows a standard client-server architecture:

1.  **Frontend (Streamlit)**: Collects clinical data from the user through an intuitive web form. It communicates with the backend via REST API calls.
2.  **Backend (FastAPI)**: Receives clinical data, validates it using Pydantic, performs preprocessing, and executes model inference.
3.  **Machine Learning Model**: A trained **Random Forest Classifier** that processes clinical inputs and outputs a binary classification (risk vs. no-risk) along with a confidence level.
4.  **Storage**: A simple but effective JSON-based storage for logging all user-submitted data and the corresponding results.

---

## ⚡ FastAPI Logic & API Workflow

The backend is built with FastAPI, prioritizing performance and automatic data validation.

### 1. Pydantic Validation & Preprocessing
Data integrity is maintained using Pydantic schemas (`schema/user_input.py`). 
- **Validation**: Ensures that all required clinical fields are present and conform to expected types (integer, float).
- **Categorical Mapping**: The schema includes a `preprocess` method that converts categorical strings (e.g., 'Male'/'Female', 'Chest Pain Type') into numerical formats required by the Scikit-learn model.

### 2. Inference Logic
When a `/predict` request arrives:
- The backend loads the trained **Random Forest model** (`model/random_forest_model.pkl`).
- It applies the same data scaling and transformations as used during the training phase.
- It returns a prediction result (1 for Heart Disease, 0 for No Disease) and the probability score.

### 3. Data Persistence
To enable continuous monitoring and potential future retraining, every prediction is persisted to `heart.json`. The logic ensures:
- Safe appending of new records.
- Proper handling of the JSON list structure.
- Tracking of both original customer inputs and the predicted results.

---

## 🧠 Machine Learning Model Selection

A meticulous model selection process was conducted (documented in `Heart_Disease.ipynb`). Several classification algorithms were evaluated on the clinical dataset:

| Model | Training Accuracy | Testing Accuracy |
| :--- | :--- | :--- |
| Logistic Regression | ~84% | ~84% |
| Decision Tree Classifier | ~87% | ~83% |
| Support Vector Machine (SVM) | ~85% | ~84% |
| Neural Network (Keras) | ~85.5% | ~84.7% |
| **Random Forest (Final Model)** | **89.7%** | **87.8%** |

**Why Random Forest?**
Random Forest was chosen for the final deployment because it demonstrated the highest testing accuracy and best generalization performance, effectively handling the complexities and features of the clinical dataset without overfitting.

---

## ☁️ Deployment (AWS EC2)

The project is designed to be easily deployed to an AWS EC2 instance.

### Steps to Deploy:
1.  **Launch Instance**: Use an Ubuntu 22.04 LTS instance (t2.medium or larger recommended).
2.  **Configure Security Group**: Open inbound ports:
    *   `8000`: FastAPI Backend
    *   `8501`: Streamlit Frontend
3.  **Setup Environment**:
    ```bash
    sudo apt-get update
    sudo apt install docker.io -y
    sudo systemctl start docker
    ```
4.  **Clone & Run**:
    ```bash
    git clone <your-repo-url>
    cd heart-disease-classification
    docker build -t heart-disease-app .
    docker run -p 8000:8000 -p 8501:8501 heart-disease-app
    ```

---

## 🛠️ Technologies Used

- **Frameworks**: FastAPI, Streamlit
- **ML Libraries**: Scikit-Learn, Pandas, NumPy, Joblib, TensorFlow (for evaluation)
- **Validation**: Pydantic
- **Containerization**: Docker
- **Server**: Uvicorn

---

## 🚀 Local Installation

If you prefer to run it locally without Docker:

1.  **Create a Virtual Environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Applications**:
    - Backend: `uvicorn app:app --host 0.0.0.0 --port 8000`
    - Frontend: `streamlit run streamlit_app.py --server.port 8501 --server.address 0.0.0.0`
