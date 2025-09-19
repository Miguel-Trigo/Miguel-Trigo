from database import database
from models import CourseModule, Lesson, FAQ
import asyncio
import logging

logger = logging.getLogger(__name__)

# Initial data based on mock.js
INITIAL_CURRICULUM = [
    {
        "title": "Python Fundamentals for AI",
        "duration": "Week 1-2",
        "description": "Master Python programming essentials and data manipulation libraries crucial for AI development.",
        "topics": [
            "Python syntax and data structures",
            "NumPy for numerical computing",
            "Pandas for data manipulation",
            "Matplotlib for data visualization",
            "Jupyter notebooks and development environment"
        ],
        "order": 1
    },
    {
        "title": "Mathematics for Machine Learning",
        "duration": "Week 3-4", 
        "description": "Build a solid mathematical foundation covering linear algebra, statistics, and calculus concepts.",
        "topics": [
            "Linear algebra fundamentals",
            "Statistics and probability",
            "Basic calculus for optimization",
            "Vector operations and matrix math",
            "Practical math applications in ML"
        ],
        "order": 2
    },
    {
        "title": "Introduction to Machine Learning",
        "duration": "Week 5-6",
        "description": "Understand core ML concepts, algorithms, and when to apply different techniques.",
        "topics": [
            "Supervised vs unsupervised learning",
            "Linear and logistic regression",
            "Decision trees and random forests",
            "Model evaluation and validation",
            "Feature engineering basics"
        ],
        "order": 3
    },
    {
        "title": "Deep Learning Fundamentals", 
        "duration": "Week 7-8",
        "description": "Dive into neural networks and deep learning architectures using modern frameworks.",
        "topics": [
            "Neural network architecture",
            "Backpropagation and gradient descent",
            "TensorFlow and Keras basics",
            "Convolutional Neural Networks (CNNs)",
            "Building your first neural network"
        ],
        "order": 4
    },
    {
        "title": "Computer Vision Basics",
        "duration": "Week 9-10",
        "description": "Learn to work with images and build computer vision applications.",
        "topics": [
            "Image processing with OpenCV",
            "CNN architectures for vision",
            "Image classification projects",
            "Object detection fundamentals",
            "Transfer learning techniques"
        ],
        "order": 5
    },
    {
        "title": "Capstone Project & Deployment",
        "duration": "Week 11-12",
        "description": "Apply everything you've learned in a real-world project and learn deployment strategies.",
        "topics": [
            "End-to-end ML project development",
            "Model deployment with Flask/FastAPI",
            "Cloud deployment strategies",
            "Model monitoring and maintenance",
            "Portfolio development and presentation"
        ],
        "order": 6
    }
]

INITIAL_LESSONS = [
    {
        "title": "Your First Neural Network",
        "duration": "25 min",
        "difficulty": "Beginner",
        "keyPoints": [
            "Understand what neural networks are and how they work",
            "Build a simple neural network from scratch",
            "Train your model on real data",
            "Visualize the learning process",
            "Common mistakes and how to avoid them"
        ],
        "order": 1
    },
    {
        "title": "Data Preprocessing Magic",
        "duration": "30 min", 
        "difficulty": "Beginner",
        "keyPoints": [
            "Clean and prepare messy real-world datasets",
            "Handle missing values effectively",
            "Scale and normalize features",
            "Feature selection techniques",
            "Best practices for data splitting"
        ],
        "order": 2
    },
    {
        "title": "Building an Image Classifier",
        "duration": "45 min",
        "difficulty": "Intermediate", 
        "keyPoints": [
            "Load and preprocess image data",
            "Design CNN architecture",
            "Train on custom datasets",
            "Improve accuracy with data augmentation",
            "Deploy your model for real-time predictions"
        ],
        "order": 3
    },
    {
        "title": "Machine Learning in Production",
        "duration": "35 min",
        "difficulty": "Intermediate",
        "keyPoints": [
            "Deploy models to cloud platforms",
            "Create APIs for model serving", 
            "Monitor model performance",
            "Handle model versioning",
            "Scale for high-traffic applications"
        ],
        "order": 4
    }
]

