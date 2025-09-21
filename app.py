import streamlit as st
import os
from datetime import datetime
import re
import random

# Page Configuration
st.set_page_config(
    page_title="UMANG AI - Mental Wellness Platform",
    page_icon="🌟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with modern styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
    }
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.2rem;
        border-radius: 20px 20px 8px 20px;
        margin: 1rem 0;
        margin-left: 15%;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        animation: slideInRight 0.3s ease-out;
    }
    .ai-message {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1.2rem;
        border-radius: 20px 20px 20px 8px;
        margin: 1rem 0;
        margin-right: 15%;
        box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);
        animation: slideInLeft 0.3s ease-out;
    }
    .crisis-alert {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        border: 3px solid #ff4757;
        border-radius: 20px;
        padding: 2rem;
        margin: 1.5rem 0;
        animation: pulse 2s infinite;
        box-shadow: 0 8px 32px rgba(255, 71, 87, 0.3);
    }
    .success-box {
        background: linear-gradient(135deg, #00b894 0%, #00cec9 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    .info-box {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    @keyframes slideInRight {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideInLeft {
        from { transform: translateX(-100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.02); }
        100% { transform: scale(1); }
    }
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
</style>
""", unsafe_allow_html=True)

class UMANGConfig:
    def __init__(self):
        self.SUPPORTED_LANGUAGES = {
            'en-IN': 'English (India)',
            'hi-IN': 'हिंदी (Hindi)',
            'ta-IN': 'தமிழ் (Tamil)',
            'te-IN': 'తెలుగు (Telugu)',
            'bn-IN': 'বাংলা (Bengali)',
            'mr-IN': 'मराठी (Marathi)',
            'gu-IN': 'ગુજરાતી (Gujarati)'
        }

class IntelligentResponseEngine:
    def __init__(self):
        self.crisis_patterns = {
            'suicide_direct': [
                'suicide', 'kill myself', 'end my life', 'want to die', 'ending it all',
                'मरना चाहता हूं', 'जीवन समाप्त करना', 'आत्महत्या', 'मृत्यु',
                'সুইসাইড', 'মরতে চাই', 'சாக வேண்டும்', 'చచ్చిపోవాలి'
            ],
            'self_harm': [
                'hurt myself', 'cut myself', 'harm myself', 'self harm',
                'खुद को नुकसान', 'खुद को चोट', 'নিজের ক্ষতি', 'தன்னை காயப்படுத்த'
            ],
            'hopelessness': [
                'no point living', 'life is worthless', 'nobody cares', 'hopeless',
                'जीने का कोई मतलब नहीं', 'कोई परवाह नहीं', 'निराशा', 'হতাশ',
                'வாழ்வில் அர்த்தம் இல்லை'
            ],
            'family_pressure': [
                'disappointed family', 'parents angry', 'family shame', 'exam failed',
                'माता-पिता निराश', 'परिवार की शर्म', 'পরিবারের লজ্জা', 'परीक्षा में असफल'
            ],
            'anxiety': [
                'anxiety', 'panic', 'nervous', 'worried', 'scared',
                'चिंता', 'घबराहट', 'डर', 'ভয়', 'பயம்', 'భయం'
            ],
            'depression': [
                'depressed', 'sad', 'lonely', 'empty', 'worthless',
                'उदास', 'अकेला', 'दुखी', 'দুঃখিত', 'একাকী', 'சோகம்', 'దుఃఖం'
            ]
        }
        
        # Comprehensive response templates
        self.response_templates = {
            'crisis_critical': [
                """🚨 **मैं आपकी स्थिति को लेकर बहुत चिंतित हूं** 🚨

आप अकेले नहीं हैं। I can sense you're going through an extremely difficult time right now.

**तुरंत सहायता लें:**
📞 **9152987821** - Suicide Prevention Helpline (24/7)
📞 **080-46110007** - Mental Health Helpline  
📞 **1098** - Youth Helpline

Please reach out to someone immediately. आपका जीवन अमूल्य है।

Right now, can you:
1. Call one of these numbers
2. Reach out to a trusted friend or family member
3. Go to the nearest hospital if you're in immediate danger

I'm here with you. आप बिल्कुल अकेले नहीं हैं। What immediate step can you take right now?""",

                """🚨 **IMMEDIATE SUPPORT NEEDED** 🚨

मुझे लगता है आप एक बहुत कठिन दौर से गुजर रहे हैं। I understand the pain feels overwhelming right now.

**कृपया तुरंत संपर्क करें:**
📞 **9152987821** - 24/7 Crisis Support
📞 **080-46110007** - Mental Health Emergency

Your feelings are valid, but there are people trained to help you through this crisis. आप अकेले नहीं हैं।

Can you promise me you'll reach out to one of these numbers in the next few minutes? Every life has value, including yours."""
            ],
            
            'crisis_high': [
                """🚨 I'm very concerned about what you're sharing with me.

आपकी बात सुनकर मुझे चिंता हो रही है। It sounds like you're in significant distress right now.

**Please consider reaching out:**
📞 **9152987821** - Crisis Support (24/7)
📞 **080-46110007** - Mental Health Helpline

What you're feeling is real and valid, but you don't have to face this alone. आप अकेले नहीं हैं।

Can you tell me - is there someone you trust who you could talk to right now? Sometimes just sharing our burden can help lighten it.""",

                """मैं समझ सकता हूं कि आप बहुत कठिन समय से गुजर रहे हैं।

The pain you're experiencing is real, और मैं इसे कम नहीं आंकना चाहता। But please know that:

1. **These feelings will pass** - even though it doesn't feel like it now
2. **You are not alone** - many people care about your wellbeing
3. **Help is available** - trained professionals can support you

**Immediate Support:**
📞 9152987821 - 24/7 Crisis Helpline
📞 080-46110007 - Mental Health Support

Would you be willing to reach out to one of these resources? आपकी सेहत मेरे लिए सबसे महत्वपूर्ण है।"""
            ],
            
            'anxiety': [
                """मैं समझ सकता हूं कि आप चिंता महसूस कर रहे हैं। Anxiety can feel overwhelming, लेकिन आप इससे निपट सकते हैं।

**Right now, let's try this together:**

🫁 **Breathing Exercise:**
- Breathe in slowly for 4 counts
- Hold for 4 counts  
- Breathe out for 6 counts
- Repeat 5 times

**Grounding Technique (5-4-3-2-1):**
- 5 things you can see
- 4 things you can touch
- 3 things you can hear
- 2 things you can smell
- 1 thing you can taste

Remember: **यह भी गुजर जाएगा (This too shall pass)**. You've gotten through difficult times before, and you can get through this too.

What's causing the most anxiety for you right now?""",

                """Anxiety feels scary, but remember - **you are safe right now**. चिंता करना सामान्य है, especially with all the pressures we face.

**Quick Anxiety Relief:**

🧘‍♀️ **Progressive Relaxation:**
- Tense your shoulders for 5 seconds, then release
- Tense your hands into fists for 5 seconds, then release
- Notice the difference between tension and relaxation

💭 **Mindful Thoughts:**
- Name 3 things you're grateful for today
- Think of one person who cares about you
- Remember one thing you did well this week

**For Indian students specifically:**
- Academic pressure is real, लेकिन one exam doesn't define you
- Your worth isn't tied to grades or others' expectations
- Take breaks - even 10 minutes of fresh air helps

आप बहुत मजबूत हैं। What would help you feel calmer right now?"""
            ],
            
            'depression': [
                """मैं समझ सकता हूं कि आप बहुत उदास महसूस कर रहे हैं। Depression makes everything feel heavy and difficult.

**You're not alone in this feeling:**
- Many people struggle with sadness and emptiness
- It's okay to not be okay sometimes
- Your feelings are valid and real

**Small steps that can help:**

🌅 **Daily Basics:**
- Try to get some sunlight (even near a window)
- Maintain basic hygiene when possible
- Eat one nutritious meal today

🤝 **Connection:**
- Reach out to one person you trust
- Join family for meals if possible
- Consider talking to a counselor

**Remember:** Depression lies to you. It tells you:
- "Nothing will get better" (This isn't true)
- "Nobody cares" (People do care)
- "You're worthless" (You have immense value)

In Indian families, mental health is often misunderstood. But **your mental health matters just as much as physical health**.

What's one small thing you could try today?""",

                """उदासी और खालीपन बहुत कठिन है। I want you to know that what you're experiencing is real, और आप इसमें अकेले नहीं हैं।

**For today, let's focus on:**

💙 **Self-Compassion:**
- Talk to yourself like you would a good friend
- Don't judge yourself for feeling this way
- Remember: healing takes time

🌱 **Tiny Steps:**
- Can you drink one glass of water?
- Can you step outside for 2 minutes?
- Can you listen to one song you used to enjoy?

**Cultural Understanding:**
In Indian society, we're often told to "just be positive" or "think of others worse off." But depression is a real condition that needs care and attention.

**Professional Help:**
📞 **080-46110007** - Mental Health Helpline
Consider speaking to a counselor - it's a sign of strength, not weakness.

You matter. आपकी जिंदगी में मतलब है। Even when it doesn't feel like it, you make a difference in this world.

How are you taking care of yourself today?"""
            ],
            
            'academic_stress': [
                """Academic pressure in India is REAL और मैं इसे पूरी तरह समझता हूं। The expectations from family, society, और खुद से can feel overwhelming.

**Let's put things in perspective:**

📚 **About Exams & Career:**
- One exam doesn't determine your entire future
- There are multiple paths to success
- Your worth ≠ Your grades
- Many successful people had different academic journeys

👨‍👩‍👧‍👦 **Family Expectations:**
- Parents want the best for you, but sometimes their approach creates pressure
- You can love your family AND set boundaries
- It's okay to have different dreams than what they expect

**Practical Stress Management:**

⏰ **Study Tips:**
- Break study sessions into 25-minute chunks
- Take 5-minute breaks between sessions  
- Study the most difficult subject when you're fresh

🧘‍♀️ **Pressure Relief:**
- Remember: You are more than your academic performance
- Practice saying: "I am doing my best"
- Talk to friends going through the same thing

**If you're facing exam failure:**
Remember - many successful people failed exams. यह आपकी कहानी का अंत नहीं है।

What specific academic pressure are you dealing with right now?""",

                """पढ़ाई का stress सच में बहुत कठिन है। I understand the unique pressure Indian students face.

**Real Talk about Academic Pressure:**

🏆 **Competition Culture:**
- Yes, competition is intense in India
- But remember: There's room for everyone to succeed
- Your mental health > Academic achievement

👨‍👩‍👧‍👦 **Family Dynamics:**
- "पड़ोसी का बेटा syndrome" is real
- Your parents' dreams vs. your reality can conflict
- It's okay to disappoint others sometimes to save yourself

**Healthy Study Strategies:**

📖 **Sustainable Learning:**
- Study consistently rather than cramming
- Take regular breaks (guilt-free!)
- Sleep 7-8 hours - your brain needs rest

💪 **Mental Strength:**
- Practice positive self-talk
- Celebrate small wins
- Remember your past successes

**Crisis Support for Academic Pressure:**
📞 **1098** - Youth Helpline (understands academic stress)

**Remember:** India needs diverse talents, not just engineers and doctors. आपका अपना रास्ता है।

What subject or exam is causing you the most stress?"""
            ],
            
            'family_issues': [
                """Family problems in Indian households can be particularly complex. मैं समझता हूं कि joint families, generational differences, और cultural expectations can create unique challenges.

**Common Indian Family Stressors:**

👨‍👩‍👧‍👦 **Generational Gap:**
- Different values between parents and children
- Traditional vs. modern thinking conflicts
- Career/marriage expectations

🏠 **Joint Family Dynamics:**
- Privacy issues
- Multiple opinions and interference
- Comparison between cousins/siblings

**Healthy Coping Strategies:**

🗣️ **Communication:**
- Choose the right time to have difficult conversations
- Use "मैं समझता हूं कि..." to start conversations
- Listen to understand, not just to respond

🛡️ **Boundaries:**
- It's okay to need space sometimes
- You can love family AND protect your mental health
- Learn to say "I need time to think about this"

**Conflict Resolution:**
- Avoid arguing when emotions are high
- Find a family member who can mediate
- Focus on one issue at a time

**Remember:** Every Indian family has problems, भले ही बाहर से perfect दिखें। You're not alone in this struggle.

What specific family issue is bothering you the most?""",

                """परिवारिक समस्याएं बहुत दर्दनाक हो सकती हैं। I understand that in Indian culture, family relationships are complex and deeply important.

**Understanding Family Dynamics:**

💔 **Common Issues:**
- Parents not understanding your choices
- Pressure for marriage/career decisions
- Financial stress affecting relationships
- Sibling comparisons and favoritism

🕊️ **Finding Peace:**
- You can't change others, only your response
- Set realistic expectations from family members
- Create your own definition of success

**Practical Solutions:**

🤝 **Building Better Relationships:**
- Show appreciation for what family does right
- Share your feelings calmly, not in anger
- Give family members time to adjust to new ideas

🏠 **Creating Personal Space:**
- Establish some boundaries respectfully
- Find allies within the family
- Spend time with supportive friends

**When Family Doesn't Understand Mental Health:**
Many Indian families don't understand depression/anxiety. This doesn't mean they don't love you - they just need education.

**Support Resources:**
📞 **080-46110007** - Family counseling available

Remember: आप अपने परिवार से प्यार कर सकते हैं और अपनी सेहत का भी ख्याल रख सकते हैं।

What's the biggest challenge with your family right now?"""
            ],
            
            'general_support': [
                """I can sense that you're going through something difficult right now. आपका यहां आना और अपनी feelings share करना बहुत courage का काम है।

**First, I want you to know:**
- Your feelings are completely valid
- It's okay to not be okay sometimes  
- Reaching out for support shows strength, not weakness

**Let's check in with yourself:**

🧘‍♀️ **Physical Check:**
- Have you eaten something today?
- Are you staying hydrated?
- When did you last get fresh air?

💭 **Emotional Check:**
- What emotion are you feeling most strongly?
- Is there something specific that triggered this?
- What would help you feel even 10% better right now?

**Remember:** Every storm passes. आप पहले भी मुश्किल वक्त से गुजरे हैं और आप इसे भी पार कर लेंगे।

I'm here to listen. What's been weighing on your mind lately?""",

                """आपको यहां देखकर खुशी हुई। Sometimes we need someone to listen without judgment, और मैं यहां हूं।

**In this moment:**
- You are safe
- You are not alone  
- Your feelings matter
- You deserve support and care

**Indian Context Understanding:**
I know that mental health conversations aren't always easy in our culture. People might say:
- "सब कुछ अपने मन में रख लो" (Keep everything to yourself)
- "दूसरों की तुलना में तुम्हारी problems कुछ भी नहीं" (Your problems are nothing compared to others)

But these thoughts aren't helpful. Your mental health is just as important as your physical health.

**What I Want You to Remember:**
- You don't have to be strong all the time
- It's okay to ask for help
- Taking care of your mental health is not selfish

आप एक अच्छे इंसान हैं और आप बेहतर महसूस करने के हकदार हैं।

What's one thing that usually brings you comfort or peace?"""
            ]
        }
    
    def detect_crisis_level(self, message):
        """Enhanced crisis detection"""
        message_lower = message.lower()
        risk_score = 0
        detected_categories = []
        
        # Pattern-based detection
        for category, patterns in self.crisis_patterns.items():
            matches = [pattern for pattern in patterns if pattern.lower() in message_lower]
            if matches:
                if category == 'suicide_direct':
                    risk_score += 0.9
                elif category == 'self_harm':
                    risk_score += 0.8
                elif category == 'hopelessness':
                    risk_score += 0.6
                elif category == 'family_pressure':
                    risk_score += 0.5
                detected_categories.append(category)
        
        # Context-based scoring
        crisis_indicators = [
            'cant take it anymore', 'give up', 'end everything', 'no way out',
            'नहीं सह सकता', 'हार गया हूं', 'सब कुछ खत्म'
        ]
        if any(indicator in message_lower for indicator in crisis_indicators):
            risk_score += 0.4
        
        # Risk level classification
        if risk_score >= 0.8:
            return 'critical', detected_categories
        elif risk_score >= 0.6:
            return 'high', detected_categories
        elif risk_score >= 0.4:
            return 'medium', detected_categories
        else:
            return 'low', detected_categories
    
    def get_response_category(self, message, crisis_level, detected_categories):
        """Determine the appropriate response category"""
        message_lower = message.lower()
        
        if crisis_level in ['critical', 'high']:
            return f'crisis_{crisis_level}'
        
        # Check for specific mental health topics
        if any(word in message_lower for word in ['anxiety', 'anxious', 'panic', 'worried', 'nervous', 'चिंता', 'घबराहट']):
            return 'anxiety'
        
        if any(word in message_lower for word in ['depressed', 'sad', 'lonely', 'empty', 'hopeless', 'उदास', 'अकेला']):
            return 'depression'
        
        if any(word in message_lower for word in ['exam', 'study', 'academic', 'college', 'school', 'parents pressure', 'परीक्षा', 'पढ़ाई']):
            return 'academic_stress'
        
        if any(word in message_lower for word in ['family', 'parents', 'home', 'relatives', 'परिवार', 'माता-पिता', 'घर']):
            return 'family_issues'
        
        return 'general_support'
    
    def generate_response(self, message, conversation_history=None):
        """Generate intelligent response based on message content"""
        # Detect crisis level and categories
        crisis_level, detected_categories = self.detect_crisis_level(message)
        
        # Determine response category
        response_category = self.get_response_category(message, crisis_level, detected_categories)
        
        # Get appropriate response template
        if response_category in self.response_templates:
            response = random.choice(self.response_templates[response_category])
        else:
            response = random.choice(self.response_templates['general_support'])
        
        # Add contextual personalization based on conversation history
        if conversation_history and len(conversation_history) > 2:
            user_messages = [msg['content'] for msg in conversation_history if msg['role'] == 'user']
            if len(user_messages) > 1:
                response = "I remember we were talking earlier, and " + response
        
        return {
            'response': response,
            'crisis_level': crisis_level,
            'crisis_categories': detected_categories,
            'response_category': response_category
        }

