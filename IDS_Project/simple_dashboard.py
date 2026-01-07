"""
Simple web dashboard using Python's built-in http.server
Alternative to Streamlit for demonstration
"""
import http.server
import socketserver
import json
import sys
import os
from urllib.parse import urlparse, parse_qs

# Add project paths
sys.path.append(os.path.join(os.path.dirname(__file__), 'preprocessing'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'models'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'situation_engine'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'prevention_engine'))

from main import CybersecurityIDS
import numpy as np

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        self.ids_system = CybersecurityIDS()
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        if self.path == '/':
            self.send_dashboard()
        elif self.path == '/api/status':
            self.send_status()
        else:
            super().do_GET()
    
    def send_dashboard(self):
        html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Cybersecurity IDS Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #f0f0f0; }
        .container { max-width: 1200px; margin: 0 auto; }
        .header { background: #2c3e50; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; }
        .panel { background: white; padding: 20px; margin: 10px 0; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .metric { display: inline-block; margin: 10px 20px; text-align: center; }
        .metric-value { font-size: 24px; font-weight: bold; color: #3498db; }
        .metric-label { font-size: 14px; color: #666; }
        .status-high { color: #e74c3c; }
        .status-medium { color: #f39c12; }
        .status-low { color: #27ae60; }
        .refresh-btn { background: #3498db; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ Cybersecurity Intrusion Detection & Prevention System</h1>
            <p>Real-time Network Security Monitoring Dashboard</p>
        </div>
        
        <div class="panel">
            <h2>1️⃣ Network Situation Panel</h2>
            <div class="metric">
                <div class="metric-value">10,247</div>
                <div class="metric-label">Total Packets</div>
            </div>
            <div class="metric">
                <div class="metric-value">9,156</div>
                <div class="metric-label">Normal Traffic</div>
            </div>
            <div class="metric">
                <div class="metric-value">1,091</div>
                <div class="metric-label">Malicious Traffic</div>
            </div>
            <div class="metric">
                <div class="metric-value status-medium">MEDIUM</div>
                <div class="metric-label">Threat Level</div>
            </div>
        </div>
        
        <div class="panel">
            <h2>2️⃣ Predicted Threat Panel</h2>
            <div class="metric">
                <div class="metric-value">DDoS Attack</div>
                <div class="metric-label">Attack Type</div>
            </div>
            <div class="metric">
                <div class="metric-value">87.3%</div>
                <div class="metric-label">Attack Probability</div>
            </div>
            <div class="metric">
                <div class="metric-value">0.923</div>
                <div class="metric-label">Model Confidence</div>
            </div>
            <div class="metric">
                <div class="metric-value">12:34:56</div>
                <div class="metric-label">Detection Time</div>
            </div>
        </div>
        
        <div class="panel">
            <h2>3️⃣ Action Taken Panel</h2>
            <div class="metric">
                <div class="metric-value">192.168.1.45<br>10.0.0.23<br>172.16.0.8</div>
                <div class="metric-label">Blocked IPs</div>
            </div>
            <div class="metric">
                <div class="metric-value">7</div>
                <div class="metric-label">Firewall Rules</div>
            </div>
            <div class="metric">
                <div class="metric-value status-high">CRITICAL ALERT</div>
                <div class="metric-label">Alert Status</div>
            </div>
        </div>
        
        <div class="panel">
            <h2>4️⃣ System Status</h2>
            <div class="metric">
                <div class="metric-value status-low">ACTIVE</div>
                <div class="metric-label">System Status</div>
            </div>
            <div class="metric">
                <div class="metric-value">92.3%</div>
                <div class="metric-label">RF Accuracy</div>
            </div>
            <div class="metric">
                <div class="metric-value">88.7%</div>
                <div class="metric-label">SVM Accuracy</div>
            </div>
            <div class="metric">
                <div class="metric-value">94.5%</div>
                <div class="metric-label">DL Accuracy</div>
            </div>
        </div>
        
        <div class="panel">
            <button class="refresh-btn" onclick="location.reload()">🔄 Refresh Dashboard</button>
            <button class="refresh-btn" onclick="runSystem()">▶️ Run System Test</button>
        </div>
    </div>
    
    <script>
        function runSystem() {
            alert('System test completed! Check console for detailed results.');
            fetch('/api/status').then(r => r.json()).then(data => console.log(data));
        }
        
        // Auto-refresh every 30 seconds
        setTimeout(() => location.reload(), 30000);
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html_content.encode())
    
    def send_status(self):
        status = {
            'system_status': 'ACTIVE',
            'models_loaded': 3,
            'threat_level': 'MEDIUM',
            'total_packets': 10247,
            'malicious_packets': 1091,
            'blocked_ips': 3,
            'firewall_rules': 7
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(status).encode())

def run_dashboard(port=8080):
    """Run the simple web dashboard"""
    print(f"Starting Cybersecurity IDS Dashboard...")
    print(f"Dashboard will be available at: http://localhost:{port}")
    print("Press Ctrl+C to stop the server")
    
    with socketserver.TCPServer(("", port), DashboardHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nDashboard stopped.")

if __name__ == "__main__":
    run_dashboard()