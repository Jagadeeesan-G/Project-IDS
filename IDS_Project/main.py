import sys
import os
import numpy as np
import pandas as pd
from datetime import datetime

# Add project paths
sys.path.append(os.path.join(os.path.dirname(__file__), 'preprocessing'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'models'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'situation_engine'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'prevention_engine'))

from preprocess import DataPreprocessor
from ml_model import MLModels
from dl_model import DLModel
from situation import SituationEngine
from prevention import PreventionEngine

class CybersecurityIDS:
    def __init__(self):
        self.preprocessor = DataPreprocessor()
        self.ml_models = MLModels()
        self.dl_model = None
        self.situation_engine = SituationEngine()
        self.prevention_engine = PreventionEngine()
        self.is_trained = False
        
    def load_and_preprocess_data(self, dataset_path):
        """Load and preprocess the CICIDS dataset"""
        print("Loading and preprocessing data...")
        
        # For demonstration, create sample data if dataset not found
        if not os.path.exists(dataset_path):
            print("Dataset not found. Creating sample data for demonstration...")
            return self.create_sample_data()
        
        # Load real dataset
        try:
            data = self.preprocessor.preprocess_pipeline(dataset_path)
            if data is not None:
                print("Data preprocessing completed successfully!")
                return data
        except Exception as e:
            print(f"Error processing dataset: {e}")
            print("Creating sample data for demonstration...")
            return self.create_sample_data()
            
    def create_sample_data(self):
        """Create sample data for demonstration"""
        print("Generating sample network traffic data...")
        
        # Generate synthetic network features
        n_samples = 10000
        n_features = 20
        
        # Create features representing network traffic characteristics
        np.random.seed(42)
        X = np.random.randn(n_samples, n_features)
        
        # Create labels (0 = normal, 1 = attack)
        y = np.random.choice([0, 1], size=n_samples, p=[0.8, 0.2])
        
        # Add some correlation between features and labels for realism
        attack_indices = np.where(y == 1)[0]
        X[attack_indices, :5] += np.random.randn(len(attack_indices), 5) * 2
        
        # Split data
        split_idx = int(0.8 * n_samples)
        X_train, X_test = X[:split_idx], X[split_idx:]
        y_train, y_test = y[:split_idx], y[split_idx:]
        
        # Normalize
        X_train_scaled, X_test_scaled = self.preprocessor.normalize_data(X_train, X_test)
        
        print(f"Sample data created: {X_train_scaled.shape[0]} training, {X_test_scaled.shape[0]} testing samples")
        return X_train_scaled, X_test_scaled, y_train, y_test
        
    def train_models(self, X_train, y_train, X_test, y_test):
        """Train all models"""
        print("\n" + "="*50)
        print("TRAINING MACHINE LEARNING MODELS")
        print("="*50)
        
        # Train ML models
        self.ml_models.train_random_forest(X_train, y_train)
        self.ml_models.train_svm(X_train, y_train)
        
        # Train DL model
        print("\nTraining Deep Learning model...")
        self.dl_model = DLModel(input_shape=X_train.shape[1])
        self.dl_model.build_cnn_model()
        
        # Use a portion of training data for validation
        val_split = int(0.8 * len(X_train))
        X_train_dl, X_val_dl = X_train[:val_split], X_train[val_split:]
        y_train_dl, y_val_dl = y_train[:val_split], y_train[val_split:]
        
        self.dl_model.train_model(X_train_dl, y_train_dl, X_val_dl, y_val_dl, epochs=20)
        
        self.is_trained = True
        print("\nAll models trained successfully!")
        
    def evaluate_models(self, X_test, y_test):
        """Evaluate all models"""
        if not self.is_trained:
            print("Models not trained yet!")
            return
            
        print("\n" + "="*50)
        print("MODEL EVALUATION RESULTS")
        print("="*50)
        
        results = {}
        
        # Evaluate ML models
        for model_name in ['random_forest', 'svm']:
            print(f"\n{model_name.upper()} Results:")
            metrics = self.ml_models.evaluate_model(model_name, X_test, y_test)
            if metrics:
                results[model_name] = metrics
                print(f"Accuracy: {metrics['accuracy']:.4f}")
                print(f"Precision: {metrics['precision']:.4f}")
                print(f"Recall: {metrics['recall']:.4f}")
                print(f"F1-Score: {metrics['f1_score']:.4f}")
                
        # Evaluate DL model
        print(f"\nDEEP LEARNING Results:")
        dl_metrics = self.dl_model.evaluate_model(X_test, y_test)
        if dl_metrics:
            results['deep_learning'] = dl_metrics
            print(f"Accuracy: {dl_metrics['accuracy']:.4f}")
            print(f"Precision: {dl_metrics['precision']:.4f}")
            print(f"Recall: {dl_metrics['recall']:.4f}")
            print(f"F1-Score: {dl_metrics['f1_score']:.4f}")
            
        return results
        
    def real_time_detection(self, X_test, y_test, num_samples=50):
        """Simulate real-time intrusion detection"""
        if not self.is_trained:
            print("Models not trained yet!")
            return
            
        print("\n" + "="*50)
        print("REAL-TIME INTRUSION DETECTION SIMULATION")
        print("="*50)
        
        # Use a subset for real-time simulation
        test_samples = X_test[:num_samples]
        test_labels = y_test[:num_samples]
        
        # Get predictions from best performing model (Random Forest)
        predictions, probabilities = self.ml_models.predict('random_forest', test_samples)
        
        if predictions is not None:
            # Analyze network situation
            situation = self.situation_engine.analyze_network_situation(
                predictions, probabilities[:, 1], len(predictions)
            )
            
            # Predict attack type
            prediction_result = self.situation_engine.predict_attack_type(probabilities[:, 1])
            
            # Assess risk level
            risk_level, threat_score = self.situation_engine.assess_risk_level(
                situation, prediction_result
            )
            
            # Take preventive actions
            prevention_actions = self.prevention_engine.take_preventive_action(
                situation, prediction_result, risk_level
            )
            
            # Display results
            print(f"\nNETWORK SITUATION:")
            print(f"Total Packets: {situation['total_packets']}")
            print(f"Normal Traffic: {situation['normal_count']}")
            print(f"Malicious Traffic: {situation['malicious_count']}")
            print(f"Threat Level: {situation['threat_level']}")
            print(f"Malicious Ratio: {situation['malicious_ratio']:.2%}")
            
            print(f"\nTHREAT PREDICTION:")
            print(f"Attack Type: {prediction_result['attack_type']}")
            print(f"Probability: {prediction_result['probability']:.1f}%")
            print(f"Confidence: {prediction_result['confidence']:.3f}")
            
            print(f"\nRISK ASSESSMENT:")
            print(f"Risk Level: {risk_level}")
            print(f"Threat Score: {threat_score}/8")
            
            print(f"\nPREVENTION ACTIONS:")
            print(f"Alert Status: {prevention_actions['alert_status']}")
            print(f"Actions Taken: {len(prevention_actions['actions_taken'])}")
            print(f"Blocked IPs: {len(prevention_actions['blocked_ips'])}")
            print(f"Active Firewall Rules: {prevention_actions['active_rules']}")
            
            if prevention_actions['blocked_ips']:
                print(f"Recently Blocked IPs: {', '.join(prevention_actions['blocked_ips'])}")
                
            return {
                'situation': situation,
                'prediction': prediction_result,
                'risk_level': risk_level,
                'prevention_actions': prevention_actions
            }
            
    def run_complete_system(self, dataset_path="dataset/cicids2017.csv"):
        """Run the complete cybersecurity system"""
        print("CYBERSECURITY INTRUSION DETECTION & PREVENTION SYSTEM")
        print("="*60)
        print("Starting system initialization...")
        
        # Load and preprocess data
        data = self.load_and_preprocess_data(dataset_path)
        if data is None:
            print("Failed to load data. Exiting...")
            return
            
        X_train, X_test, y_train, y_test = data
        
        # Train models
        self.train_models(X_train, y_train, X_test, y_test)
        
        # Evaluate models
        results = self.evaluate_models(X_test, y_test)
        
        # Run real-time detection simulation
        detection_results = self.real_time_detection(X_test, y_test)
        
        print("\n" + "="*60)
        print("SYSTEM READY FOR DEPLOYMENT")
        print("="*60)
        print("To launch the dashboard, run:")
        print("streamlit run app/dashboard.py")
        print("="*60)
        
        return {
            'model_results': results,
            'detection_results': detection_results
        }

def main():
    """Main function"""
    # Initialize the IDS system
    ids_system = CybersecurityIDS()
    
    # Run the complete system
    results = ids_system.run_complete_system()
    
    print("\nSystem deployment completed!")
    print("Dashboard available at: http://localhost:8501")

if __name__ == "__main__":
    main()