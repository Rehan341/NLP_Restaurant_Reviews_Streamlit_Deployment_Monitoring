# NLP Restaurant Reviews Sentiment Analysis

An end-to-end **Natural Language Processing (NLP)** and **Machine Learning** project that performs sentiment analysis on restaurant reviews. This project includes:

* Text preprocessing using NLP techniques
* Sentiment classification using Machine Learning
* Model serialization using Joblib
* Interactive Streamlit web application
* Basic monitoring-ready deployment workflow

The application predicts whether a restaurant review is **Positive** or **Negative**.

---

# Project Overview

Customer reviews contain valuable insights about restaurant quality, service, and customer satisfaction. Manually analyzing thousands of reviews is time-consuming.

This project automates sentiment classification using NLP and Machine Learning techniques.

The trained model is deployed using **Streamlit**, allowing users to input restaurant reviews and instantly receive sentiment predictions.

---

# Features

* Restaurant review sentiment analysis
* NLP text preprocessing pipeline
* Machine Learning classification model
* Streamlit interactive web application
* Serialized ML pipeline using Joblib
* Monitoring-ready architecture
* Easy local deployment

---

# Machine Learning Workflow

```text
Restaurant Reviews Dataset
          ↓
Text Cleaning & Preprocessing
          ↓
Feature Extraction (TF-IDF / Vectorization)
          ↓
Model Training
          ↓
Model Evaluation
          ↓
Pipeline Serialization
          ↓
Streamlit Deployment
          ↓
Prediction & Monitoring
```

---

# Project Structure

```text
NLP Restaurant Reviews Streamlit Deployment Monitoring/
│
├── NLP_Restaurant_Reviews_Streanlit_Deployment_Monitoring.ipynb
├── WordEmbedding.ipynb
├── Streamlit_restaurant_monitoring_app.py
├── restaurant_sentiment_pipeline.joblib
├── Restaurant_Reviews.tsv
├── Reviews.csv
├── requirements.txt
└── README.md
```

---

# Dataset Information

The project uses restaurant review datasets containing customer feedback.

## Dataset Files

* `Restaurant_Reviews.tsv`
* `Reviews.csv`

## Dataset Columns

| Column | Description          |
| ------ | -------------------- |
| Review | Customer review text |
| Liked  | Sentiment label      |

### Sentiment Labels

| Label | Meaning         |
| ----- | --------------- |
| 1     | Positive Review |
| 0     | Negative Review |

---

# Technologies Used

## Programming Language

* Python

## Libraries & Frameworks

| Technology   | Purpose                    |
| ------------ | -------------------------- |
| Pandas       | Data processing            |
| NumPy        | Numerical operations       |
| Scikit-learn | Machine learning           |
| NLTK         | NLP preprocessing          |
| Regex        | Text cleaning              |
| Joblib       | Model serialization        |
| Streamlit    | Web application deployment |
| Matplotlib   | Data visualization         |
| Seaborn      | Statistical visualization  |

---

# NLP Preprocessing Steps

The following NLP preprocessing techniques are applied:

* Lowercase conversion
* Removal of punctuation
* Removal of special characters
* Tokenization
* Stopword removal
* Text normalization
* Feature vectorization

---

# Model Training

The machine learning model is trained on processed restaurant review data.

## Workflow

1. Load dataset
2. Clean text reviews
3. Convert text into numerical vectors
4. Train machine learning model
5. Evaluate model performance
6. Save trained pipeline

---

# Saved Model Pipeline

The trained model pipeline is stored as:

```text
restaurant_sentiment_pipeline.joblib
```

This allows:

* Fast predictions
* Reusability
* Easy deployment
* Production integration

---

# Streamlit Application

The project includes a Streamlit web application:

```text
Streamlit_restaurant_monitoring_app.py
```

## Application Features

* User-friendly interface
* Real-time sentiment prediction
* Interactive review input
* Instant prediction output
* Monitoring-ready workflow

---

# Installation Guide

## 1. Clone the Repository

```bash
git clone <repository-url>
```

## 2. Navigate to Project Folder

```bash
cd "NLP Restaurant Reviews Streamlit Deployment Monitoring"
```

## 3. Create Virtual Environment (Optional)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# Install Dependencies

Install all required libraries:

```bash
pip install -r requirements.txt
```

---

# Run Jupyter Notebook

Open Jupyter Notebook:

```bash
jupyter notebook
```

Then open:

```text
NLP_Restaurant_Reviews_Streanlit_Deployment_Monitoring.ipynb
```

---

# Run Streamlit Application

Run the Streamlit application using:

```bash
streamlit run Streamlit_restaurant_monitoring_app.py
```

After running the command, Streamlit will generate a local URL such as:

```text
http://localhost:8501
```

Open it in your browser.

---

# Example Predictions

| Review                                          | Prediction |
| ----------------------------------------------- | ---------- |
| "Amazing food and excellent service"            | Positive   |
| "Worst restaurant experience ever"              | Negative   |
| "The staff was friendly and food was delicious" | Positive   |
| "Food quality was poor"                         | Negative   |

---

# Evaluation Metrics

The model can be evaluated using:

* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix

---

# Monitoring Support

The deployment workflow is designed to support monitoring capabilities such as:

* Prediction logging
* Error tracking
* User interaction analysis
* Performance monitoring

This helps improve production reliability.

---

# Applications

This project can be used in:

* Restaurant review analysis
* Food delivery platforms
* Customer feedback systems
* Sentiment analytics dashboards
* Business intelligence systems

---

# Future Enhancements

Possible future improvements:

* Deep Learning models (LSTM, BERT)
* Multi-class sentiment analysis
* Cloud deployment
* Real-time analytics dashboard
* Advanced ML monitoring tools
* Multilingual review analysis

---

# Learning Outcomes

This project demonstrates:

* Natural Language Processing
* Text preprocessing
* Feature engineering
* Machine learning pipelines
* Streamlit deployment
* Production-ready workflow design

---

# Contributing

Contributions are welcome.

Steps:

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

---

# License

This project is intended for educational and learning purposes.

---

# Author

**Rehan Shaikh**

Machine Learning & NLP Enthusiast

---

# Support

Give this repository a ⭐ on GitHub and share it with others.
