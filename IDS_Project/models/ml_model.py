from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import joblib
import numpy as np

class MLModels:
    def __init__(self):
        self.rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.svm_model = SVC(probability=True, random_state=42)
        self.models = {}
        
    def train_random_forest(self, X_train, y_train):
        """Train Random Forest model"""
        print("Training Random Forest...")
        self.rf_model.fit(X_train, y_train)
        self.models['random_forest'] = self.rf_model
        print("Random Forest training completed")
        
    def train_svm(self, X_train, y_train):
        """Train SVM model"""
        print("Training SVM...")
        self.svm_model.fit(X_train, y_train)
        self.models['svm'] = self.svm_model
        print("SVM training completed")
        
    def predict(self, model_name, X_test):
        """Make predictions"""
        if model_name in self.models:
            predictions = self.models[model_name].predict(X_test)
            probabilities = self.models[model_name].predict_proba(X_test)
            return predictions, probabilities
        return None, None
        
    def evaluate_model(self, model_name, X_test, y_test):
        """Evaluate model performance"""
        predictions, probabilities = self.predict(model_name, X_test)
        
        if predictions is not None:
            accuracy = accuracy_score(y_test, predictions)
            precision = precision_score(y_test, predictions)
            recall = recall_score(y_test, predictions)
            f1 = f1_score(y_test, predictions)
            cm = confusion_matrix(y_test, predictions)
            
            metrics = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'confusion_matrix': cm,
                'predictions': predictions,
                'probabilities': probabilities
            }
            
            return metrics
        return None
        
    def save_model(self, model_name, filepath):
        """Save trained model"""
        if model_name in self.models:
            joblib.dump(self.models[model_name], filepath)
            
    def load_model(self, model_name, filepath):
        """Load trained model"""
        self.models[model_name] = joblib.load(filepath)
        
    def get_feature_importance(self, model_name):
        """Get feature importance for Random Forest"""
        if model_name == 'random_forest' and 'random_forest' in self.models:
            return self.models['random_forest'].feature_importances_
        return None