from fastapi import FastAPI, APIRouter, HTTPException, Depends
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List
import uuid
from datetime import datetime

# Import our custom modules
from database import database, get_database
from models import (
    CourseModule, CourseModuleCreate,
    Lesson, LessonCreate,
    FAQ, FAQCreate,
    ChatSession, ChatSessionCreate, ChatMessageRequest, ChatMessageResponse,
    ChatMessage
)
from chat_service import ChatService

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Initialize chat service
chat_service = ChatService()

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Startup and shutdown events
@app.on_event("startup")
async def startup_db_client():
    await database.connect_to_mongo()
    logging.info("Connected to MongoDB")

@app.on_event("shutdown")
async def shutdown_db_client():
    await database.close_mongo_connection()
    logging.info("Disconnected from MongoDB")

# Course Curriculum Endpoints
@api_router.get("/curriculum", response_model=List[CourseModule])
async def get_curriculum(db=Depends(get_database)):
    """Get all course modules"""
    try:
        collection = await db.get_collection("course_modules")
        cursor = collection.find().sort("order", 1)
        modules = await cursor.to_list(length=100)
        return [CourseModule(**module) for module in modules]
    except Exception as e:
        logging.error(f"Error fetching curriculum: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch curriculum")

@api_router.post("/curriculum", response_model=CourseModule)
async def create_module(module: CourseModuleCreate, db=Depends(get_database)):
    """Create a new course module"""
    try:
        collection = await db.get_collection("course_modules")
        new_module = CourseModule(**module.dict())
        await collection.insert_one(new_module.model_dump())
        return new_module
    except Exception as e:
        logging.error(f"Error creating module: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create module")

# Lessons Endpoints
@api_router.get("/lessons", response_model=List[Lesson])
async def get_lessons(db=Depends(get_database)):
    """Get all sample lessons"""
    try:
        collection = await db.get_collection("lessons")
        cursor = collection.find().sort("order", 1)
        lessons = await cursor.to_list(length=100)
        return [Lesson(**lesson) for lesson in lessons]
    except Exception as e:
        logging.error(f"Error fetching lessons: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch lessons")

@api_router.get("/lessons/{lesson_id}", response_model=Lesson)
async def get_lesson(lesson_id: str, db=Depends(get_database)):
    """Get a specific lesson by ID"""
    try:
        collection = await db.get_collection("lessons")
        lesson = await collection.find_one({"id": lesson_id})
        if not lesson:
            raise HTTPException(status_code=404, detail="Lesson not found")
        return Lesson(**lesson)
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error fetching lesson {lesson_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch lesson")

@api_router.post("/lessons", response_model=Lesson)
async def create_lesson(lesson: LessonCreate, db=Depends(get_database)):
    """Create a new lesson"""
    try:
        collection = await db.get_collection("lessons")
        new_lesson = Lesson(**lesson.dict())
        await collection.insert_one(new_lesson.model_dump())
        return new_lesson
    except Exception as e:
        logging.error(f"Error creating lesson: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create lesson")

# FAQ Endpoints
@api_router.get("/faqs", response_model=List[FAQ])
async def get_faqs(db=Depends(get_database)):
    """Get all FAQs"""
    try:
        collection = await db.get_collection("faqs")
        cursor = collection.find({"is_active": True}).sort("order", 1)
        faqs = await cursor.to_list(length=100)
        return [FAQ(**faq) for faq in faqs]
    except Exception as e:
        logging.error(f"Error fetching FAQs: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch FAQs")

@api_router.get("/faqs/categories")
async def get_faq_categories(db=Depends(get_database)):
    """Get all FAQ categories"""
    try:
        collection = await db.get_collection("faqs")
        categories = await collection.distinct("category")
        return {"categories": categories}
    except Exception as e:
        logging.error(f"Error fetching FAQ categories: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch FAQ categories")

@api_router.post("/faqs", response_model=FAQ)
async def create_faq(faq: FAQCreate, db=Depends(get_database)):
    """Create a new FAQ"""
    try:
        collection = await db.get_collection("faqs")
        new_faq = FAQ(**faq.dict())
        await collection.insert_one(new_faq.model_dump())
        return new_faq
    except Exception as e:
        logging.error(f"Error creating FAQ: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create FAQ")

# Chat Endpoints
@api_router.post("/chat/session", response_model=dict)
async def create_chat_session(db=Depends(get_database)):
    """Create a new chat session"""
    try:
        session_id = str(uuid.uuid4())
        collection = await db.get_collection("chat_sessions")
        
        # Create initial session with greeting message
        greeting_message = ChatMessage(
            text=chat_service.get_default_greeting(),
            is_bot=True,
            message_type="greeting"
        )
        
        new_session = ChatSession(
            session_id=session_id,
            messages=[greeting_message]
        )
        
        await collection.insert_one(new_session.model_dump())
        return {"session_id": session_id, "message": "Chat session created successfully"}
    except Exception as e:
        logging.error(f"Error creating chat session: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create chat session")

@api_router.get("/chat/session/{session_id}")
async def get_chat_history(session_id: str, db=Depends(get_database)):
    """Get chat history for a session"""
    try:
        collection = await db.get_collection("chat_sessions")
        session = await collection.find_one({"session_id": session_id})
        if not session:
            raise HTTPException(status_code=404, detail="Chat session not found")
        
        chat_session = ChatSession(**session)
        return {
            "session_id": session_id,
            "messages": [msg.model_dump() for msg in chat_session.messages],
            "created_at": chat_session.created_at,
            "last_activity": chat_session.last_activity
        }
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error fetching chat history for {session_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch chat history")

@api_router.post("/chat/message", response_model=ChatMessageResponse)
async def send_chat_message(request: ChatMessageRequest, db=Depends(get_database)):
    """Send a message to the chatbot"""
    try:
        collection = await db.get_collection("chat_sessions")
        
        # Find existing session or create new one
        session = await collection.find_one({"session_id": request.session_id})
        if not session:
            # Create new session if it doesn't exist
            greeting_message = ChatMessage(
                text=chat_service.get_default_greeting(),
                is_bot=True,
                message_type="greeting"
            )
            
            new_session = ChatSession(
                session_id=request.session_id,
                messages=[greeting_message]
            )
            
            await collection.insert_one(new_session.model_dump())
            session = new_session.model_dump()
        
        # Add user message
        user_message = ChatMessage(
            text=request.message,
            is_bot=False,
            message_type="human"
        )
        
        # Get bot response
        response_text, message_type = await chat_service.get_chat_response(
            request.session_id, 
            request.message
        )
        
        bot_message = ChatMessage(
            text=response_text,
            is_bot=True,
            message_type=message_type
        )
        
        # Update session with both messages
        await collection.update_one(
            {"session_id": request.session_id},
            {
                "$push": {
                    "messages": {
                        "$each": [user_message.model_dump(), bot_message.model_dump()]
                    }
                },
                "$set": {"last_activity": datetime.utcnow()}
            }
        )
        
        return ChatMessageResponse(
            text=bot_message.text,
            is_bot=bot_message.is_bot,
            message_type=bot_message.message_type,
            timestamp=bot_message.timestamp
        )
        
    except Exception as e:
        logging.error(f"Error processing chat message: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to process chat message")

# Health check endpoint
@api_router.get("/")
async def root():
    return {"message": "AI Course Landing Page API is running"}

@api_router.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ai-course-api"}

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)