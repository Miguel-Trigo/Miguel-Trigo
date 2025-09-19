#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for AI Course Landing Page
Tests all backend endpoints and functionality
"""

import asyncio
import aiohttp
import json
import uuid
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get the backend URL from environment
BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://ml-course-portal-2.preview.emergentagent.com')
API_BASE_URL = f"{BACKEND_URL}/api"

class BackendTester:
    def __init__(self):
        self.session = None
        self.test_results = {
            'passed': 0,
            'failed': 0,
            'errors': []
        }
        
    async def setup(self):
        """Setup test session"""
        self.session = aiohttp.ClientSession()
        
    async def teardown(self):
        """Cleanup test session"""
        if self.session:
            await self.session.close()
    
    def log_result(self, test_name: str, success: bool, message: str = ""):
        """Log test result"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {test_name}")
        if message:
            print(f"   {message}")
        
        if success:
            self.test_results['passed'] += 1
        else:
            self.test_results['failed'] += 1
            self.test_results['errors'].append(f"{test_name}: {message}")
    
    async def test_health_endpoints(self):
        """Test basic health endpoints"""
        print("\n=== Testing Health Endpoints ===")
        
        # Test root endpoint
        try:
            async with self.session.get(f"{API_BASE_URL}/") as response:
                if response.status == 200:
                    data = await response.json()
                    if "message" in data:
                        self.log_result("Root endpoint", True, f"Response: {data['message']}")
                    else:
                        self.log_result("Root endpoint", False, "Missing message in response")
                else:
                    self.log_result("Root endpoint", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("Root endpoint", False, f"Exception: {str(e)}")
        
        # Test health endpoint
        try:
            async with self.session.get(f"{API_BASE_URL}/health") as response:
                if response.status == 200:
                    data = await response.json()
                    if data.get("status") == "healthy":
                        self.log_result("Health endpoint", True, f"Service: {data.get('service')}")
                    else:
                        self.log_result("Health endpoint", False, f"Unhealthy status: {data}")
                else:
                    self.log_result("Health endpoint", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("Health endpoint", False, f"Exception: {str(e)}")
    
    async def test_curriculum_api(self):
        """Test Course Curriculum API endpoints"""
        print("\n=== Testing Course Curriculum API ===")
        
        # Test GET /api/curriculum
        try:
            async with self.session.get(f"{API_BASE_URL}/curriculum") as response:
                if response.status == 200:
                    data = await response.json()
                    if isinstance(data, list) and len(data) > 0:
                        # Validate structure of first module
                        module = data[0]
                        required_fields = ['id', 'title', 'duration', 'description', 'topics', 'order']
                        missing_fields = [field for field in required_fields if field not in module]
                        
                        if not missing_fields:
                            self.log_result("GET /curriculum", True, f"Found {len(data)} modules")
                            
                            # Test data quality
                            if module.get('topics') and isinstance(module['topics'], list):
                                self.log_result("Curriculum data structure", True, "Topics are properly formatted as list")
                            else:
                                self.log_result("Curriculum data structure", False, "Topics not properly formatted")
                        else:
                            self.log_result("GET /curriculum", False, f"Missing fields: {missing_fields}")
                    else:
                        self.log_result("GET /curriculum", False, "Empty or invalid response")
                else:
                    self.log_result("GET /curriculum", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("GET /curriculum", False, f"Exception: {str(e)}")
    
    async def test_lessons_api(self):
        """Test Sample Lessons API endpoints"""
        print("\n=== Testing Sample Lessons API ===")
        
        # Test GET /api/lessons
        try:
            async with self.session.get(f"{API_BASE_URL}/lessons") as response:
                if response.status == 200:
                    data = await response.json()
                    if isinstance(data, list) and len(data) > 0:
                        lesson = data[0]
                        required_fields = ['id', 'title', 'duration', 'difficulty', 'keyPoints', 'order']
                        missing_fields = [field for field in required_fields if field not in lesson]
                        
                        if not missing_fields:
                            self.log_result("GET /lessons", True, f"Found {len(data)} lessons")
                            
                            # Test individual lesson endpoint
                            lesson_id = lesson['id']
                            await self.test_individual_lesson(lesson_id)
                        else:
                            self.log_result("GET /lessons", False, f"Missing fields: {missing_fields}")
                    else:
                        self.log_result("GET /lessons", False, "Empty or invalid response")
                else:
                    self.log_result("GET /lessons", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("GET /lessons", False, f"Exception: {str(e)}")
    
    async def test_individual_lesson(self, lesson_id: str):
        """Test individual lesson endpoint"""
        try:
            async with self.session.get(f"{API_BASE_URL}/lessons/{lesson_id}") as response:
                if response.status == 200:
                    data = await response.json()
                    if data.get('id') == lesson_id:
                        self.log_result(f"GET /lessons/{lesson_id}", True, f"Lesson: {data.get('title')}")
                    else:
                        self.log_result(f"GET /lessons/{lesson_id}", False, "ID mismatch in response")
                else:
                    self.log_result(f"GET /lessons/{lesson_id}", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result(f"GET /lessons/{lesson_id}", False, f"Exception: {str(e)}")
        
        # Test invalid lesson ID
        try:
            invalid_id = "invalid-lesson-id"
            async with self.session.get(f"{API_BASE_URL}/lessons/{invalid_id}") as response:
                if response.status == 404:
                    self.log_result("GET /lessons/invalid-id (404 test)", True, "Correctly returns 404")
                else:
                    self.log_result("GET /lessons/invalid-id (404 test)", False, f"Expected 404, got {response.status}")
        except Exception as e:
            self.log_result("GET /lessons/invalid-id (404 test)", False, f"Exception: {str(e)}")
    
    async def test_faq_api(self):
        """Test FAQ API endpoints"""
        print("\n=== Testing FAQ API ===")
        
        # Test GET /api/faqs
        try:
            async with self.session.get(f"{API_BASE_URL}/faqs") as response:
                if response.status == 200:
                    data = await response.json()
                    if isinstance(data, list) and len(data) > 0:
                        faq = data[0]
                        required_fields = ['id', 'question', 'answer', 'category', 'order']
                        missing_fields = [field for field in required_fields if field not in faq]
                        
                        if not missing_fields:
                            self.log_result("GET /faqs", True, f"Found {len(data)} FAQs")
                        else:
                            self.log_result("GET /faqs", False, f"Missing fields: {missing_fields}")
                    else:
                        self.log_result("GET /faqs", False, "Empty or invalid response")
                else:
                    self.log_result("GET /faqs", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("GET /faqs", False, f"Exception: {str(e)}")
        
        # Test GET /api/faqs/categories
        try:
            async with self.session.get(f"{API_BASE_URL}/faqs/categories") as response:
                if response.status == 200:
                    data = await response.json()
                    if "categories" in data and isinstance(data["categories"], list):
                        self.log_result("GET /faqs/categories", True, f"Found categories: {data['categories']}")
                    else:
                        self.log_result("GET /faqs/categories", False, "Invalid categories response")
                else:
                    self.log_result("GET /faqs/categories", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("GET /faqs/categories", False, f"Exception: {str(e)}")
    
    async def test_chat_session_management(self):
        """Test Chat Session Management"""
        print("\n=== Testing Chat Session Management ===")
        
        # Test POST /api/chat/session
        session_id = None
        try:
            async with self.session.post(f"{API_BASE_URL}/chat/session") as response:
                if response.status == 200:
                    data = await response.json()
                    if "session_id" in data:
                        session_id = data["session_id"]
                        self.log_result("POST /chat/session", True, f"Created session: {session_id}")
                    else:
                        self.log_result("POST /chat/session", False, "No session_id in response")
                else:
                    self.log_result("POST /chat/session", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("POST /chat/session", False, f"Exception: {str(e)}")
        
        # Test GET /api/chat/session/{session_id}
        if session_id:
            try:
                async with self.session.get(f"{API_BASE_URL}/chat/session/{session_id}") as response:
                    if response.status == 200:
                        data = await response.json()
                        if data.get("session_id") == session_id and "messages" in data:
                            messages = data["messages"]
                            if len(messages) > 0 and messages[0].get("is_bot"):
                                self.log_result("GET /chat/session/{id}", True, f"Found {len(messages)} messages with greeting")
                            else:
                                self.log_result("GET /chat/session/{id}", False, "No greeting message found")
                        else:
                            self.log_result("GET /chat/session/{id}", False, "Invalid session response")
                    else:
                        self.log_result("GET /chat/session/{id}", False, f"Status: {response.status}")
            except Exception as e:
                self.log_result("GET /chat/session/{id}", False, f"Exception: {str(e)}")
        
        return session_id
    
    async def test_chatbot_functionality(self, session_id: str = None):
        """Test AI-Powered Chatbot functionality"""
        print("\n=== Testing AI-Powered Chatbot ===")
        
        if not session_id:
            session_id = str(uuid.uuid4())
        
        # Test FAQ response (should be fast)
        faq_test_message = "What is the price of the course?"
        try:
            payload = {
                "sessionId": session_id,
                "message": faq_test_message
            }
            
            start_time = datetime.now()
            async with self.session.post(f"{API_BASE_URL}/chat/message", json=payload) as response:
                end_time = datetime.now()
                response_time = (end_time - start_time).total_seconds()
                
                if response.status == 200:
                    data = await response.json()
                    if data.get("isBot") and data.get("messageType") == "faq":
                        self.log_result("Chatbot FAQ response", True, f"Response time: {response_time:.2f}s, Type: FAQ")
                        
                        # Validate response content
                        if "price" in data.get("text", "").lower() or "$" in data.get("text", ""):
                            self.log_result("FAQ content validation", True, "Response contains pricing information")
                        else:
                            self.log_result("FAQ content validation", False, "Response doesn't contain expected pricing info")
                    else:
                        self.log_result("Chatbot FAQ response", False, f"Expected FAQ response, got: {data.get('messageType')}")
                else:
                    self.log_result("Chatbot FAQ response", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("Chatbot FAQ response", False, f"Exception: {str(e)}")
        
        # Test AI response (for non-FAQ question)
        ai_test_message = "Can you explain what neural networks are in simple terms?"
        try:
            payload = {
                "sessionId": session_id,
                "message": ai_test_message
            }
            
            start_time = datetime.now()
            async with self.session.post(f"{API_BASE_URL}/chat/message", json=payload) as response:
                end_time = datetime.now()
                response_time = (end_time - start_time).total_seconds()
                
                if response.status == 200:
                    data = await response.json()
                    if data.get("isBot"):
                        message_type = data.get("messageType")
                        if message_type in ["ai", "faq"]:  # Could be either depending on LLM interpretation
                            self.log_result("Chatbot AI response", True, f"Response time: {response_time:.2f}s, Type: {message_type}")
                            
                            # Validate response has content
                            response_text = data.get("text", "")
                            if len(response_text) > 20:  # Reasonable response length
                                self.log_result("AI response content", True, f"Response length: {len(response_text)} chars")
                            else:
                                self.log_result("AI response content", False, "Response too short")
                        else:
                            self.log_result("Chatbot AI response", False, f"Unexpected message type: {message_type}")
                    else:
                        self.log_result("Chatbot AI response", False, "Response not marked as bot message")
                else:
                    self.log_result("Chatbot AI response", False, f"Status: {response.status}")
        except Exception as e:
            self.log_result("Chatbot AI response", False, f"Exception: {str(e)}")
        
        # Test error handling with invalid session format
        try:
            payload = {
                "sessionId": "invalid-session-format",
                "message": "Test message"
            }
            
            async with self.session.post(f"{API_BASE_URL}/chat/message", json=payload) as response:
                if response.status in [200, 400, 404]:  # Any reasonable response
                    self.log_result("Chat error handling", True, f"Handled invalid session gracefully: {response.status}")
                else:
                    self.log_result("Chat error handling", False, f"Unexpected status: {response.status}")
        except Exception as e:
            self.log_result("Chat error handling", False, f"Exception: {str(e)}")
    
    async def test_database_integration(self):
        """Test database integration by checking data consistency"""
        print("\n=== Testing Database Integration ===")
        
        # Test data consistency across endpoints
        curriculum_count = 0
        lessons_count = 0
        faqs_count = 0
        
        try:
            # Get curriculum count
            async with self.session.get(f"{API_BASE_URL}/curriculum") as response:
                if response.status == 200:
                    data = await response.json()
                    curriculum_count = len(data)
            
            # Get lessons count
            async with self.session.get(f"{API_BASE_URL}/lessons") as response:
                if response.status == 200:
                    data = await response.json()
                    lessons_count = len(data)
            
            # Get FAQs count
            async with self.session.get(f"{API_BASE_URL}/faqs") as response:
                if response.status == 200:
                    data = await response.json()
                    faqs_count = len(data)
            
            # Validate we have reasonable amounts of data
            if curriculum_count > 0 and lessons_count > 0 and faqs_count > 0:
                self.log_result("Database data seeding", True, 
                              f"Curriculum: {curriculum_count}, Lessons: {lessons_count}, FAQs: {faqs_count}")
            else:
                self.log_result("Database data seeding", False, 
                              f"Missing data - Curriculum: {curriculum_count}, Lessons: {lessons_count}, FAQs: {faqs_count}")
                
        except Exception as e:
            self.log_result("Database integration test", False, f"Exception: {str(e)}")
    
    async def test_cors_and_headers(self):
        """Test CORS and response headers"""
        print("\n=== Testing CORS and Headers ===")
        
        try:
            headers = {'Origin': 'https://ml-course-portal-2.preview.emergentagent.com'}
            async with self.session.get(f"{API_BASE_URL}/health", headers=headers) as response:
                response_headers = response.headers
                
                # Check for CORS headers (need Origin header to trigger CORS)
                if 'access-control-allow-origin' in response_headers:
                    self.log_result("CORS headers", True, f"Origin: {response_headers['access-control-allow-origin']}")
                else:
                    self.log_result("CORS headers", False, "Missing CORS headers")
                
                # Check content type
                if 'application/json' in response_headers.get('content-type', ''):
                    self.log_result("JSON content type", True, "Correct content-type header")
                else:
                    self.log_result("JSON content type", False, f"Content-type: {response_headers.get('content-type')}")
                    
        except Exception as e:
            self.log_result("CORS and headers test", False, f"Exception: {str(e)}")
    
    async def run_all_tests(self):
        """Run all backend tests"""
        print(f"🚀 Starting Backend API Tests for: {API_BASE_URL}")
        print(f"Backend URL: {BACKEND_URL}")
        
        await self.setup()
        
        try:
            # Run all test suites
            await self.test_health_endpoints()
            await self.test_curriculum_api()
            await self.test_lessons_api()
            await self.test_faq_api()
            session_id = await self.test_chat_session_management()
            await self.test_chatbot_functionality(session_id)
            await self.test_database_integration()
            await self.test_cors_and_headers()
            
        finally:
            await self.teardown()
        
        # Print summary
        print(f"\n{'='*50}")
        print(f"🏁 TEST SUMMARY")
        print(f"{'='*50}")
        print(f"✅ Passed: {self.test_results['passed']}")
        print(f"❌ Failed: {self.test_results['failed']}")
        print(f"📊 Success Rate: {(self.test_results['passed'] / (self.test_results['passed'] + self.test_results['failed']) * 100):.1f}%")
        
        if self.test_results['errors']:
            print(f"\n🔍 FAILED TESTS:")
            for error in self.test_results['errors']:
                print(f"   • {error}")
        
        return self.test_results

async def main():
    """Main test runner"""
    tester = BackendTester()
    results = await tester.run_all_tests()
    
    # Exit with error code if tests failed
    if results['failed'] > 0:
        exit(1)
    else:
        print(f"\n🎉 All tests passed successfully!")
        exit(0)

if __name__ == "__main__":
    asyncio.run(main())