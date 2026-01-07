import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import time

# Configure page
st.set_page_config(
    page_title="Cybersecurity IDS Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

class IDSDashboard:
    def __init__(self):
        self.initialize_session_state()
        
    def initialize_session_state(self):
        """Initialize session state variables"""
        if 'network_data' not in st.session_state:
            st.session_state.network_data = self.generate_mock_data()
        if 'threat_data' not in st.session_state:
            st.session_state.threat_data = self.generate_threat_data()
        if 'action_data' not in st.session_state:
            st.session_state.action_data = self.generate_action_data()
            
    def generate_mock_data(self):
        """Generate mock network data for demonstration"""
        np.random.seed(42)
        data = {
            'timestamp': pd.date_range(start='2024-01-01', periods=100, freq='H'),
            'total_packets': np.random.randint(1000, 5000, 100),
            'normal_packets': [],
            'malicious_packets': [],
            'threat_level': []
        }
        
        for total in data['total_packets']:
            malicious = np.random.randint(0, int(total * 0.3))
            normal = total - malicious
            data['normal_packets'].append(normal)
            data['malicious_packets'].append(malicious)
            
            ratio = malicious / total
            if ratio < 0.1:
                data['threat_level'].append('Low')
            elif ratio < 0.3:
                data['threat_level'].append('Medium')
            else:
                data['threat_level'].append('High')
                
        return pd.DataFrame(data)
        
    def generate_threat_data(self):
        """Generate mock threat prediction data"""
        attack_types = ['DDoS Attack', 'Port Scan', 'Brute Force', 'Web Attack', 'Normal Traffic']
        return {
            'attack_type': np.random.choice(attack_types),
            'probability': np.random.uniform(60, 95),
            'confidence': np.random.uniform(0.7, 0.95),
            'detection_time': datetime.now()
        }
        
    def generate_action_data(self):
        """Generate mock prevention action data"""
        return {
            'blocked_ips': [f"192.168.1.{i}" for i in np.random.randint(1, 255, 5)],
            'firewall_rules': np.random.randint(5, 15),
            'alert_status': np.random.choice(['Normal', 'Caution', 'Warning', 'Critical Alert'])
        }
        
    def render_header(self):
        """Render dashboard header"""
        st.title("🛡️ Cybersecurity Intrusion Detection & Prevention System")
        st.markdown("---")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("System Status", "🟢 Active", "Online")
        with col2:
            st.metric("Models Loaded", "3/3", "✅ Ready")
        with col3:
            st.metric("Last Update", datetime.now().strftime("%H:%M:%S"))
        with col4:
            if st.button("🔄 Refresh Data"):
                st.session_state.network_data = self.generate_mock_data()
                st.session_state.threat_data = self.generate_threat_data()
                st.session_state.action_data = self.generate_action_data()
                st.experimental_rerun()
                
    def render_network_situation_panel(self):
        """Render Network Situation Panel"""
        st.subheader("1️⃣ Network Situation Panel")
        
        latest_data = st.session_state.network_data.iloc[-1]
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Total Packets Analyzed",
                f"{latest_data['total_packets']:,}",
                delta=f"+{np.random.randint(50, 200)}"
            )
            
        with col2:
            st.metric(
                "Normal Traffic",
                f"{latest_data['normal_packets']:,}",
                delta=f"+{np.random.randint(30, 150)}"
            )
            
        with col3:
            st.metric(
                "Malicious Traffic",
                f"{latest_data['malicious_packets']:,}",
                delta=f"+{np.random.randint(0, 50)}"
            )
            
        with col4:
            threat_color = {"Low": "🟢", "Medium": "🟡", "High": "🔴"}
            st.metric(
                "Threat Level",
                f"{threat_color[latest_data['threat_level']]} {latest_data['threat_level']}"
            )
            
    def render_predicted_threat_panel(self):
        """Render Predicted Threat Panel"""
        st.subheader("2️⃣ Predicted Threat Panel")
        
        threat_data = st.session_state.threat_data
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Attack Type", threat_data['attack_type'])
            
        with col2:
            st.metric(
                "Attack Probability",
                f"{threat_data['probability']:.1f}%",
                delta=f"{np.random.uniform(-5, 5):.1f}%"
            )
            
        with col3:
            st.metric(
                "Model Confidence",
                f"{threat_data['confidence']:.2f}",
                delta=f"{np.random.uniform(-0.05, 0.05):.2f}"
            )
            
        with col4:
            st.metric(
                "Detection Time",
                threat_data['detection_time'].strftime("%H:%M:%S")
            )
            
    def render_action_taken_panel(self):
        """Render Action Taken Panel"""
        st.subheader("3️⃣ Action Taken Panel")
        
        action_data = st.session_state.action_data
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.write("**Blocked IPs:**")
            for ip in action_data['blocked_ips']:
                st.write(f"🚫 {ip}")
                
        with col2:
            st.metric(
                "Firewall Rules Applied",
                action_data['firewall_rules'],
                delta=f"+{np.random.randint(0, 3)}"
            )
            
        with col3:
            alert_colors = {
                "Normal": "🟢",
                "Caution": "🟡", 
                "Warning": "🟠",
                "Critical Alert": "🔴"
            }
            st.metric(
                "Alert Status",
                f"{alert_colors[action_data['alert_status']]} {action_data['alert_status']}"
            )
            
    def render_visual_analytics(self):
        """Render Visual Analytics Panel"""
        st.subheader("4️⃣ Visual Analytics")
        
        # Create tabs for different visualizations
        tab1, tab2, tab3, tab4 = st.tabs([
            "Live Traffic Classification", 
            "Attack vs Normal Distribution", 
            "Confusion Matrix", 
            "Model Accuracy Comparison"
        ])
        
        with tab1:
            self.render_live_traffic_chart()
            
        with tab2:
            self.render_attack_distribution()
            
        with tab3:
            self.render_confusion_matrix()
            
        with tab4:
            self.render_accuracy_comparison()
            
    def render_live_traffic_chart(self):
        """Render live traffic classification chart"""
        data = st.session_state.network_data.tail(20)
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=data['timestamp'],
            y=data['normal_packets'],
            mode='lines+markers',
            name='Normal Traffic',
            line=dict(color='green', width=2)
        ))
        
        fig.add_trace(go.Scatter(
            x=data['timestamp'],
            y=data['malicious_packets'],
            mode='lines+markers',
            name='Malicious Traffic',
            line=dict(color='red', width=2)
        ))
        
        fig.update_layout(
            title="Live Traffic Classification (Last 20 Hours)",
            xaxis_title="Time",
            yaxis_title="Packet Count",
            hovermode='x unified'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    def render_attack_distribution(self):
        """Render attack vs normal pie chart"""
        latest_data = st.session_state.network_data.iloc[-1]
        
        labels = ['Normal Traffic', 'Malicious Traffic']
        values = [latest_data['normal_packets'], latest_data['malicious_packets']]
        colors = ['#2E8B57', '#DC143C']
        
        fig = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            marker_colors=colors,
            textinfo='label+percent',
            textfont_size=12
        )])
        
        fig.update_layout(
            title="Current Traffic Distribution",
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    def render_confusion_matrix(self):
        """Render confusion matrix"""
        # Generate mock confusion matrix
        cm = np.array([[850, 45], [32, 73]])
        
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                   xticklabels=['Normal', 'Attack'],
                   yticklabels=['Normal', 'Attack'])
        plt.title('Model Confusion Matrix')
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        
        st.pyplot(fig)
        
        # Calculate metrics
        tn, fp, fn, tp = cm.ravel()
        accuracy = (tp + tn) / (tp + tn + fp + fn)
        precision = tp / (tp + fp)
        recall = tp / (tp + fn)
        f1 = 2 * (precision * recall) / (precision + recall)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Accuracy", f"{accuracy:.3f}")
        with col2:
            st.metric("Precision", f"{precision:.3f}")
        with col3:
            st.metric("Recall", f"{recall:.3f}")
        with col4:
            st.metric("F1-Score", f"{f1:.3f}")
            
    def render_accuracy_comparison(self):
        """Render model accuracy comparison"""
        models = ['Random Forest', 'SVM', 'Deep Learning']
        accuracies = [0.923, 0.887, 0.945]
        
        fig = go.Figure(data=[
            go.Bar(x=models, y=accuracies, 
                  marker_color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ])
        
        fig.update_layout(
            title="Model Accuracy Comparison",
            xaxis_title="Models",
            yaxis_title="Accuracy",
            yaxis=dict(range=[0.8, 1.0])
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    def render_sidebar(self):
        """Render sidebar with controls"""
        st.sidebar.title("🔧 Control Panel")
        
        st.sidebar.subheader("System Settings")
        auto_refresh = st.sidebar.checkbox("Auto Refresh", value=True)
        refresh_interval = st.sidebar.slider("Refresh Interval (seconds)", 1, 10, 3)
        
        st.sidebar.subheader("Model Selection")
        selected_model = st.sidebar.selectbox(
            "Active Model",
            ["Random Forest", "SVM", "Deep Learning", "Ensemble"]
        )
        
        st.sidebar.subheader("Threat Threshold")
        threat_threshold = st.sidebar.slider("Detection Threshold", 0.1, 1.0, 0.5)
        
        st.sidebar.subheader("System Actions")
        if st.sidebar.button("🚨 Emergency Stop"):
            st.sidebar.error("Emergency stop activated!")
            
        if st.sidebar.button("📊 Export Report"):
            st.sidebar.success("Report exported successfully!")
            
        if st.sidebar.button("🔄 Reset System"):
            st.sidebar.info("System reset completed!")
            
        return auto_refresh, refresh_interval
        
    def run_dashboard(self):
        """Main dashboard runner"""
        self.render_header()
        auto_refresh, refresh_interval = self.render_sidebar()
        
        # Main content
        self.render_network_situation_panel()
        st.markdown("---")
        
        self.render_predicted_threat_panel()
        st.markdown("---")
        
        self.render_action_taken_panel()
        st.markdown("---")
        
        self.render_visual_analytics()
        
        # Auto refresh
        if auto_refresh:
            time.sleep(refresh_interval)
            st.experimental_rerun()

# Run the dashboard
if __name__ == "__main__":
    dashboard = IDSDashboard()
    dashboard.run_dashboard()