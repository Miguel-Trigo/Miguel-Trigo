# Backend Development Contracts

## Current Frontend Mock Data Analysis

### Mock Data in `/app/frontend/src/data/mock.js`:
1. **Curriculum Data** - 6 course modules with topics
2. **Sample Lessons** - 4 interactive lesson previews  
3. **FAQ Data** - 8 frequently asked questions
4. **Chatbot FAQ Responses** - Predefined keyword-based responses

## Backend Implementation Plan

### 1. Database Models (MongoDB)

#### Course Module Model
```javascript
{
  _id: ObjectId,
  title: String,
  duration: String, 
  description: String,
  topics: [String],
  order: Number,
  createdAt: Date
}
```

#### Lesson Model  
```javascript
{
  _id: ObjectId,
  title: String,
  duration: String,
  difficulty: String, 
  keyPoints: [String],
  moduleId: ObjectId, // Reference to course module
  videoUrl: String, // Optional for future
  order: Number,
  createdAt: Date
}
```

#### FAQ Model
```javascript
{
  _id: ObjectId,
  question: String,
  answer: String,
  category: String, // e.g., "general", "pricing", "technical"
  order: Number,
  isActive: Boolean,
  createdAt: Date
}
```

#### Enrollment Model (for future)
```javascript
{
  _id: ObjectId,
  email: String,
  name: String,
  phone: String,
  enrollmentDate: Date,
  status: String, // "pending", "confirmed", "cancelled"
  paymentStatus: String
}
```

#### Chat Session Model
```javascript
{
  _id: ObjectId,
  sessionId: String,
  messages: [{
    text: String,
    isBot: Boolean,
    timestamp: Date,
    messageType: String // "faq", "ai", "human"
  }],
  createdAt: Date,
  lastActivity: Date
}
```

### 2. API Endpoints

#### Course Data APIs
- `GET /api/curriculum` - Fetch all course modules
- `GET /api/lessons` - Fetch sample lessons  
- `GET /api/lessons/:id` - Get specific lesson details

#### FAQ APIs
- `GET /api/faqs` - Fetch all FAQs
- `GET /api/faqs/categories` - Get FAQ categories

#### Chatbot APIs
- `POST /api/chat/message` - Send message to chatbot
- `GET /api/chat/session/:sessionId` - Get chat history
- `POST /api/chat/session` - Create new chat session

#### Contact/Enrollment APIs (for future)
- `POST /api/contact` - Contact form submission
- `POST /api/enroll` - Course enrollment

### 3. LLM Integration Plan

#### Chatbot Logic Flow:
1. **User sends message** → Frontend to `POST /api/chat/message`
2. **Backend processes**:
   - First check for FAQ keyword matches (fast response)
   - If no FAQ match, send to LLM with course context
   - Store conversation in database
3. **LLM Context Prompt**:
   ```
   You are a helpful course assistant for "AI Mastery" - a beginner-level AI & Machine Learning course.
   
   Course Details:
   - 12-week beginner program
   - Price: $299 (early bird) / $399 regular  
   - 50+ hands-on projects
   - Covers Python, Math, ML, Deep Learning, Computer Vision
   - Certificate provided
   - Lifetime access
   
   Respond helpfully about course content, pricing, requirements, and benefits.
   Be encouraging and professional. If asked about topics outside the course, politely redirect to course-related questions.
   ```

#### Required LLM Integration:
- Use **Emergent LLM Key** for seamless integration
- Implement fallback to predefined responses if LLM fails
- Add conversation context for better responses

### 4. Frontend Integration Changes

#### Remove Mock Data:
- Delete `/app/frontend/src/data/mock.js`
- Replace mock imports with API calls

#### New Frontend Services:
```javascript
// services/api.js
const API_BASE = process.env.REACT_APP_BACKEND_URL + '/api';

export const courseAPI = {
  getCurriculum: () => axios.get(`${API_BASE}/curriculum`),
  getLessons: () => axios.get(`${API_BASE}/lessons`),
  getLesson: (id) => axios.get(`${API_BASE}/lessons/${id}`)
};

export const faqAPI = {
  getFAQs: () => axios.get(`${API_BASE}/faqs`)
};

export const chatAPI = {
  sendMessage: (sessionId, message) => 
    axios.post(`${API_BASE}/chat/message`, { sessionId, message }),
  createSession: () => axios.post(`${API_BASE}/chat/session`),
  getHistory: (sessionId) => axios.get(`${API_BASE}/chat/session/${sessionId}`)
};
```

#### Component Updates:
- **LandingPage.jsx**: Replace mock data with API calls
- **Chatbot.jsx**: Integrate with chat API and session management
- Add loading states and error handling

### 5. Implementation Steps

1. **Setup Database Collections** - Initialize with mock data
2. **Create API Routes** - Basic CRUD operations  
3. **Implement LLM Integration** - Chat functionality with Emergent LLM
4. **Update Frontend** - Remove mocks, add API integration
5. **Testing** - Ensure all features work seamlessly

### 6. Environment Variables Needed

```bash
# Backend .env additions
EMERGENT_LLM_KEY=<from emergent_integrations_manager>
```

### 7. Success Metrics

✅ **Curriculum loads from database**  
✅ **Lessons preview works with real data**  
✅ **FAQ section powered by database**  
✅ **Chatbot responds with AI + predefined answers**  
✅ **Chat sessions persist and work across page refreshes**  
✅ **No mock data remaining in frontend**

## Integration Protocol

1. **Backend Development** - Database models + API endpoints + LLM setup
2. **Frontend Integration** - Replace mocks with API calls
3. **Testing** - Verify all functionality works end-to-end
4. **Bug Fixes** - Address any integration issues

This contract ensures a smooth transition from mock data to a fully functional backend while maintaining all current frontend functionality.