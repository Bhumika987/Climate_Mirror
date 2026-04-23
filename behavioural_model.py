import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Tuple

class BehaviouralClimateModel:
    """
    Core behavioural-to-climate translation engine
    Converts daily habits into environmental impact
    """
    
    def __init__(self, region: str = "urban_india"):
        self.region = region
        
        # BEHAVIOUR CATEGORIES (MVP - 4 core areas)
        self.categories = {
            'food': ['home_cooked', 'delivery', 'meat_heavy'],
            'travel': ['walk', 'bike', 'car', 'cab'],
            'shopping': ['none', 'essential', 'impulsive'],
            'digital': ['streaming_hours']
        }
        
        # EMISSION FACTORS (kg CO₂ per unit - rough estimates)
        # Based on research papers + local adjustments
        self.emission_factors = {
            # FOOD (per meal/order)
            'home_cooked_veg': 0.8,    # kg CO₂
            'home_cooked_meat': 2.1,   # kg CO₂
            'food_delivery': 1.2,      # kg CO₂ (packaging + transport)
            'meat_heavy_meal': 3.5,    # kg CO₂
            
            # TRAVEL (per km)
            'walk': 0.0,
            'bike': 0.0,
            'car': 0.22,    # kg CO₂/km (petrol car)
            'cab': 0.18,    # kg CO₂/km (shared assumption)
            
            # SHOPPING (per event)
            'essential_shopping': 1.0,  # kg CO₂ (transport + packaging)
            'impulsive_shopping': 2.5,  # kg CO₂ (extra waste + urgency transport)
            
            # DIGITAL (per hour)
            'streaming_hd': 0.1,       # kg CO₂/hour
        }
        
        # COMPARISON BASELINES (for social norm nudge)
        self.baselines = {
            'urban_india': {
                'weekly_avg_kg': 25.0,  # Average urban Indian weekly footprint
                'low_impact': 15.0,     # Eco-conscious baseline
                'high_impact': 35.0,    # High-consumption baseline
            }
        }
        
        # TRANSLATION METRICS (for emotional framing)
        self.translation_metrics = {
            'ac_hours_per_kg': 9.0,     # 1 kg CO₂ = 9 hours of 1.5 ton AC
            'tree_months_per_kg': 1.5,  # 1 kg CO₂ = 1.5 months for tree to absorb
            'phone_charges_per_kg': 1200,  # Smartphone charges equivalent
        }
    
    def calculate_daily_emissions(self, user_data: Dict) -> Dict:
        """
        Convert user's daily habits to CO₂ emissions
        """
        emissions = {
            'food': 0.0,
            'travel': 0.0,
            'shopping': 0.0,
            'digital': 0.0,
            'total': 0.0
        }
        
        # FOOD CALCULATION
        if 'meals' in user_data:
            for meal in user_data['meals']:
                if meal == 'delivery':
                    emissions['food'] += self.emission_factors['food_delivery']
                elif meal == 'meat_heavy':
                    emissions['food'] += self.emission_factors['meat_heavy_meal']
                elif meal == 'home_cooked':
                    emissions['food'] += self.emission_factors['home_cooked_veg']
        
        # TRAVEL CALCULATION
        if 'travel' in user_data:
            for travel in user_data['travel']:
                mode, distance = travel['mode'], travel.get('distance_km', 5)
                if mode in ['car', 'cab']:
                    emissions['travel'] += distance * self.emission_factors[mode]
        
        # SHOPPING CALCULATION
        if 'shopping' in user_data:
            for shop in user_data['shopping']:
                if shop == 'impulsive':
                    emissions['shopping'] += self.emission_factors['impulsive_shopping']
                elif shop == 'essential':
                    emissions['shopping'] += self.emission_factors['essential_shopping']
        
        # DIGITAL CALCULATION
        if 'streaming_hours' in user_data:
            emissions['digital'] = user_data['streaming_hours'] * self.emission_factors['streaming_hd']
        
        emissions['total'] = sum([emissions[k] for k in ['food', 'travel', 'shopping', 'digital']])
        
        return emissions
    
    def translate_to_human_terms(self, kg_co2: float) -> Dict:
        """
        Convert kg CO₂ to human-understandable equivalents
        """
        return {
            'ac_hours': round(kg_co2 * self.translation_metrics['ac_hours_per_kg'], 1),
            'tree_months': round(kg_co2 * self.translation_metrics['tree_months_per_kg'], 1),
            'phone_charges': int(kg_co2 * self.translation_metrics['phone_charges_per_kg']),
            'car_km': round(kg_co2 / self.emission_factors['car'], 1),
        }
    
    def calculate_social_comparison(self, user_emissions: float) -> Dict:
        """
        Compare user's emissions with others in their region
        """
        baseline = self.baselines.get(self.region, self.baselines['urban_india'])
        avg = baseline['weekly_avg_kg']
        
        if user_emissions < baseline['low_impact']:
            percentile = np.random.uniform(10, 30)  # Better than 70-90%
            rating = "eco_hero"
        elif user_emissions < avg:
            percentile = np.random.uniform(30, 50)  # Better than 50-70%
            rating = "conscious"
        elif user_emissions < baseline['high_impact']:
            percentile = np.random.uniform(50, 70)  # Better than 30-50%
            rating = "average"
        else:
            percentile = np.random.uniform(70, 90)  # Better than 10-30%
            rating = "high_impact"
        
        return {
            'percentile_better_than': round(100 - percentile, 1),
            'rating': rating,
            'comparison': f"Your emissions are {round(user_emissions/avg*100)}% of average",
            'peer_group': "urban professionals, age 25-40"
        }
    
    def generate_weekly_report(self, daily_data: List[Dict]) -> Dict:
        """
        Generate weekly behavioural mirror report
        """
        weekly_emissions = []
        behaviour_pattern = []
        
        for day_data in daily_data:
            daily = self.calculate_daily_emissions(day_data)
            weekly_emissions.append(daily['total'])
            behaviour_pattern.append({
                'date': day_data.get('date', datetime.now().date()),
                'categories': {k: daily[k] for k in ['food', 'travel', 'shopping', 'digital']}
            })
        
        weekly_total = sum(weekly_emissions)
        
        # Calculate behavioural insights
        avg_daily = weekly_total / len(weekly_emissions)
        max_day = max(weekly_emissions)
        worst_category = max(
            ['food', 'travel', 'shopping', 'digital'],
            key=lambda x: sum([d['categories'][x] for d in behaviour_pattern])
        )
        
        # Generate predictions
        six_month_prediction = weekly_total * 26  # 26 weeks in 6 months
        trees_needed = six_month_prediction / (12 / self.translation_metrics['tree_months_per_kg'])
        
        return {
            'weekly_total_kg': round(weekly_total, 1),
            'daily_average_kg': round(avg_daily, 1),
            'peak_day_kg': round(max_day, 1),
            'highest_impact_category': worst_category,
            'human_translation': self.translate_to_human_terms(weekly_total),
            'social_comparison': self.calculate_social_comparison(weekly_total),
            'six_month_prediction': {
                'total_kg': round(six_month_prediction, 1),
                'trees_needed': round(trees_needed, 1),
                'ac_years': round(six_month_prediction * self.translation_metrics['ac_hours_per_kg'] / 8760, 1)
            },
            'behaviour_pattern': behaviour_pattern
        }