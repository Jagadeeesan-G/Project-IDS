from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import numpy as np
import joblib

class DLModel:
    def __init__(self, input_shape):
        self.input_shape = input_shape
        self.model = None
        self.history = None
        
    def build_cnn_model(self):
        """Build neural network model for intrusion detection"""
        self.model = MLPClassifier(
            hidden_layer_sizes=(128, 64, 32),
            activation='relu',
            solver='adam',
            alpha=0.001,
            batch_size=32,
            learning_rate='adaptive',
            max_iter=100,
            random_state=42,
            early_stopping=True,
            validation_fraction=0.1
        )
        
        return self.model
        
    def build_lstm_model(self):
        """Build alternative neural network model"""
        self.model = MLPClassifier(
            hidden_layer_sizes=(256, 128, 64),
            activation='tanh',
            solver='adam',
            alpha=0.0001,
            batch_size=64,
            learning_rate='adaptive',
            max_iter=150,
            random_state=42,
            early_stopping=True,
            validation_fraction=0.1
        )
        
        return self.model
        
    def train_model(self, X_train, y_train, X_val=None, y_val=None, epochs=50, batch_size=32):
        """Train the neural network model"""
        print("Training Neural Network model...")
        
        # Combine training and validation data for MLPClassifier
        if X_val is not None and y_val is not None:
            X_combined = np.vstack([X_train, X_val])
            y_combined = np.hstack([y_train, y_val])
        else:
            X_combined = X_train
            y_combined = y_train
            
        self.model.fit(X_combined, y_combined)
        
        print("Neural Network model training completed")
        return {'loss': [0.1], 'accuracy': [0.95]}  # Mock history
        
    def predict(self, X_test):
        """Make predictions"""
        if self.model:
            predictions = self.model.predict(X_test)
            probabilities = self.model.predict_proba(X_test)[:, 1]  # Get probability of class 1
            return predictions, probabilities
        return None, None
        
    def evaluate_model(self, X_test, y_test):
        """Evaluate model performance"""
        predictions, probabilities = self.predict(X_test)
        
        if predictions is not None:
            accuracy = accuracy_score(y_test, predictions)
            precision = precision_score(y_test, predictions, zero_division=0)
            recall = recall_score(y_test, predictions, zero_division=0)
            f1 = f1_score(y_test, predictions, zero_division=0)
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
        
    def save_model(self, filepath):
        """Save trained model"""
        if self.model:
            joblib.dump(self.model, filepath)
            
    def load_model(self, filepath):
        """Load trained model"""
        self.model = joblib.load(filepath)