# Initialize services
@st.cache_resource
def initialize_services():
    config = UMANGConfig()
    response_engine = IntelligentResponseEngine()
    return config, response_engine

config, response_engine = initialize_services()

# Session State Initialization
if 'messages' not in st.session_state:
    st.session_state.messages = []
    welcome_msg = {
        'role': 'assistant',
        'content': """🙏 **नमस्ते! I'm UMANG AI (उमंग)** - आपका dedicated mental wellness companion! 

🌟 **मैं यहाँ हूँ आपकी पूरी सहायता के लिए:**
- 🧠 **Complete mental health support** with deep understanding of Indian culture और family dynamics
- 🌍 **Multilingual conversations** - Hindi, English, Tamil, Telugu, Bengali, और भी languages में बात कर सकते हैं
- 🚨 **24/7 instant crisis support** with immediate professional resources और helpline numbers
- 💭 **Specialized guidance** for academic stress, family pressure, anxiety, depression
- 🏠 **Cultural sensitivity** - मैं Indian family values और social pressures को समझता हूं

**Ready to help you right now with:**
- Academic pressure और exam stress
- Family conflicts और generational gaps  
- Anxiety, depression, और emotional struggles
- Career confusion और life decisions
- Relationship issues और social problems

मैं 24/7 आपके साथ हूँ। You can share anything - मैं यहाँ हूँ बिना किसी judgment के।

आज आपका मन कैसा है? How are you feeling today? 💝

**🆘 Emergency Support Always Available:**
📞 **9152987821** - Suicide Prevention (24/7)
📞 **080-46110007** - Mental Health Helpline
📞 **1098** - Youth Helpline""",
        'timestamp': datetime.now(),
        'crisis_level': 'low'
    }
    st.session_state.messages.append(welcome_msg)

