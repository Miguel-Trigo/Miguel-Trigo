from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

# Course Module Models
class CourseModule(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    duration: str
    description: str
    topics: List[str]
    order: int
    created_at: datetime = Field(default_factory=datetime.utcnow)

class CourseModuleCreate(BaseModel):
    title: str
    duration: str
    description: str
    topics: List[str]
    order: int

# Lesson Models
class Lesson(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    duration: str
    difficulty: str
    key_points: List[str] = Field(alias="keyPoints")
    module_id: Optional[str] = Field(None, alias="moduleId")
    video_url: Optional[str] = Field(None, alias="videoUrl")
    order: int
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True

class LessonCreate(BaseModel):
    title: str
    duration: str
    difficulty: str
    key_points: List[str] = Field(alias="keyPoints")
    module_id: Optional[str] = Field(None, alias="moduleId")
    video_url: Optional[str] = Field(None, alias="videoUrl")
    order: int

    class Config:
        allow_population_by_field_name = True

# FAQ Models
class FAQ(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    question: str
    answer: str
    category: str = "general"
    order: int
    is_active: bool = Field(True, alias="isActive")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True

class FAQCreate(BaseModel):
    question: str
    answer: str
    category: str = "general"
    order: int
    is_active: bool = Field(True, alias="isActive")

    class Config:
        allow_population_by_field_name = True

# Chat Models
class ChatMessage(BaseModel):
    text: str
    is_bot: bool = Field(alias="isBot")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    message_type: str = Field("human", alias="messageType")  # "faq", "ai", "human"

    class Config:
        allow_population_by_field_name = True

class ChatSession(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    session_id: str = Field(alias="sessionId")
    messages: List[ChatMessage] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_activity: datetime = Field(default_factory=datetime.utcnow, alias="lastActivity")

    class Config:
        allow_population_by_field_name = True

class ChatSessionCreate(BaseModel):
    session_id: str = Field(alias="sessionId")

    class Config:
        allow_population_by_field_name = True

class ChatMessageRequest(BaseModel):
    session_id: str = Field(alias="sessionId")
    message: str

    class Config:
        allow_population_by_field_name = True

class ChatMessageResponse(BaseModel):
    text: str
    is_bot: bool = Field(alias="isBot")
    message_type: str = Field(alias="messageType")
    timestamp: datetime

    class Config:
        allow_population_by_field_name = True