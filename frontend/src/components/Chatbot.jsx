import React, { useState, useRef, useEffect } from 'react';
import { X, Send, MessageCircle, Bot, User } from 'lucide-react';
import { Card } from './ui/card';
import { Button } from './ui/button';
import { mockData } from '../data/mock';

const Chatbot = ({ isOpen, onToggle }) => {
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "Hi! I'm your AI course assistant. I can help answer questions about our AI & Machine Learning course. What would you like to know?",
      isBot: true,
      timestamp: new Date()
    }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(scrollToBottom, [messages]);

  const findFAQResponse = (userMessage) => {
    const message = userMessage.toLowerCase();
    
    for (const faq of mockData.chatbotFAQs) {
      if (faq.keywords.some(keyword => message.includes(keyword))) {
        return faq.response;
      }
    }
    
    return null;
  };

  const handleSendMessage = async () => {
    if (!inputValue.trim()) return;

    const userMessage = {
      id: Date.now(),
      text: inputValue,
      isBot: false,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsTyping(true);

    // Simulate typing delay
    setTimeout(() => {
      let botResponse;
      
      // First try to find a predefined FAQ response
      const faqResponse = findFAQResponse(inputValue);
      
      if (faqResponse) {
        botResponse = faqResponse;
      } else {
        // Default responses for common queries
        const message = inputValue.toLowerCase();
        if (message.includes('hello') || message.includes('hi')) {
          botResponse = "Hello! I'm here to help you with any questions about our AI & Machine Learning course. What would you like to know?";
        } else if (message.includes('curriculum') || message.includes('syllabus')) {
          botResponse = "Our 12-week curriculum covers Python fundamentals, mathematics for ML, machine learning basics, deep learning, computer vision, and ends with a capstone project. Would you like details about any specific module?";
        } else if (message.includes('instructor') || message.includes('teacher')) {
          botResponse = "Our course is taught by industry experts with years of experience in AI and machine learning. You'll have access to instructor support, live Q&A sessions, and a supportive learning community.";
        } else if (message.includes('start') || message.includes('begin')) {
          botResponse = "You can start immediately after enrollment! The course is self-paced, so you can begin learning right away. The next live cohort starts on January 15th.";
        } else {
          botResponse = "That's a great question! For detailed information about that topic, I'd recommend checking our FAQ section or contacting our support team directly. Is there anything else about the course structure, pricing, or curriculum I can help with?";
        }
      }

      const botMessage = {
        id: Date.now() + 1,
        text: botResponse,
        isBot: true,
        timestamp: new Date()
      };

      setMessages(prev => [...prev, botMessage]);
      setIsTyping(false);
    }, 1000 + Math.random() * 1000); // Random delay between 1-2 seconds
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const quickQuestions = [
    "What's the course price?",
    "Do I need programming experience?", 
    "How long is the course?",
    "Is there a certificate?"
  ];

  const handleQuickQuestion = (question) => {
    setInputValue(question);
  };

  if (!isOpen) return null;

  return (
    <div className="fixed bottom-6 right-6 w-96 h-[500px] z-50">
      <Card className="h-full flex flex-col bg-white shadow-2xl rounded-lg overflow-hidden">
        {/* Header */}
        <div className="bg-green-500 text-white p-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="w-8 h-8 bg-white bg-opacity-20 rounded-full flex items-center justify-center">
              <Bot className="h-5 w-5" />
            </div>
            <div>
              <h3 className="font-semibold">Course Assistant</h3>
              <p className="text-xs opacity-90">Online now</p>
            </div>
          </div>
          <button
            onClick={onToggle}
            className="text-white hover:bg-white hover:bg-opacity-20 rounded-full p-1 transition-colors"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {messages.map((message) => (
            <div
              key={message.id}
              className={`flex ${message.isBot ? 'justify-start' : 'justify-end'}`}
            >
              <div className={`flex items-start space-x-2 max-w-[80%] ${message.isBot ? '' : 'flex-row-reverse space-x-reverse'}`}>
                <div className={`w-6 h-6 rounded-full flex items-center justify-center flex-shrink-0 ${
                  message.isBot ? 'bg-green-100' : 'bg-blue-100'
                }`}>
                  {message.isBot ? (
                    <Bot className="h-3 w-3 text-green-600" />
                  ) : (
                    <User className="h-3 w-3 text-blue-600" />
                  )}
                </div>
                <div className={`rounded-lg p-3 ${
                  message.isBot 
                    ? 'bg-gray-100 text-gray-800' 
                    : 'bg-green-500 text-white'
                }`}>
                  <p className="text-sm">{message.text}</p>
                  <p className={`text-xs mt-1 ${
                    message.isBot ? 'text-gray-500' : 'text-green-100'
                  }`}>
                    {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </p>
                </div>
              </div>
            </div>
          ))}
          
          {isTyping && (
            <div className="flex justify-start">
              <div className="flex items-start space-x-2 max-w-[80%]">
                <div className="w-6 h-6 bg-green-100 rounded-full flex items-center justify-center flex-shrink-0">
                  <Bot className="h-3 w-3 text-green-600" />
                </div>
                <div className="bg-gray-100 rounded-lg p-3">
                  <div className="flex space-x-1">
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                  </div>
                </div>
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>

        {/* Quick Questions */}
        {messages.length === 1 && (
          <div className="px-4 pb-2">
            <p className="text-xs text-gray-500 mb-2">Quick questions:</p>
            <div className="flex flex-wrap gap-2">
              {quickQuestions.map((question, index) => (
                <button
                  key={index}
                  onClick={() => handleQuickQuestion(question)}
                  className="text-xs bg-gray-100 hover:bg-gray-200 text-gray-700 px-3 py-1 rounded-full transition-colors"
                >
                  {question}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Input */}
        <div className="border-t p-4">
          <div className="flex space-x-2">
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask about the course..."
              className="flex-1 border border-gray-300 rounded-full px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-green-500 focus:border-transparent"
              disabled={isTyping}
            />
            <Button
              onClick={handleSendMessage}
              disabled={!inputValue.trim() || isTyping}
              className="w-10 h-10 rounded-full bg-green-500 hover:bg-green-600 text-white flex items-center justify-center p-0"
            >
              <Send className="h-4 w-4" />
            </Button>
          </div>
        </div>
      </Card>
    </div>
  );
};

export default Chatbot;