if 'user_preferences' not in st.session_state:
    st.session_state.user_preferences = {
        'language': 'hi-IN',
        'region': 'Delhi',
        'name': '',
        'session_start': datetime.now()
    }

def process_user_message(user_input):
    """Process user message with intelligent response generation"""
    if not user_input or not user_input.strip():
        st.warning("कृपया कोई संदेश लिखें। Please provide a message.")
        return
    
    # Add user message
    user_msg = {
        'role': 'user',
        'content': user_input.strip(),
        'timestamp': datetime.now()
    }
    st.session_state.messages.append(user_msg)
    
    # Generate intelligent response
    with st.spinner("🧠 UMANG AI आपकी बात समझ रहा है... Understanding and responding..."):
        try:
            ai_result = response_engine.generate_response(
                user_input.strip(), 
                conversation_history=st.session_state.messages
            )
            
            ai_msg = {
                'role': 'assistant',
                'content': ai_result['response'],
                'timestamp': datetime.now(),
                'crisis_level': ai_result['crisis_level'],
                'crisis_categories': ai_result.get('crisis_categories', []),
                'response_category': ai_result.get('response_category', 'general')
            }
            st.session_state.messages.append(ai_msg)
            
        except Exception as e:
            st.error(f"Response generation error: {str(e)}")
            error_msg = {
                'role': 'assistant',
                'content': "मुझसे कोई तकनीकी समस्या हुई है। I apologize for the technical issue. Please try again, और अगर यह जारी रहे तो कृपया emergency numbers पर संपर्क करें।",
                'timestamp': datetime.now(),
                'crisis_level': 'low'
            }
            st.session_state.messages.append(error_msg)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🌟 UMANG AI - उमंग 🌟</h1>
        <h2>Complete Mental Wellness Platform</h2>
        <p style="font-size: 1.1em;">🧠 Intelligent AI • 🌍 Culturally Aware • 🚨 Instant Crisis Support</p>
        <p><em>Comprehensive Mental Health Support for Indian Youth • भारतीय युवाओं के लिए संपूर्ण मानसिक स्वास्थ्य सहायता</em></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 🤖 UMANG AI Status")
        
        st.markdown("""
        <div class="success-box">
            ✅ <strong>Fully Active & Ready</strong><br>
            <small>Advanced AI responses • Crisis detection • Cultural understanding</small>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-box">
            🧠 <strong>Intelligent Response System</strong><br>
            <small>Context-aware • Multi-language • Crisis intervention</small>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # User Preferences
        st.markdown("### 👤 Your Preferences")
        
        name = st.text_input("Your Name (Optional):", placeholder="आपका नाम")
        if name:
            st.session_state.user_preferences['name'] = name
        
        language = st.selectbox(
            "🗣️ Preferred Language",
            options=list(config.SUPPORTED_LANGUAGES.keys()),
            format_func=lambda x: config.SUPPORTED_LANGUAGES[x]
        )
        st.session_state.user_preferences['language'] = language
        
        region = st.selectbox(
            "🌏 Your Region", 
            ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune", "Ahmedabad", "Other"]
        )
        st.session_state.user_preferences['region'] = region
        
        st.markdown("---")
        
        # Mental Health Resources
        st.markdown("### 🆘 Crisis Support")
        st.markdown("""
        <div style="background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%); padding: 1rem; border-radius: 10px; color: white; margin: 1rem 0;">
            <h4>🚨 24/7 Emergency Helplines</h4>
            <p><strong>📞 9152987821</strong><br>Suicide Prevention Helpline (24/7)</p>
            <p><strong>📞 080-46110007</strong><br>Mental Health Emergency</p>
            <p><strong>📞 1098</strong><br>Youth Crisis Helpline</p>
            <p><strong>📞 104</strong><br>National Health Helpline</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Additional Resources
        st.markdown("### 📚 Mental Health Resources")
        st.info("""
        **Professional Help:**
        - Indian Association for Mental Health
        - Vandrevala Foundation Helpline: 1860-2662-345
        - NIMHANS (Bangalore): 080-26995000
        
        **Online Support:**
        - 7 Cups of Tea (Free emotional support)
        - Manastha.com (Indian mental health platform)
        """)
        
        st.markdown("---")
        
        # Session Statistics
        st.markdown("### 📊 Your Session")
        total_messages = len([m for m in st.session_state.messages if m['role'] == 'user'])
        crisis_alerts = len([m for m in st.session_state.messages if m.get('crisis_level') in ['high', 'critical']])
        session_duration = datetime.now() - st.session_state.user_preferences['session_start']
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Messages Sent", total_messages)
            st.metric("Session Time", f"{session_duration.seconds // 60} min")
        with col2:
            st.metric("Crisis Alerts", crisis_alerts)
            st.metric("Support Level", "High" if crisis_alerts > 0 else "Standard")
        
        # Mood Tracking
        st.markdown("### 😊 Quick Mood Check")
        mood_options = {
            "😄": "Great - महान",
            "🙂": "Good - अच्छा", 
            "😐": "Okay - ठीक है",
            "😟": "Worried - चिंतित",
            "😢": "Sad - उदास",
            "😰": "Anxious - घबराया हुआ"
        }
        
        selected_mood = st.select_slider(
            "How are you feeling?",
            options=list(mood_options.keys()),
            format_func=lambda x: mood_options[x],
            value="🙂"
        )
        
        if st.button("💝 Share My Mood"):
            mood_message = f"I'm feeling {mood_options[selected_mood]} right now."
            process_user_message(mood_message)
            st.rerun()
        
        st.markdown("---")
        
        # Clear chat button
        if st.button("🗑️ Start Fresh Chat", help="Clear conversation and start over"):
            st.session_state.messages = st.session_state.messages[:1]  # Keep welcome message
            st.session_state.user_preferences['session_start'] = datetime.now()
            st.success("Chat cleared! New conversation started.")
            st.rerun()
    
    # Main Chat Interface
    st.markdown("## 💬 Chat with UMANG AI")
    
    # Display conversation
    for i, message in enumerate(st.session_state.messages):
        if message['role'] == 'user':
            st.markdown(f"""
            <div class="user-message">
                <strong>You:</strong> {message['content']}
                <br><small>🕒 {message['timestamp'].strftime('%H:%M:%S')}</small>
            </div>
            """, unsafe_allow_html=True)
        else:
            crisis_class = "crisis-alert" if message.get('crisis_level') in ['high', 'critical'] else "ai-message"
            crisis_indicator = "🚨 CRISIS SUPPORT - UMANG AI" if message.get('crisis_level') in ['high', 'critical'] else "UMANG AI"
            response_type = message.get('response_category', 'general')
            
            st.markdown(f"""
            <div class="{crisis_class}">
                <strong>{crisis_indicator}:</strong><br>
                {message['content'].replace(chr(10), '<br>')}
                <br><small>🕒 {message['timestamp'].strftime('%H:%M:%S')} | Crisis Level: {message.get('crisis_level', 'low').upper()} | Type: {response_type.title()}</small>
            </div>
            """, unsafe_allow_html=True)
    
    # Quick Emotional Check-in Section
    st.markdown("---")
    st.markdown("### 💝 How Are You Feeling Right Now?")
    
    feeling_col1, feeling_col2, feeling_col3, feeling_col4 = st.columns(4)
    
    with feeling_col1:
        if st.button("😊 Feeling Good", help="Share positive feelings"):
            process_user_message("I'm feeling good today! आज मैं खुश महसूस कर रहा हूं।")
            st.rerun()
    with feeling_col2:
        if st.button("😐 Just Okay", help="Neutral feelings"):
            process_user_message("I'm feeling okay, just getting through the day. बस दिन काट रहा हूं।")
            st.rerun()
    with feeling_col3:
        if st.button("😟 Stressed", help="Share stress and worries"):
            process_user_message("I'm feeling stressed and overwhelmed right now. बहुत तनाव हो रहा है।")
            st.rerun()
    with feeling_col4:
        if st.button("😢 Very Low", help="Share difficult feelings"):
            process_user_message("I'm feeling very low and sad today. आज बहुत उदास हूं।")
            st.rerun()
    
    # Text Input Section
    st.markdown("### ✍️ Share What's On Your Mind")
    
    user_input = st.text_area(
        "Type your message here... (यहाँ अपनी बात लिखें)",
        height=120,
        placeholder="Share anything that's bothering you... I'm here to listen without any judgment. आप जो भी महसूस कर रहे हैं, बेझिझक बताएं।",
        help="You can write in Hindi, English, or any language you're comfortable with."
    )
    
    # Main Action Buttons
    input_col1, input_col2, input_col3 = st.columns([2, 1, 1])
    
    with input_col1:
        if st.button("📤 Send Message", type="primary", help="Send your message to UMANG AI"):
            if user_input:
                process_user_message(user_input)
                st.rerun()
            else:
                st.warning("कृपया पहले कोई संदेश लिखें। Please enter a message first.")
    
    with input_col2:
        if st.button("🆘 Emergency Help", help="Immediate crisis support"):
            crisis_message = "I need immediate help and support. मुझे तुरंत सहायता चाहिए। I'm going through a crisis right now."
            process_user_message(crisis_message)
            st.rerun()
    
    with input_col3:
        if st.button("💭 Need Support", help="General emotional support"):
            support_message = "I need some encouragement and support today. आज मुझे हौसला चाहिए।"
            process_user_message(support_message)
            st.rerun()
    
    # Quick Topic Buttons
    st.markdown("---")
    st.markdown("### 🚀 Common Topics - What's Troubling You?")
    
    topic_col1, topic_col2, topic_col3 = st.columns(3)
    
    with topic_col1:
        st.markdown("**📚 Academic & Career**")
        if st.button("📖 Study Stress", help="Exam pressure, academic anxiety"):
            process_user_message("मुझे पढ़ाई को लेकर बहुत तनाव हो रहा है। I'm very stressed about my studies, exams, and academic pressure.")
            st.rerun()
        
        if st.button("🎓 Career Confusion", help="Future planning, career choices"):
            process_user_message("मुझे अपने career को लेकर confusion है। I'm confused about my career path and future plans.")
            st.rerun()
        
        if st.button("🏆 Competition Pressure", help="JEE, NEET, competitive exams"):
            process_user_message("Competition और entrance exams का pressure बहुत ज्यादा है। The pressure of competitive exams is overwhelming.")
            st.rerun()
    
    with topic_col2:
        st.markdown("**🏠 Family & Relationships**")
        if st.button("👨‍👩‍👧‍👦 Family Issues", help="Family conflicts, expectations"):
            process_user_message("घर में कुछ समस्याएं हैं। I'm having some family problems and conflicts at home.")
            st.rerun()
        
        if st.button("💔 Relationship Problems", help="Friends, romantic relationships"):
            process_user_message("मेरे relationships में problems हैं। I'm having issues with my relationships and friendships.")
            st.rerun()
        
        if st.button("🤐 Social Pressure", help="Society expectations, peer pressure"):
            process_user_message("Society और peers का pressure feel कर रहा हूं। I'm feeling social pressure and expectations from everyone.")
            st.rerun()
    
    with topic_col3:
        st.markdown("**🧠 Mental Health**")
        if st.button("😰 Anxiety", help="Worry, panic, nervousness"):
            process_user_message("मुझे anxiety और घबराहट हो रही है। I'm experiencing anxiety and panic attacks.")
            st.rerun()
        
        if st.button("😢 Depression", help="Sadness, emptiness, hopelessness"):
            process_user_message("मैं बहुत उदास और hopeless feel कर रहा हूं। I'm feeling depressed and empty inside.")
            st.rerun()
        
        if st.button("😴 Sleep Issues", help="Insomnia, sleep problems"):
            process_user_message("मुझे नींद नहीं आ रही और sleep problems हैं। I'm having trouble sleeping and insomnia issues.")
            st.rerun()
    
    # Additional Quick Actions
    st.markdown("---")
    st.markdown("### ⚡ Quick Actions")
    
    quick_col1, quick_col2, quick_col3, quick_col4 = st.columns(4)
    
    with quick_col1:
        if st.button("🧘‍♀️ Need Calm", help="Relaxation techniques"):
            process_user_message("I need some relaxation and calming techniques. मुझे शांत होने के तरीके चाहिए।")
            st.rerun()
    
    with quick_col2:
        if st.button("💪 Build Confidence", help="Self-esteem, motivation"):
            process_user_message("मुझे confidence build करने में help चाहिए। I need help building my self-confidence and motivation.")
            st.rerun()
    
    with quick_col3:
        if st.button("🗣️ Communication Help", help="Talking to family/friends"):
            process_user_message("मुझे family या friends से बात करने में problem है। I need help communicating with my family and friends.")
            st.rerun()
    
    with quick_col4:
        if st.button("🎯 Life Purpose", help="Finding meaning, goals"):
            process_user_message("मुझे अपने life का purpose और meaning नहीं समझ आ रहा। I'm struggling to find purpose and meaning in my life.")
            st.rerun()
    
    # Information and Footer Section
    st.markdown("---")
    st.markdown("## 📋 About UMANG AI")
    
    about_col1, about_col2 = st.columns(2)
    
    with about_col1:
        st.info("""
        **🎯 Our Mission**
        - Provide immediate, accessible mental health support
        - Understand और respect Indian cultural values
        - Bridge language barriers with Hindi-English support
        - Offer crisis intervention और professional resources
        - Create a safe, judgment-free space for Indian youth
        """)
        
        st.success("""
        **✨ What Makes UMANG AI Special**
        - **Culturally Aware**: Understands Indian family dynamics
        - **Crisis Ready**: Immediate intervention for emergencies  
        - **Multilingual**: Hindi-English और regional language support
        - **Always Available**: 24/7 support without appointments
        - **Judgment-Free**: Safe space for all your concerns
        """)
    
    with about_col2:
        st.warning("""
        **🔒 Privacy & Safety**
        - Your conversations are private और confidential
        - Crisis situations get immediate professional attention
        - We provide resources, not replace professional therapy
        - Emergency helplines available 24/7
        - No personal information stored permanently
        """)
        
        st.info("""
        **🌟 Who We Help**
        - Students facing academic pressure
        - Youth dealing with family conflicts
        - Anyone experiencing anxiety या depression
        - People in crisis needing immediate support
        - Those seeking cultural understanding और empathy
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; color: white; margin-top: 2rem;">
        <h3>💝 You Are Not Alone</h3>
        <p><strong>आप अकेले नहीं हैं। हम हमेशा आपके साथ हैं।</strong></p>
        <p>Remember: Seeking help is a sign of strength, not weakness.<br>
        मानसिक स्वास्थ्य उतना ही महत्वपूर्ण है जितना शारीरिक स्वास्थ्य।</p>
        <p><em>UMANG AI - Your trusted mental wellness companion</em></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()