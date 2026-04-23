
from behavioural_model import BehaviouralClimateModel
from data_generator import UserDataGenerator
from ml_engine import ClimateMLEngine
import numpy as np
import os

def main():
    print("=" * 60)
    print("🌍 BEHAVIOURAL CLIMATE MIRROR - WORKING VERSION")
    print("=" * 60)
    
    # Initialize components
    print("\n1. Initializing components...")
    climate_model = BehaviouralClimateModel()
    data_gen = UserDataGenerator()
    ml_engine = ClimateMLEngine()
    
    print("✅ All components initialized")
    
    # Generate sample data
    print("\n2. Generating user data...")
    user_data = data_gen.generate_weekly_data('urban_convenience', 'demo_user')
    print(f"✅ Generated {len(user_data)} days of data")
    
    # Calculate emissions
    print("\n3. Calculating environmental impact...")
    report = climate_model.generate_weekly_report(user_data)
    print(f"✅ Weekly emissions: {report['weekly_total_kg']} kg CO₂")
    
    # Create behaviour vector
    print("\n4. Creating behaviour vector for ML...")
    behaviour_vector = ml_engine.create_behaviour_vector(user_data)
    print(f"✅ Behaviour vector: {behaviour_vector}")
    
    # Train models if needed
    print("\n5. Checking ML models...")
    if not os.path.exists('models/cluster_model.pkl'):
        print("Training models for the first time...")
        
        # Create training data
        training_data = []
        profiles = ['eco_conscious', 'urban_convenience', 'balanced']
        
        for i in range(30):
            profile = np.random.choice(profiles)
            weekly_data = data_gen.generate_weekly_data(profile, f"train_{i}")
            
            # Calculate emissions
            emissions = []
            for day in weekly_data:
                daily = climate_model.calculate_daily_emissions(day)
                emissions.append(daily['total'])
            
            training_data.append({
                'weekly_data': weekly_data,
                'avg_emission': np.mean(emissions)
            })
        
        # Prepare for ML
        X = []
        y = []
        for user in training_data:
            vec = ml_engine.create_behaviour_vector(user['weekly_data'])
            X.append(vec)
            y.append(user['avg_emission'])
        
        X = np.array(X)
        y = np.array(y)
        
        # Train
        ml_engine.train_clusters(training_data, n_clusters=3)
        ml_engine.train_regression_model(X, y)
        print("✅ ML models trained")
    else:
        print("✅ Using pre-trained models")
    
    # ML Analysis
    print("\n6. Running ML analysis...")
    
    # Cluster prediction
    cluster_info = ml_engine.predict_cluster(behaviour_vector)
    print(f"✅ Cluster: {cluster_info['cluster_name']}")
    
    # Future prediction
    future_emissions = ml_engine.predict_future_emissions(behaviour_vector, 180)
    print(f"✅ 6-month prediction: {future_emissions:.0f} kg")
    
    # Change probability
    change_prob = ml_engine.calculate_change_probability(
        guilt_score=0.6,
        percentile=report['social_comparison']['percentile_better_than']
    )
    print(f"✅ Change probability: {change_prob * 100:.1f}%")
    
    # Personalized nudge
    nudge = ml_engine.generate_personalized_nudge(behaviour_vector, change_prob)
    print(f"✅ Nudge generated")
    
    # Display Results
    print("\n" + "=" * 60)
    print("🪞 YOUR CLIMATE MIRROR RESULTS")
    print("=" * 60)
    
    print(f"\n📊 ENVIRONMENTAL IMPACT")
    print(f"   Weekly Total: {report['weekly_total_kg']} kg CO₂")
    print(f"   Daily Average: {report['daily_average_kg']} kg")
    print(f"   Highest Impact: {report['highest_impact_category']}")
    
    print(f"\n👥 BEHAVIOUR PROFILE")
    print(f"   • {cluster_info['cluster_name']}")
    print(f"   • {cluster_info['description']}")
    print(f"   • Similar to {cluster_info['similar_users']} users")
    
    print(f"\n🧮 HUMAN TRANSLATION")
    trans = report['human_translation']
    print(f"   • {trans['ac_hours']} hours of AC")
    print(f"   • {trans['phone_charges']:,} phone charges")
    print(f"   • {trans['car_km']} km of driving")
    
    print(f"\n📅 FUTURE PREDICTION (6 months)")
    print(f"   • {future_emissions:.0f} kg CO₂")
    trees_needed = future_emissions / 8  # Simplified
    print(f"   • Would need {trees_needed:.0f} trees to absorb")
    
    print(f"\n🎯 PERSONALIZED NUDGE")
    print(f"   • {nudge['nudge_text']}")
    print(f"   • Focus: {nudge['focus_area']}")
    print(f"   • Potential: {nudge['potential_reduction']}% reduction")
    
    print(f"\n📈 CHANGE LIKELIHOOD: {change_prob * 100:.1f}%")
    if change_prob > 0.7:
        print("   🚀 High - You're ready for action!")
    elif change_prob > 0.4:
        print("   ⚡ Moderate - Small steps will help")
    else:
        print("   💡 Awareness phase - Start with one change")
    
    print("\n" + "=" * 60)
    print("✅ ANALYSIS COMPLETE")
    print("=" * 60)
    
    # Save results
    import json
    results = {
        'weekly_emissions': report['weekly_total_kg'],
        'cluster': cluster_info,
        'future_prediction': future_emissions,
        'change_probability': change_prob,
        'nudge': nudge
    }
    
    with open('climate_mirror_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n💾 Results saved to 'climate_mirror_results.json'")

if __name__ == "__main__":
    main()