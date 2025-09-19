export const mockData = {
  curriculum: [
    {
      title: "Python Fundamentals for AI",
      duration: "Week 1-2",
      description: "Master Python programming essentials and data manipulation libraries crucial for AI development.",
      topics: [
        "Python syntax and data structures",
        "NumPy for numerical computing",
        "Pandas for data manipulation",
        "Matplotlib for data visualization",
        "Jupyter notebooks and development environment"
      ]
    },
    {
      title: "Mathematics for Machine Learning",
      duration: "Week 3-4", 
      description: "Build a solid mathematical foundation covering linear algebra, statistics, and calculus concepts.",
      topics: [
        "Linear algebra fundamentals",
        "Statistics and probability",
        "Basic calculus for optimization",
        "Vector operations and matrix math",
        "Practical math applications in ML"
      ]
    },
    {
      title: "Introduction to Machine Learning",
      duration: "Week 5-6",
      description: "Understand core ML concepts, algorithms, and when to apply different techniques.",
      topics: [
        "Supervised vs unsupervised learning",
        "Linear and logistic regression",
        "Decision trees and random forests",
        "Model evaluation and validation",
        "Feature engineering basics"
      ]
    },
    {
      title: "Deep Learning Fundamentals", 
      duration: "Week 7-8",
      description: "Dive into neural networks and deep learning architectures using modern frameworks.",
      topics: [
        "Neural network architecture",
        "Backpropagation and gradient descent",
        "TensorFlow and Keras basics",
        "Convolutional Neural Networks (CNNs)",
        "Building your first neural network"
      ]
    },
    {
      title: "Computer Vision Basics",
      duration: "Week 9-10",
      description: "Learn to work with images and build computer vision applications.",
      topics: [
        "Image processing with OpenCV",
        "CNN architectures for vision",
        "Image classification projects",
        "Object detection fundamentals",
        "Transfer learning techniques"
      ]
    },
    {
      title: "Capstone Project & Deployment",
      duration: "Week 11-12",
      description: "Apply everything you've learned in a real-world project and learn deployment strategies.",
      topics: [
        "End-to-end ML project development",
        "Model deployment with Flask/FastAPI",
        "Cloud deployment strategies",
        "Model monitoring and maintenance",
        "Portfolio development and presentation"
      ]
    }
  ],

  sampleLessons: [
    {
      id: 1,
      title: "Your First Neural Network",
      duration: "25 min",
      difficulty: "Beginner",
      keyPoints: [
        "Understand what neural networks are and how they work",
        "Build a simple neural network from scratch",
        "Train your model on real data",
        "Visualize the learning process",
        "Common mistakes and how to avoid them"
      ]
    },
    {
      id: 2,
      title: "Data Preprocessing Magic",
      duration: "30 min", 
      difficulty: "Beginner",
      keyPoints: [
        "Clean and prepare messy real-world datasets",
        "Handle missing values effectively",
        "Scale and normalize features",
        "Feature selection techniques",
        "Best practices for data splitting"
      ]
    },
    {
      id: 3,
      title: "Building an Image Classifier",
      duration: "45 min",
      difficulty: "Intermediate", 
      keyPoints: [
        "Load and preprocess image data",
        "Design CNN architecture",
        "Train on custom datasets",
        "Improve accuracy with data augmentation",
        "Deploy your model for real-time predictions"
      ]
    },
    {
      id: 4,
      title: "Machine Learning in Production",
      duration: "35 min",
      difficulty: "Intermediate",
      keyPoints: [
        "Deploy models to cloud platforms",
        "Create APIs for model serving", 
        "Monitor model performance",
        "Handle model versioning",
        "Scale for high-traffic applications"
      ]
    }
  ],

  faqs: [
    {
      question: "Do I need prior programming experience?",
      answer: "No prior programming experience is required! We start with Python basics and gradually build up to advanced AI concepts. Our course is designed for complete beginners, with plenty of hands-on practice and support along the way."
    },
    {
      question: "What software and tools will I need?",
      answer: "You'll need a computer with internet access. We'll guide you through setting up Python, Jupyter notebooks, and all necessary libraries. Most tools we use are free and open-source. We also provide cloud-based alternatives if you prefer not to install software locally."
    },
    {
      question: "How much time should I dedicate each week?",
      answer: "We recommend 8-10 hours per week for optimal learning. This includes watching lectures (3-4 hours), completing assignments (3-4 hours), and working on projects (2-3 hours). The course is self-paced, so you can adjust based on your schedule."
    },
    {
      question: "Will I receive a certificate upon completion?",
      answer: "Yes! You'll receive a verified certificate of completion that you can add to your LinkedIn profile and resume. The certificate includes details about the skills you've learned and projects you've completed during the course."
    },
    {
      question: "What kind of career support do you provide?",
      answer: "We offer comprehensive career support including resume review, portfolio development guidance, interview preparation, and access to our job board with partner companies. Many of our graduates have successfully transitioned into AI/ML roles."
    },
    {
      question: "Can I access the course materials after completion?",
      answer: "Absolutely! You get lifetime access to all course materials, including future updates and new content. You'll also have access to our alumni community and ongoing support from instructors."
    },
    {
      question: "What if the course isn't right for me?",
      answer: "We offer a 30-day money-back guarantee. If you're not satisfied with the course content or teaching style within the first 30 days, we'll provide a full refund, no questions asked."
    },
    {
      question: "Are there any prerequisites for the advanced topics?",
      answer: "The course is structured to build knowledge progressively. Each module builds on the previous ones, so following the recommended sequence is important. We provide additional resources and practice problems for students who want to dive deeper into specific topics."
    }
  ],

  chatbotFAQs: [
    {
      keywords: ["price", "cost", "fee", "pricing", "money", "payment"],
      response: "Our course is currently priced at $299 (early bird special, regular price $399). This includes full access to all 12 weeks of content, lifetime updates, certificate of completion, and career support. We also offer a 30-day money-back guarantee!"
    },
    {
      keywords: ["duration", "long", "time", "weeks", "months"],
      response: "The course is 12 weeks long with a recommended 8-10 hours of study per week. However, it's completely self-paced, so you can take longer if needed. You get lifetime access to all materials!"
    },
    {
      keywords: ["beginner", "experience", "programming", "python", "prerequisite"],
      response: "Perfect! This course is designed for complete beginners. No prior programming or AI experience is required. We start with Python basics and gradually build up to advanced concepts with plenty of hands-on practice."
    },
    {
      keywords: ["certificate", "certification", "diploma", "credential"],
      response: "Yes! You'll receive a verified certificate of completion that includes details about the skills you've learned and projects completed. It's perfect for your LinkedIn profile and resume."
    },
    {
      keywords: ["job", "career", "work", "employment", "salary"],
      response: "We provide comprehensive career support including resume review, portfolio development, interview prep, and access to our job board. Many graduates have landed roles as ML Engineers, Data Scientists, and AI Developers with salaries ranging from $70k-$120k+."
    },
    {
      keywords: ["refund", "money back", "guarantee", "satisfied"],
      response: "We offer a 30-day money-back guarantee. If you're not completely satisfied with the course within the first 30 days, we'll provide a full refund, no questions asked."
    },
    {
      keywords: ["projects", "hands-on", "practical", "real-world"],
      response: "You'll work on 50+ hands-on projects throughout the course, including building neural networks, image classifiers, and deploying models to production. The final capstone project will be a complete end-to-end ML application for your portfolio."
    },
    {
      keywords: ["support", "help", "stuck", "questions", "instructor"],
      response: "You'll have access to instructor support through our community forum, weekly live Q&A sessions, and direct messaging. Our response time is typically within 24 hours. Plus, you'll be part of a supportive community of fellow learners!"
    }
  ]
};