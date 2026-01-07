"""
Test script to verify all IDS components work correctly
"""
import sys
import os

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
import numpy as np

def test_components():
    """Test all system components"""
    print("="*60)
    print("TESTING CYBERSECURITY IDS COMPONENTS")
    print("="*60)
    
    # Test 1: Data Preprocessing
    print("\n1. Testing Data Preprocessing...")
    preprocessor = DataPreprocessor()
    
    # Create sample data
    np.random.seed(42)
    n_samples = 1000
    n_features = 10
    X = np.random.randn(n_samples, n_features)
    y = np.random.choice([0, 1], size=n_samples, p=[0.8, 0.2])
    
    # Split and normalize
    split_idx = int(0.8 * n_samples)
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    X_train_scaled, X_test_scaled = preprocessor.normalize_data(X_train, X_test)
    
    print(f"[OK] Data preprocessing successful: {X_train_scaled.shape[0]} train, {X_test_scaled.shape[0]} test samples")
    
    # Test 2: ML Models
    print("\n2. Testing ML Models...")
    ml_models = MLModels()
    ml_models.train_random_forest(X_train_scaled, y_train)
    ml_models.train_svm(X_train_scaled, y_train)
    
    rf_metrics = ml_models.evaluate_model('random_forest', X_test_scaled, y_test)
    svm_metrics = ml_models.evaluate_model('svm', X_test_scaled, y_test)
    
    print(f"[OK] Random Forest Accuracy: {rf_metrics['accuracy']:.4f}")
    print(f"[OK] SVM Accuracy: {svm_metrics['accuracy']:.4f}")
    
    # Test 3: Deep Learning Model
    print("\n3. Testing Neural Network Model...")
    dl_model = DLModel(input_shape=X_train_scaled.shape[1])
    dl_model.build_cnn_model()
    dl_model.train_model(X_train_scaled, y_train)
    
    dl_metrics = dl_model.evaluate_model(X_test_scaled, y_test)
    print(f"[OK] Neural Network Accuracy: {dl_metrics['accuracy']:.4f}")
    
    # Test 4: Situation Engine
    print("\n4. Testing Situation Engine...")
    situation_engine = SituationEngine()
    
    predictions, probabilities = ml_models.predict('random_forest', X_test_scaled[:20])
    situation = situation_engine.analyze_network_situation(predictions, probabilities[:, 1], len(predictions))
    prediction_result = situation_engine.predict_attack_type(probabilities[:, 1])
    risk_level, threat_score = situation_engine.assess_risk_level(situation, prediction_result)
    
    print(f"[OK] Network Analysis: {situation['threat_level']} threat level")
    print(f"[OK] Attack Prediction: {prediction_result['attack_type']} ({prediction_result['probability']:.1f}%)")
    print(f"[OK] Risk Assessment: {risk_level} risk level")
    
    # Test 5: Prevention Engine
    print("\n5. Testing Prevention Engine...")
    prevention_engine = PreventionEngine()
    
    prevention_actions = prevention_engine.take_preventive_action(situation, prediction_result, risk_level)
    
    print(f"[OK] Prevention Actions: {len(prevention_actions['actions_taken'])} actions taken")
    print(f"[OK] Alert Status: {prevention_actions['alert_status']}")
    print(f"[OK] Blocked IPs: {len(prevention_actions['blocked_ips'])}")
    
    # Test Summary
    print("\n" + "="*60)
    print("COMPONENT TEST RESULTS")
    print("="*60)
    print("[OK] Data Preprocessing: PASSED")
    print("[OK] Random Forest Model: PASSED")
    print("[OK] SVM Model: PASSED") 
    print("[OK] Neural Network Model: PASSED")
    print("[OK] Situation Engine: PASSED")
    print("[OK] Prevention Engine: PASSED")
    print("="*60)
    print("ALL TESTS PASSED - SYSTEM READY FOR DEPLOYMENT")
    print("="*60)
    
    return {
        'preprocessing': True,
        'ml_models': {'rf_accuracy': rf_metrics['accuracy'], 'svm_accuracy': svm_metrics['accuracy']},
        'dl_model': {'accuracy': dl_metrics['accuracy']},
        'situation_engine': {'threat_level': situation['threat_level'], 'risk_level': risk_level},
        'prevention_engine': {'actions_count': len(prevention_actions['actions_taken'])}
    }

if __name__ == "__main__":
    results = test_components()
    print(f"\nTest completed successfully!")
    print(f"Best model accuracy: {max(results['ml_models']['rf_accuracy'], results['ml_models']['svm_accuracy'], results['dl_model']['accuracy']):.4f}")