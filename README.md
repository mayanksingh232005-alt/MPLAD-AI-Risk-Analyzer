# MPLAD AI Risk Analyzer

An ML-powered anomaly detection system designed to analyze MPLAD fund allocation patterns, identify statistically unusual records, and support data-driven review.

<p align="center">

**Live Demo:** https://mplad-ai-risk-analyzer-f4aib8gt9nsaam9wmuh5jg.streamlit.app

**GitHub Repository:** https://github.com/mayanksingh232005-alt/MPLAD-AI-Risk-Analyzer

</p>

## Overview

The MPLAD AI Risk Analyzer uses machine learning to examine fund allocation records and flag unusual statistical patterns.

It converts model outputs into easy-to-understand risk scores and risk categories, helping users identify records that may require further examination.

**Important:** An anomaly is a statistical observation, not proof of fraud, corruption, or wrongdoing. All flagged records require human verification.

## Key Features

- Upload allocation datasets in Excel or CSV format.
- Automatic data cleaning and preprocessing.
- Machine learning-based anomaly detection.
- Risk scoring on a 0–100 scale.
- Low, Medium, and High risk classification.
- Risk distribution visualization.
- Identification of unusual allocation records.
- Complete analysis table.
- Downloadable CSV analysis report.

## Machine Learning Approach

The project uses **Isolation Forest**, an unsupervised machine learning algorithm for anomaly detection.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Isolation Forest |
| Number of estimators | 200 |
| Contamination | 0.10 |
| Random state | 42 |
| Scaling | StandardScaler |

### Features Used

**Categorical features**
- State
- Elected/Nominated

**Numerical features**
- Allocated Amount
- Term Start Year
- Term End Year

### Risk Classification

| Risk Score | Risk Level |
|---|---|
| 0–39 | Low Risk |
| 40–69 | Medium Risk |
| 70–100 | High Risk |

The model's anomaly prediction is mapped as:
- `-1` – Anomaly / Unusual Record
- `1` – Normal Record

## Project Workflow

1. Upload the dataset.
2. Read Excel or CSV data.
3. Clean and validate the records.
4. Prepare numerical and categorical features.
5. Encode categorical variables.
6. Scale model inputs.
7. Apply the trained Isolation Forest model.
8. Identify unusual records.
9. Generate risk scores and classifications.
10. Display results and export the analysis report.

## Technology Stack

- **Programming Language:** Python
- **Web Framework:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Model Serialization:** Joblib
- **Dataset Support:** Excel and CSV
- **Deployment:** Streamlit Community Cloud

## Project Structure

```text
MPLAD-AI-Risk-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── Allocated Limit for Honble MPs.xlsx
├── mplad_anomaly_model.pkl
├── mplad_scaler.pkl
├── mplad_model_features.pkl
│
├── colabnotebookcode.ipynb
├── SIH Presentation ppt.ppt
├── project pdf.pdf
└── sih video (1).mp4
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/mayanksingh232005-alt/MPLAD-AI-Risk-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd MPLAD-AI-Risk-Analyzer
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## Live Application

Try the deployed application:

https://mplad-ai-risk-analyzer-f4aib8gt9nsaam9wmuh5jg.streamlit.app

## Project Resources

- **Source Code:** https://github.com/mayanksingh232005-alt/MPLAD-AI-Risk-Analyzer
- **Live Demo:** https://mplad-ai-risk-analyzer-f4aib8gt9nsaam9wmuh5jg.streamlit.app

The repository also contains the project presentation, documentation, demonstration video, and model training notebook.

## Future Improvements

- Explainable AI for understanding why a record is flagged.
- Historical allocation trend analysis.
- Interactive geographical risk visualization.
- Improved anomaly detection and model evaluation.
- More detailed record-level insights.

## Developed For

**Smart India Hackathon (SIH) 2026**

## Author

**Mayank Singh**

GitHub: https://github.com/mayanksingh232005-alt


---

## Application Screenshots

### Homepage
![MPLAD AI Risk Analyzer Homepage](Homepage.png)

### Dataset Overview
![Dataset Overview](dataset.png)

### Analysis Results
![Analysis Results](results.png)

---

## Live Demo

[Launch MPLAD AI Risk Analyzer](https://mplad-ai-risk-analyzer-f4aib8gt9nsaam9wmuh5jg.streamlit.app)

