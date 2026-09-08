# LbCDA - Telecom Call Drop and QoS Prediction

## Overview

LbCDA is a machine learning-based telecom analytics project designed to predict network performance and identify potential call quality issues.

The project provides two prediction systems:

1. Call Drop Prediction
2. QoS (Quality of Service) Prediction

The application uses machine learning models to analyze telecom network parameters and provide predictions through an interactive Streamlit interface.

## Problem Statement

Telecommunication networks generate large amounts of data related to network type, signal quality, location, mobility, operator performance, and other network conditions.

Poor network conditions can result in:

- Call drops
- Poor voice quality
- Reduced Quality of Service
- Unstable network performance
- Poor user experience

Traditional monitoring methods may not always identify potential network problems before they affect users.

Therefore, there is a need for a machine learning-based solution that can analyze network-related data and predict call drop conditions and QoS levels.

## Objectives

The main objectives of the project are:

- To develop a machine learning model for Call Drop Prediction.
- To develop a machine learning model for QoS Prediction.
- To analyze important telecom network parameters.
- To perform data preprocessing and feature engineering.
- To identify patterns associated with poor network performance.
- To provide prediction probabilities for better understanding of model confidence.
- To build an interactive and user-friendly prediction interface using Streamlit.
- To create a deployable machine learning application for telecom network analysis.

## Solution

The proposed solution uses machine learning models to analyze telecom network data and generate predictions.

### 1. Call Drop Prediction

The Call Drop Prediction model uses telecom information such as:

- Operator
- Network Type
- Travelling Status
- Rating
- Latitude
- Longitude
- State
- Operator-Network combinations
- Travel-Network combinations
- State-Network combinations
- Frequency-based features

Feature engineering is performed to create additional network-related information such as geographic buckets, operator-network combinations, travel flags, rating groups, and frequency-encoded features.

The model predicts the call quality category and provides prediction probabilities.

### 2. QoS Prediction

The QoS Prediction model analyzes network and signal-related parameters such as:

- Speed
- Operator
- Cell ID
- Network Mode
- RSRQ
- SNR
- CQI
- RSSI
- Uplink Bitrate
- State
- NR RSRP
- NR RSRQ
- Serving Cell Distance
- Transport Mode

Additional features are generated to capture signal quality, mobility impact, signal stability, uplink quality, and network congestion.

The QoS model predicts the corresponding QoS category and provides probability scores for each class.

## Machine Learning Workflow

The overall workflow of the project is:

1. Data Collection
2. Data Cleaning
3. Missing Value Handling
4. Feature Engineering
5. Categorical Data Processing
6. Feature Scaling
7. Model Training
8. Model Evaluation
9. Model Serialization
10. Streamlit Application Development
11. Real-Time Prediction

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- CatBoost
- Joblib
- Streamlit
- Jupyter Notebook

## Project Structure

```text
LbCDA/
│
├── app.py
├── README.md
│
├── models/
│   ├── drop_call_model.pkl
│   ├── qos_model.pkl
│   ├── operator_freq.pkl
│   ├── state_freq.pkl
│   ├── op_net_freq.pkl
│   ├── qos_scaler.pkl
│   └── qos_label_encoders.pkl
│
├── Data.ipynb
├── Combined_Dataset.ipynb
└── datasets/
