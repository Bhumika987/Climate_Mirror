import numpy as np
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import joblib
import os

class ClimateMLEngine:
    """ML engine for behavioural clustering and prediction"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.cluster_model = None
        self.regression_model = None
        self.cluster_descriptions = {}
    
    def create_behaviour_vector(self, user_data):
        """Create 7-dimensional behaviour vector from user data"""
        vectors = []
        
        for day in user_data:
            # Extract features from each day
            meals = day.get('meals', [])
            food_delivery = meals.count('delivery')
            meat_meals = meals.count('meat_heavy')
            
            # Travel features
            travel = day.get('travel', [])
            car_km = 0
            cab_km = 0
            for t in travel:
                mode = t.get('mode', '')
                distance = t.get('distance_km', 0)
                if mode == 'car':
                    car_km += distance
                elif mode == 'cab':
                    cab_km += distance
            
            # Shopping features
            shopping = day.get('shopping', [])
            shopping_freq = len(shopping)
            impulse_ratio = shopping.count('impulsive') / max(1, shopping_freq)
            
            # Digital feature
            streaming_hrs = day.get('streaming_hours', 0)
            
            # Create daily vector
            vector = [
                food_delivery,
                meat_meals,
                car_km,
                cab_km,
                shopping_freq,
                streaming_hrs,
                impulse_ratio
            ]
            vectors.append(vector)
        
        # Return weekly average
        if vectors:
            return np.array(vectors).mean(axis=0)
        return np.zeros(7)
    
    def train_clusters(self, dataset, n_clusters=5):
        """Train K-means clustering model"""
        print(f"Training {n_clusters} behaviour clusters...")
        
        # Extract behaviour vectors
        X = []
        for user in dataset:
            vector = self.create_behaviour_vector(user.get('weekly_data', []))
            X.append(vector)
        
        X = np.array(X)
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Train K-means
        self.cluster_model = KMeans(
            n_clusters=n_clusters,
            random_state=42,
            n_init=10
        )
        clusters = self.cluster_model.fit_predict(X_scaled)
        
        # Create cluster descriptions
        self._create_cluster_descriptions(X, clusters, n_clusters)
        
        # Save models
        if not os.path.exists('models'):
            os.makedirs('models')
        joblib.dump(self.cluster_model, 'models/cluster_model.pkl')
        joblib.dump(self.scaler, 'models/scaler.pkl')
        
        print(f"✅ Trained {n_clusters} behaviour clusters")
        return clusters
    
    def _create_cluster_descriptions(self, X, clusters, n_clusters):
        """Create human-readable cluster descriptions"""
        centers = self.scaler.inverse_transform(self.cluster_model.cluster_centers_)
        
        for i in range(n_clusters):
            center = centers[i]
            size = np.sum(clusters == i)
            
            # Determine cluster type based on features
            if center[0] > 1.5 and center[2] > 5:  # High delivery + car use
                name = "Urban Convenience Seeker"
                desc = "Relies on delivery services and personal transport"
            elif center[1] > 1 and center[4] > 0.5:  # High meat + shopping
                name = "Consumption-Focused"
                desc = "Prefers meat-heavy diets and frequent shopping"
            elif center[2] < 2 and center[0] < 1:  # Low car + delivery
                name = "Conscious Conservative"
                desc = "Mindful of daily habits and environmental impact"
            elif center[5] > 3 and center[6] > 0.4:  # High streaming + impulse
                name = "Digital Comfort Seeker"
                desc = "High digital consumption with impulsive habits"
            else:
                name = "Balanced Moderate"
                desc = "Mixed habits with room for improvement"
            
            self.cluster_descriptions[i] = {
                'name': name,
                'description': desc,
                'size': int(size)
            }
    
    def predict_cluster(self, user_vector):
        """Predict which cluster a user belongs to"""
        # Load models if not loaded
        if self.cluster_model is None:
            model_path = 'models/cluster_model.pkl'
            scaler_path = 'models/scaler.pkl'
            
            if os.path.exists(model_path) and os.path.exists(scaler_path):
                self.cluster_model = joblib.load(model_path)
                self.scaler = joblib.load(scaler_path)
            else:
                # Return default if no model
                return {
                    'cluster_id': -1,
                    'cluster_name': 'Model Not Trained',
                    'description': 'Train the model first',
                    'similar_users': 0
                }
        
        # Scale and predict
        user_scaled = self.scaler.transform([user_vector])
        cluster_id = int(self.cluster_model.predict(user_scaled)[0])
        
        # Get cluster info
        cluster_info = self.cluster_descriptions.get(cluster_id, {})
        
        return {
            'cluster_id': cluster_id,
            'cluster_name': cluster_info.get('name', 'Unknown'),
            'description': cluster_info.get('description', ''),
            'similar_users': cluster_info.get('size', 0)
        }
    
    
    def train_regression_model(self, X, y):
        """Train regression model to predict emissions"""
        print("Training emission prediction model...")
        
        self.regression_model = LinearRegression()
        self.regression_model.fit(X, y)
        
        # Save model
        joblib.dump(self.regression_model, 'models/regression_model.pkl')
        
        score = self.regression_model.score(X, y)
        print(f"✅ Regression model trained (R² = {score:.3f})")
        return self.regression_model
    
    def predict_future_emissions(self, vector, days=180):
        """Predict future emissions based on current behaviour"""
        if self.regression_model is None:
            model_path = 'models/regression_model.pkl'
            if os.path.exists(model_path):
                self.regression_model = joblib.load(model_path)
            else:
                # Fallback calculation
                return np.sum(vector) * 2.5 * days
        
        daily_emission = self.regression_model.predict([vector])[0]
        return daily_emission * days
    
    def calculate_change_probability(self, guilt_score=0.5, percentile=50):
        """Calculate probability user will change behaviour"""
        comparison_gap = 1 - (percentile / 100)
        
        # Simple logistic function
        probability = 1 / (1 + np.exp(-(
            2 * guilt_score +      # Guilt effect
            1.5 * comparison_gap   # Social comparison effect
        )))
        
        return float(round(probability, 3))
    
    def generate_personalized_nudge(self, vector, change_prob):
        """Generate personalized behavioural nudge"""
        # Identify biggest issue
        feature_names = [
            'Food Delivery', 'Meat Meals', 'Car Travel',
            'Cab Travel', 'Shopping', 'Streaming', 'Impulse Ratio'
        ]
        
        if len(vector) > 0:
            max_idx = np.argmax(vector[:5])  # Focus on first 5 (most impactful)
            issue = feature_names[max_idx]
        else:
            issue = "General Habits"
            max_idx = 0
        
        # Determine tone based on change probability
        if change_prob > 0.7:
            tone = "You're ready for change! "
            nudge_type = "challenge"
        elif change_prob > 0.4:
            tone = "Consider this: "
            nudge_type = "suggestion"
        else:
            tone = "Did you know? "
            nudge_type = "awareness"
        
        # Nudge messages
        nudges = [
            f"{tone}Swap 2 food deliveries for home cooking this week (40% reduction)",
            f"{tone}Try 1 meat-free day this week (30% reduction)",
            f"{tone}Bike instead of driving for short trips (25% reduction)",
            f"{tone}Use public transport for half your trips (35% reduction)",
            f"{tone}Wait 24 hours before non-essential purchases (60% reduction)",
            f"{tone}Download instead of streaming on mobile data (70% reduction)",
            f"{tone}Avoid 1 impulsive purchase this month (50% reduction)"
        ]
        
        nudge_text = nudges[max_idx] if max_idx < len(nudges) else f"{tone}Start with small changes!"
        
        # Potential reduction percentages
        reductions = [40, 30, 25, 35, 60, 70, 50]
        potential_reduction = reductions[max_idx] if max_idx < len(reductions) else 30
        
        return {
            'nudge_text': nudge_text,
            'nudge_type': nudge_type,
            'focus_area': issue,
            'potential_reduction': potential_reduction,
            'confidence': change_prob * 100
        }