import random
from datetime import datetime, timedelta
import numpy as np

class UserDataGenerator:
    """Generate realistic user habit data for testing"""
    
    def __init__(self):
        self.behaviour_profiles = {
            'eco_conscious': {
                'meals': ['home_cooked', 'home_cooked', 'home_cooked'],
                'travel_modes': ['walk', 'bike', 'walk'],
                'shopping_freq': 0.3,  # 30% chance per day
                'streaming_range': (0.5, 2),
            },
            'urban_convenience': {
                'meals': ['delivery', 'meat_heavy', 'delivery'],
                'travel_modes': ['cab', 'car', 'cab'],
                'shopping_freq': 0.6,
                'streaming_range': (2, 4),
            },
            'balanced': {
                'meals': ['home_cooked', 'delivery', 'home_cooked'],
                'travel_modes': ['walk', 'car', 'bike'],
                'shopping_freq': 0.4,
                'streaming_range': (1, 3),
            }
        }
    
    def generate_weekly_data(self, profile_type='urban_convenience', user_id="user_001"):
        """Generate 7 days of habit data"""
        profile = self.behaviour_profiles[profile_type]
        data = []
        
        for i in range(7):
            date = datetime.now() - timedelta(days=6-i)
            
            # Generate meals (2-3 per day)
            meals = random.sample(profile['meals'], k=random.randint(2, 3))
            
            # Generate travel (2-3 trips per day)
            travel_modes = random.sample(profile['travel_modes'], k=random.randint(2, 3))
            travel = [{'mode': mode, 'distance_km': random.uniform(2, 10)} 
                     for mode in travel_modes]
            
            # Generate shopping (probabilistic)
            shopping = []
            if random.random() < profile['shopping_freq']:
                shopping_type = 'impulsive' if random.random() > 0.7 else 'essential'
                shopping.append(shopping_type)
            
            # Generate streaming hours
            streaming_hours = random.uniform(*profile['streaming_range'])
            
            day_data = {
                'user_id': user_id,
                'date': date.strftime('%Y-%m-%d'),
                'meals': meals,
                'travel': travel,
                'shopping': shopping,
                'streaming_hours': streaming_hours,
                'profile_type': profile_type
            }
            
            data.append(day_data)
        
        return data
    
    def generate_multiple_users(self, n_users=50):
        """Generate dataset for clustering"""
        all_data = []
        profiles = list(self.behaviour_profiles.keys())
        
        for i in range(n_users):
            profile = random.choice(profiles)
            user_id = f"user_{i+1:03d}"
            weekly_data = self.generate_weekly_data(profile, user_id)
            all_data.extend(weekly_data)
        
        return all_data


class MLDataGenerator:
    """Generate enhanced dataset for ML training"""
    
    def __init__(self):
        self.user_gen = UserDataGenerator()
    
    def generate_training_dataset(self, n_users=50):
        """Generate dataset with emissions for ML training"""
        print(f"Generating training data for {n_users} users...")
        
        # Import here to avoid circular imports
        from behavioural_model import BehaviouralClimateModel
        
        dataset = []
        profiles = ['eco_conscious', 'urban_convenience', 'balanced']
        
        for i in range(n_users):
            profile = np.random.choice(profiles, p=[0.2, 0.5, 0.3])
            user_id = f"train_user_{i:04d}"
            
            # Generate 1 week of data for each user
            weekly_data = self.user_gen.generate_weekly_data(profile, user_id)
            
            # Calculate emissions for each day
            model = BehaviouralClimateModel()
            emissions = []
            for day in weekly_data:
                daily_emission = model.calculate_daily_emissions(day)
                emissions.append(daily_emission['total'])
            
            avg_daily_emission = np.mean(emissions)
            
            dataset.append({
                'user_id': user_id,
                'profile': profile,
                'weekly_data': weekly_data,
                'avg_daily_emission': avg_daily_emission,
                'total_weekly_emission': sum(emissions)
            })
            
            if (i + 1) % 10 == 0:
                print(f"  Generated {i + 1}/{n_users} users")
        
        print(f"Generated {len(dataset)} user records")
        return dataset
    
    def prepare_ml_features(self, dataset):
        """Prepare X (features) and y (target) for ML"""
        # Import here to avoid circular imports
        from ml_engine import ClimateMLEngine
        
        ml_engine = ClimateMLEngine()
        
        X = []
        y = []
        
        for user in dataset:
            # Create behaviour vector
            vector = ml_engine.create_behaviour_vector(user['weekly_data'])
            X.append(vector)
            
            # Target: average daily emissions
            y.append(user['avg_daily_emission'])
        
        return np.array(X), np.array(y)