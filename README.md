# 📊 Ad Campaign Analyzer Dashboard

An interactive digital marketing command center built with **Streamlit**, **Pandas**, and **Plotly** to evaluate social media advertising performance across Facebook, Instagram, Pinterest, and Twitter.

---

## 🌟 Overview

The **Ad Campaign Analyzer Dashboard** empowers digital marketers and growth strategists to analyze campaign metrics, evaluate return on investment (ROI), track click-through rates (CTR), and optimize ad spend allocation.

### Key Features
* **📊 Overview View**: Executive KPI metrics (Total Spend, Clicks, Conversions, Average ROI, Conversion Rate) and interactive Spend vs. Conversions bubble charts.
* **📱 Platform Comparison View**: Side-by-side performance comparison across advertising platforms (Facebook, Instagram, Pinterest, Twitter) with spend vs. ROI breakdown tables.
* **📋 Campaign Details View**: Searchable, multi-attribute campaign table with real-time text searching and one-click CSV data export.
* **📈 Time Series View**: Longitudinal trend charts tracking spend, click volume, and ROI performance over time.
* **🎯 Global Sidebar Filters**: Interactive filtering by Date Range, Advertising Channel, Target Audience, and Campaign Goal across all dashboard views.

---

## 📁 Repository Structure

```text
.
├── app.py                             # Main Streamlit dashboard application
├── requirements.txt                   # Python dependencies list
├── README.md                          # Project documentation and setup guide
└── social_media_advertising_sample.csv # Sample campaign dataset
```

---

## 🚀 Quickstart & Setup Guide

### 1. Prerequisites
Ensure you have **Python 3.9+** installed on your system. You can check your Python version by running:

```bash
python --version
# or
python3 --version
```

### 2. Clone the Repository
Clone this repository to your local computer:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY-NAME.git
cd YOUR-REPOSITORY-NAME
```

### 3. Create a Virtual Environment (Recommended)

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

### 4. Install Dependencies
Install all required Python packages using `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## 🖥️ How to Execute the Dashboard

To start the Streamlit web app, run the following command in your terminal:

```bash
streamlit run app.py
```

Once executed, Streamlit will automatically launch the dashboard in your default web browser at:
`http://localhost:8501`

---

## 📊 Dataset Specifications

The dashboard consumes `social_media_advertising_sample.csv` containing performance records with the following core metrics:
* **`Campaign_ID`**: Unique campaign reference identifier.
* **`Date`**: Execution date.
* **`Channel_Used`**: Facebook, Instagram, Pinterest, or Twitter.
* **`Campaign_Goal`**: Brand Awareness, Lead Generation, Sales, or App Installs.
* **`Target_Audience`**: Age bracket demographics (`18-25`, `26-35`, `36-45`, `46-55`).
* **`Acquisition_Cost`**: Campaign cost formatted as currency (`$`).
* **`Clicks` / `Impressions`**: Raw engagement figures.
* **`Conversion_Rate`**: Probability ratio of user conversion.
* **`ROI`**: Multiplier representing return on investment.

---

## 🛠️ Built With

* **[Streamlit](https://streamlit.io/)**: Fast web application framework.
* **[Pandas](https://pandas.pydata.org/)**: Data cleaning, manipulation, and metrics derivation.
* **[Plotly Express](https://plotly.com/python/)**: Interactive visualizations and charts.

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
