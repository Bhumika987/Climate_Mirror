import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
from llm_ollama import OllamaClimateAI

# Page config MUST be first
st.set_page_config(
    page_title="Behavioural Climate Mirror",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .celebrate-section {
        background: linear-gradient(135deg, #FFD166 0%, #06D6A0 100%);
        padding: 20px;
        border-radius: 15px;
        margin: 20px 0;
        text-align: center;
        animation: pulse 2s infinite;
    }
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.02); }
        100% { transform: scale(1); }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'report_generated' not in st.session_state:
    st.session_state.report_generated = False

if 'ai_messages' not in st.session_state:
    st.session_state.ai_messages = [
        {"role": "assistant", "content": "Hi! I'm your Climate AI Assistant. Ask me anything about your environmental impact and how to reduce it! 🌍"}
    ]

# Initialize AI Assistant
if 'climate_ai' not in st.session_state: 
    with st.spinner("Loading AI assistant..."):
        st.session_state.climate_ai = OllamaClimateAI(model_name="llama3.2:3b")
        # Force AI to be available for testing
        st.session_state.climate_ai.llm_available = True

# Sidebar for inputs
with st.sidebar:
    st.header("📋 Your Weekly Habits")
    st.divider()
    
    with st.expander("🍽️ Food Habits", expanded=True):
        deliveries = st.slider("Food deliveries", 0, 10, 3)
        meat_meals = st.slider("Meat-heavy meals", 0, 21, 7)
    
    with st.expander("🚗 Transportation", expanded=True):
        car_km = st.slider("Car travel (km)", 0, 200, 50)
    
    with st.expander("🛍️ Shopping", expanded=True):
        shopping_trips = st.slider("Shopping trips", 0, 10, 3)
        impulse_ratio = st.slider("Impulsive buys %", 0, 100, 30) / 100
    
    with st.expander("📱 Digital", expanded=True):
        streaming_hours = st.slider("Streaming hours", 0, 60, 15)
    
    st.divider()
    
    # Generate button
    if st.button("🪞 **Generate Climate Mirror**", type="primary", use_container_width=True):
        st.session_state.report_generated = True
        st.session_state.user_data = {
            'deliveries': deliveries,
            'meat_meals': meat_meals,
            'car_km': car_km,
            'shopping_trips': shopping_trips,
            'impulse_ratio': impulse_ratio,
            'streaming_hours': streaming_hours
        }
        st.rerun()

