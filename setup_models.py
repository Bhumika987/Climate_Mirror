#!/usr/bin/env python3
"""
Setup script to create initial ML models
Run this separately if models don't exist
"""

import os
import sys

print("🔧 Climate Mirror Model Setup")
print("=" * 40)

def setup_models():
    """Create initial ML models if they don't exist"""
    
    if os.path.exists("models/cluster_model.pkl"):
        print("✅ Models already exist")
        return True
    
    print("Creating initial models...")
    
    try:
        # Import modules
        from data_generator import MLDataGenerator
        from ml_engine import ClimateMLEngine
        import numpy as np
        
        # Generate training data
        print("Generating training data...")
        data_gen = MLDataGenerator()
        dataset = data_gen.generate_training_dataset(n_users=20)
        
        # Prepare features
        ml_engine = ClimateMLEngine()
        X = []
        y = []
        
        for user in dataset:
            vec = ml_engine.create_behaviour_vector(user["weekly_data"])
            X.append(vec)
            y.append(user["avg_daily_emission"])
        
        X = np.array(X)
        y = np.array(y)
        
        # Train models
        print("Training ML models...")
        ml_engine.train_clusters(dataset, n_clusters=3)
        ml_engine.train_regression_model(X, y)
        
        print("✅ Models created successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error creating models: {e}")
        return False

if __name__ == "__main__":
    success = setup_models()
    sys.exit(0 if success else 1)