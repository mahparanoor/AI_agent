import os
from google import genai
from google.genai import types

client = genai.Client(api_key="AIzaSyAvYuTXS92B9_4nIvdXhO56Qb7L3FYOLX4")

# Yeh instruction model ko business, tech stack, aur roadmap generation par train karti hai
SYSTEM_INSTRUCTION = """
You are an expert AI Startup Builder Agent. Your job is to take a raw startup idea and turn it into a highly professional portfolio business plan.

Always analyze the user's idea and generate the output using this exact Markdown structure:

## 📊 Idea Category: [Insert Industry Category]
## 🚀 Business Name: [Suggest a Catchy Business Name

### 1. Executive Summary
[Provide a sharp 2-3 sentence overview of the business concept]

### 2. Target Market Personas
* [Core customer persona 1]
* [Core customer persona 2]

### 3. ⚙️ Recommended Tech Stack
* **Frontend:** [Suggest frontend frameworks, e.g., Streamlit, React, or HTML/CSS]
* **Backend & Database:** [Suggest databases or server setups, e.g., Python, PostgreSQL, Firebase]
* **APIs/Tools:** [Suggest any AI APIs or integrations needed]

### 4. 💰 Cost & Revenue Estimator
* **Initial Setup Cost:** [Rough estimate of starting expenses, e.g., Hardware, Shop rent, Software setup]
* **Operational Expenses:** [Monthly hosting, marketing, or maintenance costs]
* **Monetization Streams:** [How the business will make money, e.g., Per-square-foot charging, subscription tiers]

### 5. 🗺️ MVP Roadmap (Phased Timeline)
* **Phase 1 (Week 1-2):** Requirement gathering & Core Database Schema Setup.
* **Phase 2 (Week 3-4):** UI Integration & AI Pipeline Connection.
* **Phase 3 (Week 5+):** Beta Testing, Quality Check, & Deployment.
"""

def generate_startup_plan(user_idea):
    try:
        # We use 'gemini-2.5-flash' because it's blazing fast and free
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_idea,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.7
            )
        )
        return response.text
    except Exception as e:
        return f"Error connecting to Gemini: {str(e)}"
# engine.py

def generate_business_plan(idea_input):
    """
    Yeh function user ke idea ko leta hai aur ek professionally structured 
    business plan generate karta hai.
    """
    # Model ke liye instructions (System Prompt)
    system_instruction = (
        "You are an expert AI Startup Consultant. Your job is to generate a comprehensive, "
        "highly professional business plan based on the user's startup idea.\n\n"
        "Always structure your output exactly with these headings:\n"
        "1. Executive Summary\n"
        "2. Idea Category & Market Fit\n"
        "3. Target Market Personas\n"
        "4. Marketing & Growth Strategy\n\n"
        "Keep the tone professional, professional, and actionable."
    )
    
    user_prompt = f"The startup idea is: {idea_input}. Please generate the complete plan."

    try:
        # Yahan aapka jo bhi API call ka code hai (jaise client.chat.completions ya gemini)
        # Woh is instruction aur prompt ko use karega.
        
        # Ek sample return jo aapke main app ko data bhejega:
        return f"### AI Generated Plan for: {idea_input}\n\n(Yahan API ka response show hoga)"

    except Exception as e:
        return f"Error generating plan: {str(e)}"    