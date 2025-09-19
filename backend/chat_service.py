import os
import logging
from typing import Optional
from datetime import datetime
from dotenv import load_dotenv
from emergentintegrations.llm.chat import LlmChat, UserMessage

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

class ChatService:
    def __init__(self):
        self.api_key = os.getenv('EMERGENT_LLM_KEY')
        if not self.api_key:
            raise ValueError("EMERGENT_LLM_KEY not found in environment variables")
        
        # Predefined FAQ responses for quick matching
        self.faq_responses = {
            # Price and cost related
            frozenset(['price', 'cost', 'fee', 'pricing', 'money', 'payment']): 
                "Our course is currently priced at $299 (early bird special, regular price $399). This includes full access to all 12 weeks of content, lifetime updates, certificate of completion, and career support. We also offer a 30-day money-back guarantee!",
            
            # Duration and time
            frozenset(['duration', 'long', 'time', 'weeks', 'months']):
                "The course is 12 weeks long with a recommended 8-10 hours of study per week. However, it's completely self-paced, so you can take longer if needed. You get lifetime access to all materials!",
            
            # Beginner and prerequisites  
            frozenset(['beginner', 'experience', 'programming', 'python', 'prerequisite']):
                "Perfect! This course is designed for complete beginners. No prior programming or AI experience is required. We start with Python basics and gradually build up to advanced concepts with plenty of hands-on practice.",
            
            # Certificate
            frozenset(['certificate', 'certification', 'diploma', 'credential']):
                "Yes! You'll receive a verified certificate of completion that includes details about the skills you've learned and projects completed. It's perfect for your LinkedIn profile and resume.",
            
            # Career and jobs
            frozenset(['job', 'career', 'work', 'employment', 'salary']):
                "We provide comprehensive career support including resume review, portfolio development, interview prep, and access to our job board. Many graduates have landed roles as ML Engineers, Data Scientists, and AI Developers with salaries ranging from $70k-$120k+.",
            
            # Refund and guarantee
            frozenset(['refund', 'money back', 'guarantee', 'satisfied']):
                "We offer a 30-day money-back guarantee. If you're not completely satisfied with the course within the first 30 days, we'll provide a full refund, no questions asked.",
            
            # Projects and practical
            frozenset(['projects', 'hands-on', 'practical', 'real-world']):
                "You'll work on 50+ hands-on projects throughout the course, including building neural networks, image classifiers, and deploying models to production. The final capstone project will be a complete end-to-end ML application for your portfolio.",
            
            # Support and help
            frozenset(['support', 'help', 'stuck', 'questions', 'instructor']):
                "You'll have access to instructor support through our community forum, weekly live Q&A sessions, and direct messaging. Our response time is typically within 24 hours. Plus, you'll be part of a supportive community of fellow learners!"
        }
        
        self.system_message = """You are a helpful course assistant for "AI Mastery" - a beginner-level AI & Machine Learning course.

Course Details:
- 12-week beginner program designed for complete beginners
- Price: $299 (early bird special) / $399 regular price
- 50+ hands-on projects and real-world applications
- Covers: Python fundamentals, Mathematics for ML, Machine Learning basics, Deep Learning, Computer Vision, and Capstone project
- Certificate of completion provided
- Lifetime access to all materials and updates
- Comprehensive career support including resume review and job placement assistance
- 30-day money-back guarantee
- Weekly live Q&A sessions with instructors
- Access to supportive learning community

Course Modules:
1. Python Fundamentals for AI (Weeks 1-2)
2. Mathematics for Machine Learning (Weeks 3-4)  
3. Introduction to Machine Learning (Weeks 5-6)
4. Deep Learning Fundamentals (Weeks 7-8)
5. Computer Vision Basics (Weeks 9-10)
6. Capstone Project & Deployment (Weeks 11-12)

Please respond helpfully and enthusiastically about course content, pricing, requirements, and benefits. Be encouraging and professional. Keep responses concise but informative. If asked about topics completely outside the course scope, politely redirect to course-related questions while being helpful."""

    def find_faq_response(self, user_message: str) -> Optional[str]:
        """Check if user message matches any predefined FAQ patterns"""
        message_lower = user_message.lower()
        message_words = set(message_lower.split())
        
        for keywords, response in self.faq_responses.items():
            if any(keyword in message_lower for keyword in keywords):
                return response
        return None

    async def get_chat_response(self, session_id: str, user_message: str) -> tuple[str, str]:
        """
        Get chat response - first try FAQ, then LLM
        Returns: (response_text, message_type)
        """
        try:
            # First check for FAQ matches
            faq_response = self.find_faq_response(user_message)
            if faq_response:
                logger.info(f"FAQ response found for session {session_id}")
                return faq_response, "faq"
            
            # If no FAQ match, use LLM
            logger.info(f"Using LLM for session {session_id}")
            
            # Initialize chat with session context
            chat = LlmChat(
                api_key=self.api_key,
                session_id=session_id,
                system_message=self.system_message
            ).with_model("openai", "gpt-4o-mini")
            
            # Create user message
            user_msg = UserMessage(text=user_message)
            
            # Get LLM response
            response = await chat.send_message(user_msg)
            
            logger.info(f"LLM response generated for session {session_id}")
            return response, "ai"
            
        except Exception as e:
            logger.error(f"Error getting chat response: {str(e)}")
            # Fallback response
            return "I'm having trouble processing your request right now. Please try asking about our course curriculum, pricing, or requirements, and I'll do my best to help!", "error"

    def get_default_greeting(self) -> str:
        """Get the default greeting message"""
        return "Hi! I'm your AI course assistant. I can help answer questions about our AI & Machine Learning course. What would you like to know?"