#!/usr/bin/env python3
"""
Specific test for LLM integration to ensure AI responses are working
"""

import asyncio
import aiohttp
import json
import uuid
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://ml-course-portal-2.preview.emergentagent.com')
API_BASE_URL = f"{BACKEND_URL}/api"

async def test_llm_integration():
    """Test LLM integration with various question types"""
    print("🤖 Testing LLM Integration with Emergent LLM Key")
    
    async with aiohttp.ClientSession() as session:
        # Create a new session
        async with session.post(f"{API_BASE_URL}/chat/session") as response:
            data = await response.json()
            session_id = data["session_id"]
            print(f"✅ Created session: {session_id}")
        
        test_cases = [
            {
                "name": "FAQ Question (should be fast)",
                "message": "What is the price of this course?",
                "expected_type": "faq",
                "max_time": 1.0
            },
            {
                "name": "Technical AI Question (should use LLM)",
                "message": "Explain the difference between supervised and unsupervised learning in detail",
                "expected_type": "ai",
                "max_time": 10.0
            },
            {
                "name": "Course-specific Question (could be either)",
                "message": "What programming languages will I learn in this course?",
                "expected_type": ["ai", "faq"],
                "max_time": 10.0
            }
        ]
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n--- Test {i}: {test_case['name']} ---")
            
            payload = {
                "sessionId": session_id,
                "message": test_case["message"]
            }
            
            import time
            start_time = time.time()
            
            try:
                async with session.post(f"{API_BASE_URL}/chat/message", json=payload) as response:
                    end_time = time.time()
                    response_time = end_time - start_time
                    
                    if response.status == 200:
                        data = await response.json()
                        message_type = data.get("messageType", "unknown")
                        response_text = data.get("text", "")
                        
                        print(f"Response time: {response_time:.2f}s")
                        print(f"Message type: {message_type}")
                        print(f"Response length: {len(response_text)} characters")
                        print(f"Response preview: {response_text[:100]}...")
                        
                        # Check response time
                        if response_time <= test_case["max_time"]:
                            print(f"✅ Response time OK ({response_time:.2f}s <= {test_case['max_time']}s)")
                        else:
                            print(f"⚠️  Response time slow ({response_time:.2f}s > {test_case['max_time']}s)")
                        
                        # Check message type
                        expected_types = test_case["expected_type"]
                        if isinstance(expected_types, str):
                            expected_types = [expected_types]
                        
                        if message_type in expected_types:
                            print(f"✅ Message type correct: {message_type}")
                        else:
                            print(f"ℹ️  Message type: {message_type} (expected: {expected_types})")
                        
                        # Check response quality
                        if len(response_text) > 20:
                            print(f"✅ Response has good length")
                        else:
                            print(f"❌ Response too short: {len(response_text)} chars")
                        
                        # For AI responses, check if they seem intelligent
                        if message_type == "ai" and any(word in response_text.lower() for word in ["learning", "data", "algorithm", "model", "training"]):
                            print(f"✅ AI response contains relevant technical terms")
                        
                    else:
                        print(f"❌ Request failed with status: {response.status}")
                        
            except Exception as e:
                print(f"❌ Exception occurred: {str(e)}")
        
        # Test session persistence
        print(f"\n--- Testing Session Persistence ---")
        try:
            async with session.get(f"{API_BASE_URL}/chat/session/{session_id}") as response:
                if response.status == 200:
                    data = await response.json()
                    messages = data.get("messages", [])
                    print(f"✅ Session has {len(messages)} messages (including greeting)")
                    
                    # Should have greeting + our test messages
                    expected_count = 1 + (len(test_cases) * 2)  # greeting + (user + bot) * test_cases
                    if len(messages) >= expected_count:
                        print(f"✅ All messages persisted correctly")
                    else:
                        print(f"⚠️  Expected ~{expected_count} messages, got {len(messages)}")
                else:
                    print(f"❌ Failed to retrieve session: {response.status}")
        except Exception as e:
            print(f"❌ Session persistence test failed: {str(e)}")

async def main():
    await test_llm_integration()
    print(f"\n🏁 LLM Integration Test Complete")

if __name__ == "__main__":
    asyncio.run(main())