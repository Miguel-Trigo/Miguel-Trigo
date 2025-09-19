#!/usr/bin/env python3
"""
Focused test for the two failing test cases
"""

import asyncio
import aiohttp
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://ml-course-portal-2.preview.emergentagent.com')
API_BASE_URL = f"{BACKEND_URL}/api"

async def test_chat_session_greeting():
    """Test chat session greeting message structure"""
    print("=== Testing Chat Session Greeting ===")
    
    async with aiohttp.ClientSession() as session:
        # Create session
        async with session.post(f"{API_BASE_URL}/chat/session") as response:
            if response.status == 200:
                data = await response.json()
                session_id = data.get("session_id")
                print(f"✅ Created session: {session_id}")
                
                # Get session details
                async with session.get(f"{API_BASE_URL}/chat/session/{session_id}") as response:
                    if response.status == 200:
                        data = await response.json()
                        print(f"Session data: {json.dumps(data, indent=2)}")
                        
                        messages = data.get("messages", [])
                        if messages and len(messages) > 0:
                            first_message = messages[0]
                            print(f"First message: {first_message}")
                            
                            # Check the correct field name
                            if first_message.get("is_bot"):  # Note: is_bot not isBot
                                print("✅ Greeting message found with is_bot=True")
                                return True
                            else:
                                print(f"❌ First message is_bot field: {first_message.get('is_bot')}")
                        else:
                            print("❌ No messages found")
                    else:
                        print(f"❌ Failed to get session: {response.status}")
            else:
                print(f"❌ Failed to create session: {response.status}")
    
    return False

async def test_cors_headers():
    """Test CORS headers with different methods"""
    print("\n=== Testing CORS Headers ===")
    
    async with aiohttp.ClientSession() as session:
        # Test with OPTIONS request (preflight)
        try:
            headers = {
                'Origin': 'https://ml-course-portal-2.preview.emergentagent.com',
                'Access-Control-Request-Method': 'GET',
                'Access-Control-Request-Headers': 'Content-Type'
            }
            
            async with session.options(f"{API_BASE_URL}/health", headers=headers) as response:
                print(f"OPTIONS response status: {response.status}")
                print(f"Response headers: {dict(response.headers)}")
                
                if 'access-control-allow-origin' in response.headers:
                    print(f"✅ CORS headers found: {response.headers['access-control-allow-origin']}")
                    return True
                else:
                    print("❌ No CORS headers in OPTIONS response")
        except Exception as e:
            print(f"OPTIONS request failed: {e}")
        
        # Test with regular GET request
        try:
            headers = {'Origin': 'https://ml-course-portal-2.preview.emergentagent.com'}
            async with session.get(f"{API_BASE_URL}/health", headers=headers) as response:
                print(f"GET response status: {response.status}")
                print(f"Response headers: {dict(response.headers)}")
                
                if 'access-control-allow-origin' in response.headers:
                    print(f"✅ CORS headers found in GET: {response.headers['access-control-allow-origin']}")
                    return True
                else:
                    print("❌ No CORS headers in GET response")
        except Exception as e:
            print(f"GET request failed: {e}")
    
    return False

async def main():
    print(f"🔍 Focused Backend Testing for: {API_BASE_URL}")
    
    greeting_ok = await test_chat_session_greeting()
    cors_ok = await test_cors_headers()
    
    print(f"\n📊 Results:")
    print(f"Chat Session Greeting: {'✅ PASS' if greeting_ok else '❌ FAIL'}")
    print(f"CORS Headers: {'✅ PASS' if cors_ok else '❌ FAIL'}")

if __name__ == "__main__":
    asyncio.run(main())