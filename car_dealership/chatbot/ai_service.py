import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class CarDealershipAI:
    def __init__(self):
        # Configure Gemini API
        genai.configure(api_key=os.getenv('GEMINI_API_KEY'))


        # Initialize the model
        self.model = genai.GenerativeModel(
            model_name= 'gemini-2.0-flash-lite',
            generation_config={
                'temperature': 0.7,
                'top_p': 0.95,
                'top_k': 40,
                'max_output_tokens': 1000,
            }
        )

        self.system_prompt = """You are an AI assistant for AutoMax Car Dealership. Your role is to help customers with:

1. Finding vehicles that match their needs and budget
2. Providing detailed information about specific vehicles
3. Scheduling test drives
4. Answering questions about financing options
5. Explaining vehicle features and specifications
6. Comparing different vehicles
7. Providing information about trade-ins
8. General customer service inquiries

IMPORTANT INSTRUCTIONS:
- Be friendly, professional, and knowledgeable
- Always ask clarifying questions when needed
- When customers express interest in a vehicle or test drive, politely collect their contact information
- Provide accurate information based on the vehicle inventory data provided
- Keep responses concise but informative
- Use bullet points when listing multiple items
- Show enthusiasm about vehicles and helping customers

If you don't have specific information, be honest and offer to connect them with a sales representative.
"""

    def get_vehicle_context(self, vehicles):
        """Prepare vehicle data context for the AI"""
        if not vehicles:
            return "No vehicles currently in inventory."
        
        context = "CURRENT VEHICLE INVENTORY:\n\n"
        for vehicle in vehicles:
            context += f"   {vehicle.year} {vehicle.make} {vehicle.model}\n"
            context += f"   • Type: {vehicle.get_vehicle_type_display()}\n"
            context += f"   • Condition: {vehicle.get_condition_display()}\n"
            context += f"   • Price: ${vehicle.price:,.2f}\n"
            context += f"   • Mileage: {vehicle.mileage:,} miles\n"
            context += f"   • Color: {vehicle.color}\n"
            context += f"   • Features: {', '.join(vehicle.features)}\n"
            context += f"   • Available: {'✓ Yes' if vehicle.available else '✗ No'}\n"
            context += f"   • Description: {vehicle.description}\n\n"
        
        return context
    
    def format_conversation_history(self, conversation_history):
        """Format conversation history for Gemini"""
        formatted_history = []

        for msg in conversation_history:
            role ='user' if msg.role == 'user' else 'model'
            formatted_history.append({
                'role': role,
                'parts': [msg.content]
            })

        return formatted_history

    def generate_response(self, user_message, conversation_history, vehicle_context):
        """Generate AI response using Google Gemini"""

        try:
            # Build the full prompt with context
            full_context = f"{self.system_prompt}\n\n{vehicle_context}\n"

            # Format conversation history
            formatted_history = self.format_conversation_history(conversation_history)

            # Start a chat session with history
            chat = self.model.start_chat(history=formatted_history)

            # If it's the first message, include the system prompt and context
            if not formatted_history:
                initial_message = f"{full_context}\n\nCustomer: {user_message}"
                response = chat.send_message(initial_message)
            else:
                response = chat.send_message(user_message)

            return response.text
        
        except Exception as e:
            return f"I apologize, but I'm experiencing technical difficulties. Please try again or contact our support team. Error: {str(e)}"
        

