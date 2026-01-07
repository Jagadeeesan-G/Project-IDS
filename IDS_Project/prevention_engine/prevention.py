import random
import json
from datetime import datetime
import ipaddress

class PreventionEngine:
    def __init__(self):
        self.blocked_ips = set()
        self.firewall_rules = []
        self.action_log = []
        self.alert_status = 'Normal'
        
    def generate_mock_ip(self):
        """Generate mock IP address for demonstration"""
        return f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}"
        
    def block_ip_address(self, ip_address=None, reason="Malicious Activity Detected"):
        """Block suspicious IP address"""
        if ip_address is None:
            ip_address = self.generate_mock_ip()
            
        if ip_address not in self.blocked_ips:
            self.blocked_ips.add(ip_address)
            
            action = {
                'timestamp': datetime.now(),
                'action_type': 'IP_BLOCK',
                'ip_address': ip_address,
                'reason': reason,
                'status': 'SUCCESS'
            }
            
            self.action_log.append(action)
            return action
        return None
        
    def apply_firewall_rule(self, rule_type, target, action="DENY"):
        """Apply firewall rule"""
        rule = {
            'rule_id': len(self.firewall_rules) + 1,
            'timestamp': datetime.now(),
            'rule_type': rule_type,
            'target': target,
            'action': action,
            'status': 'ACTIVE'
        }
        
        self.firewall_rules.append(rule)
        
        log_entry = {
            'timestamp': datetime.now(),
            'action_type': 'FIREWALL_RULE',
            'rule_id': rule['rule_id'],
            'details': f"{rule_type} rule applied to {target}",
            'status': 'SUCCESS'
        }
        
        self.action_log.append(log_entry)
        return rule
        
    def update_alert_status(self, threat_level, attack_probability):
        """Update system alert status"""
        if threat_level == 'High' or attack_probability > 80:
            self.alert_status = 'Critical Alert'
        elif threat_level == 'Medium' or attack_probability > 60:
            self.alert_status = 'Warning'
        elif threat_level == 'Low' or attack_probability > 30:
            self.alert_status = 'Caution'
        else:
            self.alert_status = 'Normal'
            
        alert_action = {
            'timestamp': datetime.now(),
            'action_type': 'ALERT_UPDATE',
            'alert_status': self.alert_status,
            'threat_level': threat_level,
            'attack_probability': attack_probability,
            'status': 'SUCCESS'
        }
        
        self.action_log.append(alert_action)
        return self.alert_status
        
    def take_preventive_action(self, situation, prediction_result, risk_level):
        """Take comprehensive preventive action based on situation"""
        actions_taken = []
        
        # Determine actions based on risk level
        if risk_level in ['Critical', 'High']:
            # Block suspicious IP
            ip_block = self.block_ip_address(reason=f"High risk: {prediction_result['attack_type']}")
            if ip_block:
                actions_taken.append(ip_block)
                
            # Apply strict firewall rule
            fw_rule = self.apply_firewall_rule(
                'PORT_BLOCK', 
                f"Port {random.randint(1000, 9999)}", 
                'DENY'
            )
            actions_taken.append({
                'timestamp': datetime.now(),
                'action_type': 'FIREWALL_RULE',
                'details': f"Rule {fw_rule['rule_id']} applied"
            })
            
        elif risk_level == 'Medium':
            # Apply monitoring rule
            fw_rule = self.apply_firewall_rule(
                'MONITOR', 
                'Suspicious Traffic', 
                'LOG'
            )
            actions_taken.append({
                'timestamp': datetime.now(),
                'action_type': 'MONITORING',
                'details': f"Enhanced monitoring activated"
            })
            
        # Update alert status
        alert_status = self.update_alert_status(
            situation['threat_level'], 
            prediction_result['probability']
        )
        
        return {
            'actions_taken': actions_taken,
            'alert_status': alert_status,
            'blocked_ips': list(self.blocked_ips)[-5:],  # Last 5 blocked IPs
            'active_rules': len([r for r in self.firewall_rules if r['status'] == 'ACTIVE'])
        }
        
    def get_prevention_summary(self):
        """Get summary of prevention actions"""
        recent_actions = self.action_log[-20:]  # Last 20 actions
        
        summary = {
            'total_actions': len(self.action_log),
            'blocked_ips_count': len(self.blocked_ips),
            'active_firewall_rules': len([r for r in self.firewall_rules if r['status'] == 'ACTIVE']),
            'current_alert_status': self.alert_status,
            'recent_actions': recent_actions
        }
        
        return summary
        
    def export_action_log(self, filepath):
        """Export action log to file"""
        try:
            with open(filepath, 'w') as f:
                json.dump(self.action_log, f, default=str, indent=2)
            return True
        except Exception as e:
            print(f"Error exporting log: {e}")
            return False