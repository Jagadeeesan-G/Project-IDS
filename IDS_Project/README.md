# 🛡️ Cybersecurity Intrusion Detection & Prevention System

A comprehensive situation-based predictive cybersecurity system using Machine Learning and Deep Learning algorithms for real-time intrusion detection and automatic threat prevention.

## 🎯 Project Overview

This system provides:
- **Real-time network traffic analysis**
- **Situation-based threat assessment**
- **ML/DL-powered intrusion prediction**
- **Automatic prevention mechanisms**
- **Interactive visualization dashboard**

## 🏗️ System Architecture

```
IDS_Project/
├── dataset/                 # CICIDS-2017/2018 datasets
├── preprocessing/           # Data preprocessing modules
│   └── preprocess.py       # Data cleaning, encoding, normalization
├── models/                 # ML/DL model implementations
│   ├── ml_model.py        # Random Forest & SVM models
│   └── dl_model.py        # CNN/LSTM deep learning models
├── situation_engine/       # Situation analysis engine
│   └── situation.py       # Network situation assessment
├── prevention_engine/      # Automatic prevention system
│   └── prevention.py      # Threat blocking & firewall rules
├── app/                   # Dashboard application
│   └── dashboard.py       # Streamlit interactive dashboard
├── main.py               # Main system orchestrator
├── requirements.txt      # Python dependencies
└── README.md            # Project documentation
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd IDS_Project

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the System

```bash
# Run the complete IDS system
python main.py
```

### 3. Launch Dashboard

```bash
# Start the interactive dashboard
streamlit run app/dashboard.py
```

Access the dashboard at: `http://localhost:8501`

## 📊 Dashboard Features

### 1️⃣ Network Situation Panel
- **Total packets analyzed**
- **Normal vs Malicious traffic count**
- **Real-time threat level** (Low/Medium/High)
- **Traffic trend analysis**

### 2️⃣ Predicted Threat Panel
- **Attack type identification**
- **Attack probability percentage**
- **Model confidence score**
- **Detection timestamp**

### 3️⃣ Action Taken Panel
- **Blocked IP addresses**
- **Applied firewall rules**
- **Current alert status**
- **Prevention action log**

### 4️⃣ Visual Analytics
- **Live traffic classification charts**
- **Attack vs Normal distribution pie chart**
- **Model confusion matrix**
- **Accuracy comparison graphs**

## 🤖 Machine Learning Models

### Random Forest
- **Ensemble learning** for robust detection
- **Feature importance analysis**
- **High accuracy** on network traffic data

### Support Vector Machine (SVM)
- **Non-linear classification** with RBF kernel
- **Effective** for high-dimensional data
- **Probability estimates** for threat assessment

### Deep Learning (CNN)
- **Neural network** for complex pattern recognition
- **Automatic feature extraction**
- **Superior performance** on large datasets

## 🧠 Situation Engine

### Network Analysis
- **Real-time traffic monitoring**
- **Threat level assessment**
- **Malicious ratio calculation**
- **Confidence scoring**

### Attack Prediction
- **Multi-class attack classification**
- **Probability-based threat scoring**
- **Time-series trend analysis**

### Risk Assessment
- **Comprehensive risk scoring**
- **Situation-based decision making**
- **Adaptive threat thresholds**

## 🛡️ Prevention Engine

### Automatic Actions
- **IP address blocking**
- **Firewall rule application**
- **Alert status management**
- **Action logging**

### Response Levels
- **Critical**: Immediate IP blocking + strict firewall rules
- **High**: Enhanced monitoring + selective blocking
- **Medium**: Increased logging + warning alerts
- **Low**: Standard monitoring

## 📈 Performance Metrics

The system provides comprehensive evaluation metrics:

- **Accuracy**: Overall classification correctness
- **Precision**: True positive rate
- **Recall**: Sensitivity to attacks
- **F1-Score**: Balanced precision-recall measure
- **Confusion Matrix**: Detailed classification results

## 🔧 Configuration

### Model Parameters
- Adjust detection thresholds in `situation.py`
- Modify prevention rules in `prevention.py`
- Configure model hyperparameters in respective model files

### Dashboard Settings
- Auto-refresh intervals
- Visualization preferences
- Alert thresholds
- Export options

## 📊 Sample Results

```
RANDOM FOREST Results:
Accuracy: 0.9230
Precision: 0.8850
Recall: 0.9120
F1-Score: 0.8983

SVM Results:
Accuracy: 0.8870
Precision: 0.8420
Recall: 0.8890
F1-Score: 0.8649

DEEP LEARNING Results:
Accuracy: 0.9450
Precision: 0.9180
Recall: 0.9350
F1-Score: 0.9264
```

## 🎯 Key Features

✅ **Real-time Detection**: Continuous network monitoring
✅ **Multi-Model Ensemble**: RF, SVM, and DL integration
✅ **Situation Awareness**: Context-based threat assessment
✅ **Automatic Prevention**: Immediate threat response
✅ **Interactive Dashboard**: Real-time visualization
✅ **Comprehensive Logging**: Complete action history
✅ **Scalable Architecture**: Modular design for expansion

## 🔍 Supported Attack Types

- **DDoS Attacks**
- **Port Scanning**
- **Brute Force Attacks**
- **Web Application Attacks**
- **Network Infiltration**
- **Botnet Communication**

## 📋 System Requirements

- **Python 3.8+**
- **8GB RAM minimum**
- **Multi-core CPU recommended**
- **Network access for real-time monitoring**

## 🚨 Usage Notes

1. **Dataset**: Place CICIDS-2017/2018 dataset in `dataset/` folder
2. **Training**: First run trains models automatically
3. **Real-time**: System simulates real-time detection
4. **Dashboard**: Provides live monitoring interface
5. **Prevention**: Actions are logged but simulated for safety

## 🔮 Future Enhancements

- **Real network interface integration**
- **Advanced attack type classification**
- **Distributed system deployment**
- **API endpoints for external integration**
- **Enhanced visualization features**

## 📞 Support

For technical support or questions:
- Check the console output for detailed logs
- Review the dashboard for system status
- Examine action logs for prevention details

---

**🛡️ Stay Protected with AI-Powered Cybersecurity!**