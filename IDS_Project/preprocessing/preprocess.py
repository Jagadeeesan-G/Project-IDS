import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split

class DataPreprocessor:
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        
    def load_data(self, file_path):
        """Load CICIDS dataset"""
        try:
            df = pd.read_csv(file_path)
            print(f"Dataset loaded: {df.shape}")
            return df
        except Exception as e:
            print(f"Error loading data: {e}")
            return None
    
    def clean_data(self, df):
        """Clean and prepare data"""
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df = df.fillna(0)
        
        # Remove infinite values
        df = df.replace([np.inf, -np.inf], 0)
        
        return df
    
    def encode_features(self, df):
        """Encode categorical features"""
        # Separate features and target
        if 'Label' in df.columns:
            X = df.drop('Label', axis=1)
            y = df['Label']
        else:
            X = df.iloc[:, :-1]
            y = df.iloc[:, -1]
        
        # Convert categorical columns to numeric
        for col in X.select_dtypes(include=['object']).columns:
            X[col] = pd.to_numeric(X[col], errors='coerce')
            X[col] = X[col].fillna(0)
        
        # Encode labels (BENIGN = 0, attacks = 1)
        y_binary = (y != 'BENIGN').astype(int)
        
        return X, y_binary
    
    def normalize_data(self, X_train, X_test):
        """Normalize features"""
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        return X_train_scaled, X_test_scaled
    
    def preprocess_pipeline(self, file_path, test_size=0.2):
        """Complete preprocessing pipeline"""
        # Load data
        df = self.load_data(file_path)
        if df is None:
            return None
        
        # Clean data
        df = self.clean_data(df)
        
        # Encode features
        X, y = self.encode_features(df)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        # Normalize
        X_train_scaled, X_test_scaled = self.normalize_data(X_train, X_test)
        
        return X_train_scaled, X_test_scaled, y_train, y_test