INITIAL_FAQS = [
    {
        "question": "Do I need prior programming experience?",
        "answer": "No prior programming experience is required! We start with Python basics and gradually build up to advanced AI concepts. Our course is designed for complete beginners, with plenty of hands-on practice and support along the way.",
        "category": "prerequisites",
        "order": 1
    },
    {
        "question": "What software and tools will I need?",
        "answer": "You'll need a computer with internet access. We'll guide you through setting up Python, Jupyter notebooks, and all necessary libraries. Most tools we use are free and open-source. We also provide cloud-based alternatives if you prefer not to install software locally.",
        "category": "technical",
        "order": 2
    },
    {
        "question": "How much time should I dedicate each week?",
        "answer": "We recommend 8-10 hours per week for optimal learning. This includes watching lectures (3-4 hours), completing assignments (3-4 hours), and working on projects (2-3 hours). The course is self-paced, so you can adjust based on your schedule.",
        "category": "time",
        "order": 3
    },
    {
        "question": "Will I receive a certificate upon completion?",
        "answer": "Yes! You'll receive a verified certificate of completion that you can add to your LinkedIn profile and resume. The certificate includes details about the skills you've learned and projects you've completed during the course.",
        "category": "certification",
        "order": 4
    },
    {
        "question": "What kind of career support do you provide?",
        "answer": "We offer comprehensive career support including resume review, portfolio development guidance, interview preparation, and access to our job board with partner companies. Many of our graduates have successfully transitioned into AI/ML roles.",
        "category": "career",
        "order": 5
    },
    {
        "question": "Can I access the course materials after completion?",
        "answer": "Absolutely! You get lifetime access to all course materials, including future updates and new content. You'll also have access to our alumni community and ongoing support from instructors.",
        "category": "access",
        "order": 6
    },
    {
        "question": "What if the course isn't right for me?",
        "answer": "We offer a 30-day money-back guarantee. If you're not satisfied with the course content or teaching style within the first 30 days, we'll provide a full refund, no questions asked.",
        "category": "guarantee",
        "order": 7
    },
    {
        "question": "Are there any prerequisites for the advanced topics?",
        "answer": "The course is structured to build knowledge progressively. Each module builds on the previous ones, so following the recommended sequence is important. We provide additional resources and practice problems for students who want to dive deeper into specific topics.",
        "category": "prerequisites",
        "order": 8
    }
]

async def seed_database():
    """Seed the database with initial data"""
    try:
        await database.connect_to_mongo()
        
        # Clear existing data
        await database.db.course_modules.delete_many({})
        await database.db.lessons.delete_many({})
        await database.db.faqs.delete_many({})
        
        # Insert curriculum data
        curriculum_docs = []
        for module_data in INITIAL_CURRICULUM:
            module = CourseModule(**module_data)
            curriculum_docs.append(module.model_dump())
        
        if curriculum_docs:
            result = await database.db.course_modules.insert_many(curriculum_docs)
            logger.info(f"Inserted {len(result.inserted_ids)} course modules")
        
        # Insert lessons data
        lesson_docs = []
        for lesson_data in INITIAL_LESSONS:
            lesson = Lesson(**lesson_data)
            lesson_docs.append(lesson.model_dump())
        
        if lesson_docs:
            result = await database.db.lessons.insert_many(lesson_docs)
            logger.info(f"Inserted {len(result.inserted_ids)} lessons")
        
        # Insert FAQ data
        faq_docs = []
        for faq_data in INITIAL_FAQS:
            faq = FAQ(**faq_data)
            faq_docs.append(faq.model_dump())
        
        if faq_docs:
            result = await database.db.faqs.insert_many(faq_docs)
            logger.info(f"Inserted {len(result.inserted_ids)} FAQs")
        
        logger.info("Database seeded successfully!")
        
    except Exception as e:
        logger.error(f"Error seeding database: {str(e)}")
        raise e
    finally:
        await database.close_mongo_connection()

if __name__ == "__main__":
    import os
    from pathlib import Path
    from dotenv import load_dotenv
    
    # Load environment variables
    ROOT_DIR = Path(__file__).parent
    load_dotenv(ROOT_DIR / '.env')
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Run seeding
    asyncio.run(seed_database())