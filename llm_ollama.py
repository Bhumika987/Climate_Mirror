import ollama
import json
import re
from typing import Dict, List

class OllamaClimateAI:
    """LLM integration using Ollama"""
    
    def __init__(self, model_name="llama3.2:3b"):
        self.model_name = model_name
        self.llm_available = False
        self.setup_ollama()
    
    def setup_ollama(self):
        """Setup Ollama connection"""
        try:
            # Check if Ollama is running by trying to list models
            models = ollama.list()
            
            # Debug: Print what we get back
            print(f"Ollama response: {models}")
            
            # Handle different response formats
            if isinstance(models, dict):
                if 'models' in models:
                    model_list = models['models']
                    print(f"✅ Found Ollama models: {[m['name'] for m in model_list]}")
                    
                    # Check if our model exists
                    model_exists = any(self.model_name in m['name'] for m in model_list)
                    
                    if model_exists:
                        self.llm_available = True
                        print(f"✅ Model '{self.model_name}' is ready!")
                    else:
                        print(f"⚠️ Model '{self.model_name}' not found in list.")
                        # Use any available model
                        if model_list:
                            self.model_name = model_list[0]['name']
                            self.llm_available = True
                            print(f"✅ Using available model: {self.model_name}")
                        else:
                            print("❌ No models found in list")
                            self.llm_available = False
                else:
                    print(f"⚠️ Unexpected response format - no 'models' key: {models}")
                    self.llm_available = False
            elif isinstance(models, list):
                print(f"✅ Found Ollama models: {models}")
                self.llm_available = True
            else:
                print(f"⚠️ Unknown response type: {type(models)}")
                self.llm_available = False
                
        except Exception as e:
            print(f"❌ Failed to connect to Ollama: {e}")
            print("Trying fallback connection...")
            self.llm_available = False

    def query_ollama(self, prompt: str, system_prompt: str = None) -> str:
        """Query Ollama model"""
        if not self.llm_available:
            return self._fallback_response(prompt)
        
        try:
            messages = []
            
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            
            messages.append({"role": "user", "content": prompt})
            
            print(f"Querying Ollama with model: {self.model_name}")
            
            response = ollama.chat(
                model=self.model_name,
                messages=messages,
                options={
                    "temperature": 0.7,
                    "num_predict": 200
                }
            )
            
            return response['message']['content'].strip()
            
        except Exception as e:
            print(f"Ollama query error: {e}")
            print("Falling back to rule-based response...")
            return self._fallback_response(prompt)
    
    def _fallback_response(self, prompt: str) -> str:
        """Simple fallback responses"""
        prompt_lower = prompt.lower()
        
        responses = {
            "food": "Food deliveries create emissions through packaging and transport. Try cooking at home 2x this week!",
            "car": "Transportation is a major emissions source. Carpooling or public transport can reduce your impact by 30%.",
            "stream": "Digital consumption has a carbon footprint. Downloading instead of streaming saves energy.",
            "tree": "Trees absorb CO₂ over time. Your weekly emissions require several trees working for months.",
            "reduce": "Start with your biggest impact area. Small consistent changes create big differences!",
            "joke": "Why did the tree go to the dentist? For a root canal! 🌳",
            "fact": "A single mature tree can absorb up to 48 pounds of CO₂ per year.",
            "climate": "Every 1°C increase in temperature can reduce crop yields by 3-7%.",
            "default": "I'm your climate assistant! I can help you understand and reduce your environmental impact. 🌍"
        }
        
        for key, response in responses.items():
            if key in prompt_lower:
                return response
        
        return responses["default"]
    
    def generate_climate_story(self, user_data: Dict, impact_data: Dict) -> str:
        """Generate personalized climate story"""
        system_prompt = """You are a helpful climate change assistant. 
        Create encouraging, motivational stories about environmental impact.
        Focus on hope and actionable steps.
        Keep responses under 100 words."""
        
        prompt = f"""
        Create a short, encouraging story about climate impact for someone with these habits:
        
        Weekly Habits:
        - Food deliveries: {user_data.get('deliveries', 0)} times
        - Car travel: {user_data.get('car_km', 0)} kilometers  
        - Streaming: {user_data.get('streaming_hours', 0)} hours
        - Shopping trips: {user_data.get('shopping_trips', 0)} times
        - Meat-heavy meals: {user_data.get('meat_meals', 0)} times
        
        Environmental Impact:
        - Creates {impact_data.get('total_kg', 0)} kg of CO₂ weekly
        - Equivalent to {impact_data.get('ac_hours', 0)} hours of air conditioning
        - Would need {impact_data.get('trees', 0)} trees to absorb monthly
        
        Make it personal, hopeful, and suggest one small achievable change based on their habits.
        """
        
        return self.query_ollama(prompt, system_prompt)
    
    def get_climate_advice(self, question: str, user_context: Dict = None) -> str:
        """Get climate advice - responds to ANYTHING about environment/climate"""
        system_prompt = """You are a climate science expert and environmental enthusiast. 
        Respond to ANY questions related to environment, climate, sustainability, or ecology.
        You can tell jokes, share facts, discuss articles, give advice - anything about environment.
        Be encouraging, accurate, and engaging.
        Keep responses conversational and helpful (3-5 sentences)."""
        
        context_str = ""
        if user_context:
            context_str = f"\n\n[User Context: Weekly CO₂: {user_context.get('total_kg', 0)}kg. Main impact area: {user_context.get('biggest_category', 'general')}.]"
        
        prompt = f"""Question/Request: {question}{context_str}
        
        As a climate and environment expert, respond helpfully. If it's about environment/climate, provide an engaging answer. 
        If it's personal advice, relate it to their context.
        """
        
        return self.query_ollama(prompt, system_prompt)
    
    def generate_personalized_tip(self, user_data: Dict) -> str:
        """Generate personalized climate tip based on user habits"""
        # Calculate impacts
        food_impact = user_data.get('deliveries', 0) * 1.2 + user_data.get('meat_meals', 0) * 2.1
        transport_impact = user_data.get('car_km', 0) * 0.22
        shopping_impact = user_data.get('shopping_trips', 0) * 1.5 * (1 + user_data.get('impulse_ratio', 0))
        digital_impact = user_data.get('streaming_hours', 0) * 0.1
        
        # Find biggest impact
        impacts = {
            'food': food_impact,
            'transport': transport_impact,
            'shopping': shopping_impact,
            'digital': digital_impact
        }
        
        biggest_area = max(impacts, key=impacts.get)
        
        system_prompt = """You are a behavioural change coach.
        Provide specific, actionable climate tips based on user habits.
        Make them personalized and achievable.
        One sentence only. Be encouraging."""
        
        prompt = f"""
        User's weekly habits:
        - Food deliveries: {user_data.get('deliveries', 0)} times
        - Car travel: {user_data.get('car_km', 0)} km
        - Streaming: {user_data.get('streaming_hours', 0)} hours
        - Shopping trips: {user_data.get('shopping_trips', 0)} times
        - Meat-heavy meals: {user_data.get('meat_meals', 0)} times
        - Impulsive buys: {user_data.get('impulse_ratio', 0)*100:.0f}%
        
        Their biggest impact area is: {biggest_area} with {impacts[biggest_area]:.1f} kg CO₂
        
        Give one specific, actionable climate tip for their biggest impact area.
        """
        
        return self.query_ollama(prompt, system_prompt)
    
    def generate_ai_nudge(self, user_vector: List, cluster_info: Dict, user_data: Dict) -> Dict:
        """Generate AI-powered nudge based on user's weekly habits"""
        system_prompt = """You are a behavioural science expert specializing in climate action.
        Create effective nudges for climate action based on specific user habits.
        Format as JSON with: nudge_text, reasoning, expected_impact_kg.
        Make the nudge specific to their actual weekly habits."""
        
        prompt = f"""
        Create a behavioural nudge for climate action based on these WEEKLY habits:
        
        User's WEEKLY habits (not averages):
        - Food deliveries: {user_data.get('deliveries', 0)} times/week
        - Car travel: {user_data.get('car_km', 0)} km/week  
        - Streaming: {user_data.get('streaming_hours', 0)} hours/week
        - Shopping trips: {user_data.get('shopping_trips', 0)} times/week
        - Meat-heavy meals: {user_data.get('meat_meals', 0)} times/week
        - Impulse buy ratio: {user_data.get('impulse_ratio', 0)*100:.0f}%
        
        Behaviour type: {cluster_info.get('name', 'Average')}
        Description: {cluster_info.get('description', '')}
        
        Create a nudge that:
        1. Is SPECIFIC to their WEEKLY habits (use actual numbers)
        2. Suggests one small, measurable change for THIS WEEK
        3. Explains the environmental benefit in kg CO₂
        4. Uses behavioural science principles
        
        Example format: "Try reducing [specific habit] from X to Y this week"
        
        Return ONLY valid JSON with: nudge_text, reasoning, expected_impact_kg
        """
        
        try:
            response = self.query_ollama(prompt, system_prompt)
            
            # Try to extract JSON
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                result = json.loads(json_match.group())
                
                # Calculate expected impact if not provided
                if 'expected_impact_kg' not in result or result['expected_impact_kg'] == 0:
                    # Estimate based on habits
                    if user_data.get('deliveries', 0) > 3:
                        result['expected_impact_kg'] = min(2.5, user_data.get('deliveries', 0) * 0.8)
                    elif user_data.get('car_km', 0) > 50:
                        result['expected_impact_kg'] = min(5.0, user_data.get('car_km', 0) * 0.1)
                    elif user_data.get('meat_meals', 0) > 5:
                        result['expected_impact_kg'] = min(4.2, user_data.get('meat_meals', 0) * 0.6)
                    else:
                        result['expected_impact_kg'] = 1.5
                
                return result
            else:
                # Fallback nudge based on specific habits
                if user_data.get('deliveries', 0) > 3:
                    nudge_text = f"Try reducing food deliveries from {user_data.get('deliveries', 0)} to {max(1, user_data.get('deliveries', 0)-2)} this week"
                    reasoning = "Each delivery saves packaging and transport emissions"
                    impact = min(2.4, user_data.get('deliveries', 0) * 0.8)
                elif user_data.get('car_km', 0) > 50:
                    nudge_text = f"Try carpooling for {min(30, user_data.get('car_km', 0)//2)} km this week"
                    reasoning = "Reduces fuel consumption and emissions per person"
                    impact = min(6.6, user_data.get('car_km', 0) * 0.1)
                else:
                    nudge_text = "Try one meat-free day this week"
                    reasoning = "Reduces agricultural emissions and water usage"
                    impact = 2.1
                
                return {
                    "nudge_text": nudge_text,
                    "reasoning": reasoning,
                    "expected_impact_kg": impact
                }
                
        except Exception as e:
            print(f"Error generating AI nudge: {e}")
            return {
                "nudge_text": "Small changes create big impacts over time. Start today!",
                "reasoning": "Consistency is key for habit formation",
                "expected_impact_kg": 1.0
            }
