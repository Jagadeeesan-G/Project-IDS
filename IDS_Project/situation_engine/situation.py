import numpy as np
from datetime import datetime
import pandas as pd

class SituationEngine:
    def __init__(self):
        self.threat_levels = {'Low': 0, 'Medium': 1, 'High': 2}
        self.attack_types = {
            0: 'Normal Traffic',
            1: 'DDoS Attack',
            2: 'Port Scan',
            3: 'Brute Force',
            4: 'Web Attack',
            5: 'Infiltration'
        }
        self.situation_history = []
        
    def analyze_network_situation(self, predictions, probabilities, packet_count):
        """Analyze current network situation"""
        malicious_count = np.sum(predictions)
        normal_count = packet_count - malicious_count
        malicious_ratio = malicious_count / packet_count if packet_count > 0 else 0
        
        # Determine threat level
        if malicious_ratio < 0.1:
            threat_level = 'Low'
        elif malicious_ratio < 0.3:
            threat_level = 'Medium'
        else:
            threat_level = 'High'
            
        # Calculate average confidence
        avg_confidence = np.mean(probabilities) if len(probabilities) > 0 else 0
        
        situation = {
            'timestamp': datetime.now(),
            'total_packets': packet_count,
            'normal_count': normal_count,
            'malicious_count': malicious_count,
            'malicious_ratio': malicious_ratio,
            'threat_level': threat_level,
            'avg_confidence': avg_confidence
        }
        
        self.situation_history.append(situation)
        return situation
        
    def predict_attack_type(self, probabilities, features=None):
        """Predict specific attack type based on probabilities and features"""
        max_prob = np.max(probabilities)
        
        # Simple rule-based attack type prediction
        if max_prob > 0.8:
            attack_type = 'DDoS Attack'
        elif max_prob > 0.6:
            attack_type = 'Port Scan'
        elif max_prob > 0.4:
            attack_type = 'Brute Force'
        elif max_prob > 0.2:
            attack_type = 'Web Attack'
        else:
            attack_type = 'Normal Traffic'
            
        return {
            'attack_type': attack_type,
            'probability': max_prob * 100,
            'confidence': max_prob,
            'detection_time': datetime.now()
        }
        
    def assess_risk_level(self, situation, prediction_result):
        """Assess overall risk level"""
        threat_score = 0
        
        # Factor in threat level
        if situation['threat_level'] == 'High':
            threat_score += 3
        elif situation['threat_level'] == 'Medium':
            threat_score += 2
        else:
            threat_score += 1
            
        # Factor in attack probability
        if prediction_result['probability'] > 80:
            threat_score += 3
        elif prediction_result['probability'] > 60:
            threat_score += 2
        else:
            threat_score += 1
            
        # Factor in malicious ratio
        if situation['malicious_ratio'] > 0.5:
            threat_score += 2
        elif situation['malicious_ratio'] > 0.2:
            threat_score += 1
            
        # Determine final risk
        if threat_score >= 7:
            risk_level = 'Critical'
        elif threat_score >= 5:
            risk_level = 'High'
        elif threat_score >= 3:
            risk_level = 'Medium'
        else:
            risk_level = 'Low'
            
        return risk_level, threat_score
        
    def get_situation_summary(self):
        """Get summary of recent situations"""
        if not self.situation_history:
            return None
            
        recent_situations = self.situation_history[-10:]  # Last 10 situations
        
        summary = {
            'total_situations': len(recent_situations),
            'avg_malicious_ratio': np.mean([s['malicious_ratio'] for s in recent_situations]),
            'threat_distribution': {},
            'trend': 'stable'
        }
        
        # Count threat levels
        for situation in recent_situations:
            level = situation['threat_level']
            summary['threat_distribution'][level] = summary['threat_distribution'].get(level, 0) + 1
            
        return summary