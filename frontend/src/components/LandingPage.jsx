import React, { useState, useEffect } from 'react';
import { BookOpen, Play, Users, Clock, MessageCircle, Star, ChevronRight } from 'lucide-react';
import { Button } from './ui/button';
import { Card } from './ui/card';
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from './ui/accordion';
import CountdownTimer from './CountdownTimer';
import Chatbot from './Chatbot';
import { courseAPI, faqAPI } from '../services/api';

const LandingPage = () => {
  const [curriculum, setCurriculum] = useState([]);
  const [lessons, setLessons] = useState([]);
  const [faqs, setFaqs] = useState([]);
  const [selectedLesson, setSelectedLesson] = useState(null);
  const [isChatbotOpen, setIsChatbotOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Load data on component mount
  useEffect(() => {
    const loadData = async () => {
      try {
        setLoading(true);
        const [curriculumData, lessonsData, faqData] = await Promise.all([
          courseAPI.getCurriculum(),
          courseAPI.getLessons(),
          faqAPI.getFAQs()
        ]);
        
        setCurriculum(curriculumData);
        setLessons(lessonsData);
        setFaqs(faqData);
        setError(null);
      } catch (err) {
        console.error('Error loading data:', err);
        setError('Failed to load course data. Please refresh the page.');
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, []);

  const handleLessonPreview = (lesson) => {
    setSelectedLesson(lesson);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-white flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-green-500 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading course content...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-white flex items-center justify-center">
        <div className="text-center">
          <div className="text-red-500 mb-4">⚠️</div>
          <p className="text-gray-600 mb-4">{error}</p>
          <Button onClick={() => window.location.reload()} className="btn-primary">
            Retry
          </Button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-white">
      {/* Navigation */}
      <nav className="nav-header">
        <div className="flex items-center space-x-2">
          <BookOpen className="h-6 w-6 text-green-600" />
          <span className="font-semibold text-lg">AI Mastery</span>
        </div>
        <div className="hidden md:flex items-center space-x-6">
          <a href="#curriculum" className="nav-link">Curriculum</a>
          <a href="#preview" className="nav-link">Preview</a>
          <a href="#faq" className="nav-link">FAQ</a>
          <Button className="btn-primary">Enroll Now</Button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="hero-section">
        <div className="hero-content">
          <h1 className="heading-1 mb-6">
            Master AI & Machine Learning
            <br />
            <span className="text-green-600">From Zero to Hero</span>
          </h1>
          <p className="body-large mb-8 text-gray-600">
            Join thousands of students learning cutting-edge AI and ML concepts through hands-on projects, 
            real-world applications, and expert guidance.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-12">
            <Button className="btn-primary text-lg px-8 py-4">
              <Play className="mr-2 h-5 w-5" />
              Start Learning Today
            </Button>
            <Button className="btn-secondary text-lg px-8 py-4">
              <BookOpen className="mr-2 h-5 w-5" />
              View Curriculum
            </Button>
          </div>
          
          {/* Course Stats */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-16">
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-2">12 Weeks</div>
              <div className="text-gray-600">Complete Course</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-2">50+ Projects</div>
              <div className="text-gray-600">Hands-on Learning</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-2">5,000+</div>
              <div className="text-gray-600">Happy Students</div>
            </div>
          </div>
        </div>
      </section>

      {/* Enrollment Countdown */}
      <section className="py-16 bg-gray-50">
        <div className="container">
          <CountdownTimer />
        </div>
      </section>

      {/* Course Curriculum */}
      <section id="curriculum" className="py-16">
        <div className="container">
          <div className="text-center mb-16">
            <h2 className="heading-2 mb-4">Complete Course Curriculum</h2>
            <p className="body-large text-gray-600 max-w-2xl mx-auto">
              Structured learning path designed to take you from complete beginner to confident AI practitioner
            </p>
          </div>

          <div className="ai-grid">
            {curriculum.map((module, index) => (
              <Card key={module.id} className="product-card">
                <div className="flex items-start justify-between mb-4">
                  <div className="flex items-center space-x-3">
                    <div className="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center">
                      <span className="text-green-600 font-semibold">{module.order}</span>
                    </div>
                    <div>
                      <h3 className="heading-3 mb-1">{module.title}</h3>
                      <p className="caption">{module.duration}</p>
                    </div>
                  </div>
                  <Clock className="h-5 w-5 text-gray-400" />
                </div>
                <p className="body-small text-gray-600 mb-4">{module.description}</p>
                <div className="space-y-2">
                  {module.topics.slice(0, 3).map((topic, topicIndex) => (
                    <div key={topicIndex} className="flex items-center text-sm text-gray-600">
                      <ChevronRight className="h-4 w-4 mr-2 text-green-500" />
                      {topic}
                    </div>
                  ))}
                  {module.topics.length > 3 && (
                    <div className="text-sm text-green-600 font-medium">
                      +{module.topics.length - 3} more topics
                    </div>
                  )}
                </div>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Interactive Preview */}
      <section id="preview" className="py-16 bg-gray-50">
        <div className="container">
          <div className="text-center mb-16">
            <h2 className="heading-2 mb-4">Experience Our Teaching Style</h2>
            <p className="body-large text-gray-600 max-w-2xl mx-auto">
              Get a taste of our interactive lessons and see how we make complex AI concepts easy to understand
            </p>
          </div>

          <div className="grid lg:grid-cols-2 gap-8">
            {/* Lesson List */}
            <div className="space-y-4">
              <h3 className="heading-3 mb-6">Sample Lessons</h3>
              {lessons.map((lesson, index) => (
                <Card 
                  key={lesson.id}
                  className={`product-card cursor-pointer transition-all ${
                    selectedLesson?.id === lesson.id ? 'ring-2 ring-green-500 bg-green-50' : ''
                  }`}
                  onClick={() => handleLessonPreview(lesson)}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-4">
                      <div className="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                        <Play className="h-6 w-6 text-green-600" />
                      </div>
                      <div>
                        <h4 className="font-semibold text-gray-900">{lesson.title}</h4>
                        <p className="text-sm text-gray-600">{lesson.duration}</p>
                      </div>
                    </div>
                    <ChevronRight className="h-5 w-5 text-gray-400" />
                  </div>
                </Card>
              ))}
            </div>

            {/* Preview Content */}
            <div className="lg:sticky lg:top-8">
              {selectedLesson ? (
                <Card className="product-card">
                  <div className="mb-4">
                    <h3 className="heading-3 mb-2">{selectedLesson.title}</h3>
                    <div className="flex items-center space-x-4 text-sm text-gray-600 mb-4">
                      <span className="flex items-center">
                        <Clock className="h-4 w-4 mr-1" />
                        {selectedLesson.duration}
                      </span>
                      <span className="flex items-center">
                        <Star className="h-4 w-4 mr-1 text-yellow-500" />
                        {selectedLesson.difficulty}
                      </span>
                    </div>
                  </div>

                  <div className="aspect-video bg-gray-900 rounded-lg mb-6 flex items-center justify-center">
                    <div className="text-center text-white">
                      <Play className="h-16 w-16 mx-auto mb-4 opacity-70" />
                      <p className="text-lg font-medium">Video Preview</p>
                      <p className="text-sm opacity-70">{selectedLesson.title}</p>
                    </div>
                  </div>

                  <div>
                    <h4 className="font-semibold mb-3">What you'll learn:</h4>
                    <ul className="space-y-2">
                      {selectedLesson.keyPoints.map((point, index) => (
                        <li key={index} className="flex items-start">
                          <ChevronRight className="h-4 w-4 mr-2 text-green-500 mt-0.5 flex-shrink-0" />
                          <span className="text-sm text-gray-600">{point}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                </Card>
              ) : (
                <Card className="product-card text-center py-16">
                  <BookOpen className="h-16 w-16 mx-auto mb-4 text-gray-300" />
                  <h3 className="heading-3 mb-2 text-gray-500">Select a Lesson</h3>
                  <p className="text-gray-400">Choose a lesson from the left to see the preview</p>
                </Card>
              )}
            </div>
          </div>
        </div>
      </section>

      {/* FAQ Section */}
      <section id="faq" className="py-16">
        <div className="container max-w-4xl">
          <div className="text-center mb-16">
            <h2 className="heading-2 mb-4">Frequently Asked Questions</h2>
            <p className="body-large text-gray-600">
              Everything you need to know about our AI & Machine Learning course
            </p>
          </div>

          <Accordion type="single" collapsible className="space-y-4">
            {faqs.map((faq, index) => (
              <AccordionItem key={faq.id} value={`item-${index}`} className="border border-gray-200 rounded-lg px-6">
                <AccordionTrigger className="text-left font-semibold hover:no-underline">
                  {faq.question}
                </AccordionTrigger>
                <AccordionContent className="text-gray-600 pt-2">
                  {faq.answer}
                </AccordionContent>
              </AccordionItem>
            ))}
          </Accordion>
        </div>
      </section>

      {/* Final CTA */}
      <section className="py-16 bg-gradient-to-r from-green-50 to-blue-50">
        <div className="container text-center">
          <h2 className="heading-2 mb-4">Ready to Start Your AI Journey?</h2>
          <p className="body-large text-gray-600 mb-8 max-w-2xl mx-auto">
            Join thousands of students who have transformed their careers with our comprehensive AI & ML course
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Button className="btn-primary text-lg px-8 py-4">
              <Users className="mr-2 h-5 w-5" />
              Enroll Now - $299
            </Button>
            <Button className="btn-secondary text-lg px-8 py-4">
              <MessageCircle className="mr-2 h-5 w-5" />
              Contact Us
            </Button>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-16">
        <div className="container">
          <div className="grid md:grid-cols-4 gap-8">
            <div>
              <div className="flex items-center space-x-2 mb-4">
                <BookOpen className="h-6 w-6 text-green-500" />
                <span className="font-semibold text-xl">AI Mastery</span>
              </div>
              <p className="text-gray-400">
                Empowering the next generation of AI professionals through comprehensive, hands-on education.
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Course</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-green-500 transition-colors">Curriculum</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Preview</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Pricing</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Certification</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Support</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-green-500 transition-colors">FAQ</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Contact</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Community</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Help Center</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Company</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-green-500 transition-colors">About</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Blog</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Careers</a></li>
                <li><a href="#" className="hover:text-green-500 transition-colors">Privacy</a></li>
              </ul>
            </div>
          </div>
          <div className="border-t border-gray-800 mt-12 pt-8 text-center text-gray-400">
            <p>&copy; 2024 AI Mastery. All rights reserved.</p>
          </div>
        </div>
      </footer>

      {/* Chatbot */}
      <Chatbot isOpen={isChatbotOpen} onToggle={() => setIsChatbotOpen(!isChatbotOpen)} />
      
      {/* Floating Chat Button */}
      {!isChatbotOpen && (
        <button
          onClick={() => setIsChatbotOpen(true)}
          className="fixed bottom-6 right-6 w-14 h-14 bg-green-500 hover:bg-green-600 text-white rounded-full shadow-lg flex items-center justify-center transition-all hover:scale-110 z-40"
        >
          <MessageCircle className="h-6 w-6" />
        </button>
      )}
    </div>
  );
};

export default LandingPage;