# Main content
if not st.session_state.report_generated:
    # Welcome screen
    col1, col2, col3 = st.columns([1, 6, 1])
    with col2:
        st.markdown("""
        <div style='text-align: center; padding: 40px; background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); border-radius: 20px;'>
            <h2 style='color: #2c3e50;'>Welcome to Your Climate Mirror</h2>
            <p style='font-size: 1.2rem; color: #34495e; margin: 20px 0;'>
            ❌ People don't change. <br>
                Because <strong>impact feels invisible.</strong><br><br>
            ✅ <span style='color: #1E88E5; font-weight: bold;'>We make it visible.</span>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.info("👈 **Adjust your habits in the sidebar and click 'Generate Climate Mirror'**")
    
else:
    # Get user data
    data = st.session_state.user_data
    
    # Calculate emissions
    food_kg = data['deliveries'] * 1.2 + data['meat_meals'] * 2.1
    transport_km = data['car_km'] * 0.22 
    shopping_kg = data['shopping_trips'] * 1.5 * (1 + data['impulse_ratio'])
    digital_kg = data['streaming_hours'] * 0.1
    total_kg = food_kg + transport_km + shopping_kg + digital_kg
    
    # Create tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Impact Summary", "📈 Analysis", "🎯 Actions", "🤖 AI Assistant"])
    
    with tab1:
        st.header("Your Environmental Impact")
        
        # Metrics
        cols = st.columns(4)
        metrics = [
            (f"{total_kg:.1f} kg", "Weekly CO₂", "-23% possible"),
            (f"{total_kg/7:.1f} kg", "Daily Average", ""),
            (f"{total_kg*9:.0f} hrs", "AC Equivalent", "That's a lot!"),
            (f"{total_kg/8:.1f}", "Trees Needed", "Monthly")
        ]
        
        for col, (value, label, delta) in zip(cols, metrics):
            with col:
                st.metric(label, value, delta)
        
        # Chart
        st.subheader("Impact Breakdown")
        categories = ['Food', 'Transport', 'Shopping', 'Digital']
        values = [food_kg, transport_km, shopping_kg, digital_kg]
        
        fig = go.Figure(data=[go.Bar(
            x=categories,
            y=values,
            marker_color=['#FF6B6B', '#4ECDC4', '#FFD166', '#118AB2']
        )])
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Human translation
        st.subheader("🧮 What This Means")
        cols = st.columns(2)
        with cols[0]:
            st.write(f"• **AC Usage**: {total_kg*9:.0f} hours")
            st.write(f"• **Phone Charges**: {int(total_kg*1200):,}")
            st.write(f"• **Driving**: {total_kg/0.22:.0f} km")
        with cols[1]:
            st.write(f"• **Trees Needed**: {total_kg/8:.1f} monthly")
            st.write(f"• **Light Bulbs**: {total_kg*24:.0f} hours")
            st.write(f"• **Water**: {total_kg*100:.0f} liters")
    
    with tab2:
        st.header("Behaviour Analysis")
        
        # Social comparison
        st.subheader("👥 Social Comparison")
        avg = 25
        percentile = min(90, max(10, 100 - (total_kg / avg * 50)))
        
        cols = st.columns(3)
        with cols[0]:
            st.metric("You're Better Than", f"{percentile:.0f}%", "of peers")
        with cols[1]:
            diff = total_kg - avg
            status = "Above" if diff > 0 else "Below"
            st.metric("vs Average", f"{status} by", f"{abs(diff):.1f} kg")
        with cols[2]:
            st.metric("6-month Impact", f"{total_kg*26:.0f} kg", f"Needs {total_kg*26/8:.0f} trees")
        
        # Behaviour profile
        st.subheader("📋 Your Behaviour Profile")
        if data['deliveries'] > 5 or data['car_km'] > 100:
            profile = "🚗 Urban Convenience Seeker"
            desc = "Values time and convenience. Open to sustainable alternatives."
        elif total_kg < 15:
            profile = "🌱 Conscious Conservative"
            desc = "Mindful of environmental impact. Could inspire others."
        else:
            profile = "⚖️ Balanced Moderate"
            desc = "Room for optimization. Responsive to behavioural nudges."
        
        st.info(f"**{profile}**\n\n{desc}")
    
    with tab3:
        st.header("Personalized Action Plan")
        
        # Find biggest impact
        impacts = {
            'Food': food_kg,
            'Transport': transport_km,
            'Shopping': shopping_kg,
            'Digital': digital_kg
        }
        biggest = max(impacts, key=impacts.get)
        
        st.success(f"🎯 **Your #1 Opportunity**: Reduce **{biggest}** impact")
        
        # Recommendations
        st.subheader("💡 Recommended Actions")
        
        if biggest == 'Food':
            st.checkbox(f"Reduce deliveries by 2/week (Save {2*1.2:.1f} kg)")
            st.checkbox(f"Try 2 meat-free days (Save {2*2.1:.1f} kg)")
            st.checkbox("Plan meals to reduce waste (Save ~1 kg)")
        
        elif biggest == 'Transport':
            st.checkbox(f"Carpool 20 km/week (Save {20*0.22:.1f} kg)")
            st.checkbox(f"Use public transport for 30 km (Save {30*0.18:.1f} kg)")
            st.checkbox("Combine errands (Save ~2 kg)")
        
        elif biggest == 'Shopping':
            savings = data['shopping_trips'] * 1.5 * data['impulse_ratio'] * 0.5
            st.checkbox(f"Wait 24h before buying (Save {savings:.1f} kg)")
            st.checkbox("Buy in bulk (Save ~1 kg)")
            st.checkbox("Choose sustainable brands (Save ~0.5 kg)")
        
        else:
            st.checkbox(f"Download instead of stream 5 hrs (Save {5*0.1:.1f} kg)")
            st.checkbox("Reduce streaming quality (Save ~0.3 kg)")
            st.checkbox("Turn off auto-play (Save ~0.2 kg)")
        
        # Savings calculator
        st.subheader("💰 Potential Savings Calculator")
        
        # Use session state for calculator to avoid reruns
        if 'calculator_weeks' not in st.session_state:
            st.session_state.calculator_weeks = 4
        if 'calculator_improvement' not in st.session_state:
            st.session_state.calculator_improvement = 20
        
        weeks = st.slider("For how many weeks?", 1, 52, 
                         st.session_state.calculator_weeks, 
                         key="calc_weeks",
                         on_change=lambda: setattr(st.session_state, 'calculator_weeks', st.session_state.calc_weeks))
        
        improvement = st.slider("Percentage improvement", 0, 50, 
                               st.session_state.calculator_improvement,
                               key="calc_improvement",
                               on_change=lambda: setattr(st.session_state, 'calculator_improvement', st.session_state.calc_improvement))
        
        savings = total_kg * (improvement/100) * weeks
        trees_saved = savings / 8
        
        cols = st.columns(2)
        with cols[0]:
            st.metric("CO₂ Saved", f"{savings:.1f} kg")
        with cols[1]:
            st.metric("Trees Equivalent", f"{trees_saved:.1f} trees")
        
        st.divider()
        
        # BALLOONS ONLY WHEN USER CLICKS THESE BUTTONS
        if savings > 50:
            # Button for celebrating achievements - BALLOONS ONLY HERE
            if st.button("🎉 Celebrate My Impact!", type="secondary"):
                st.balloons()
                st.success(f"🎊 Amazing! You'd save {savings:.1f} kg CO₂ - that's like taking a car off the road for {savings/200:.1f} days!")
        
        elif savings > 20:
            # Button for positive impact - BALLOONS ONLY HERE
            if st.button("✅ See My Positive Impact", type="secondary"):
                st.balloons() 
                st.success(f"Great work! You'd save {savings:.1f} kg CO₂ - equivalent to {trees_saved:.1f} trees!")
    
    with tab4:
        st.subheader("🧠 Advanced AI Analysis")
    
        if st.button("Generate AI Behavioural Nudge", type="primary"):
            if st.session_state.report_generated and 'user_data' in st.session_state:
                data = st.session_state.user_data
                with st.spinner("Running advanced AI analysis..."):
                # Create behaviour vector
                    vector = [
                        data['deliveries']/7,
                        data['car_km']/7,
                        data['streaming_hours']/7,
                        data.get('meat_meals', 0)/7,0,  # cab_km (if not in data)
                        data.get('shopping_trips', 0)/7,
                        data.get('impulse_ratio', 0)
                    ]
                
                # Get or create cluster info
                    profile = "Balanced"  # Default profile
                    desc = "Average user habits"
                
                # Check if profile was defined in tab2
                    if 'biggest' in locals():
                        try:
                        # Try to use existing profile
                            if data['deliveries'] > 5 or data['car_km'] > 100:
                                profile = "🚗 Urban Convenience Seeker"
                                desc = "Values time and convenience. Open to sustainable alternatives."
                            elif total_kg < 15:
                                profile = "🌱 Conscious Conservative"
                                desc = "Mindful of environmental impact. Could inspire others."
                            else:
                                profile = "⚖️ Balanced Moderate"
                                desc = "Room for optimization. Responsive to behavioural nudges."
                        except:
                            pass
                
                    cluster_info = {
                        'name': profile,
                        'description': desc
                    }
                
                # Get AI nudge - PASSING user_data for better personalization
                nudge = st.session_state.climate_ai.generate_ai_nudge(vector, cluster_info, data)
                
                st.markdown("### 🎯 AI-Powered Behavioural Nudge")
                st.success(f"**{nudge.get('nudge_text', 'Try one small change this week!')}**")
                st.caption(f"🧠 *Why this works:* {nudge.get('reasoning', 'Based on behavioural science principles')}")
                st.caption(f"📊 *Expected impact:* {nudge.get('expected_impact_kg', 0):.1f} kg CO₂ saved per week")
  
    # Chat interface
        st.subheader("💬 Chat with Climate AI")
    
    # Display chat messages
        for message in st.session_state.ai_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # Chat input
        if prompt := st.chat_input("Ask anything about climate, environment, sustainability..."):
        # Add user message
            st.session_state.ai_messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
        
        # Generate AI response
            with st.chat_message("assistant"):
                with st.spinner("🌱 Thinking ..."):
                # Prepare user context if report is generated
                    user_context = None
                    if st.session_state.report_generated and 'user_data' in st.session_state:
                        data = st.session_state.user_data
                                  
                # Get AI response - now handles ANY environment-related question
                response = st.session_state.climate_ai.get_climate_advice(prompt, user_context)
                st.markdown(response)
        
        # Add assistant response to history
            st.session_state.ai_messages.append({"role": "assistant", "content": response})    
# Footer
st.divider()
st.caption("🌍 Behavioural Climate Mirror | Built with behavioural science & AI | Making climate impact personal.")