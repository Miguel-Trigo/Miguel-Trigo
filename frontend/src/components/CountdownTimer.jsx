import React, { useState, useEffect } from 'react';
import { Clock, Calendar, Users } from 'lucide-react';
import { Card } from './ui/card';

const CountdownTimer = () => {
  const [timeLeft, setTimeLeft] = useState({
    days: 0,
    hours: 0,
    minutes: 0,
    seconds: 0
  });

  useEffect(() => {
    // Set target date to 7 days from now
    const targetDate = new Date();
    targetDate.setDate(targetDate.getDate() + 7);
    
    const timer = setInterval(() => {
      const now = new Date().getTime();
      const distance = targetDate.getTime() - now;

      if (distance > 0) {
        setTimeLeft({
          days: Math.floor(distance / (1000 * 60 * 60 * 24)),
          hours: Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60)),
          minutes: Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60)),
          seconds: Math.floor((distance % (1000 * 60)) / 1000)
        });
      } else {
        setTimeLeft({ days: 0, hours: 0, minutes: 0, seconds: 0 });
        clearInterval(timer);
      }
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  return (
    <div className="text-center">
      <div className="max-w-4xl mx-auto">
        <div className="flex items-center justify-center mb-6">
          <Calendar className="h-8 w-8 text-green-600 mr-3" />
          <h2 className="heading-2 text-gray-900">Limited Time Enrollment</h2>
        </div>
        
        <p className="body-large text-gray-600 mb-8 max-w-2xl mx-auto">
          Early bird pricing ends soon! Secure your spot in our next cohort and save $100 on the course fee.
        </p>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
          {[
            { label: 'Days', value: timeLeft.days },
            { label: 'Hours', value: timeLeft.hours },
            { label: 'Minutes', value: timeLeft.minutes },
            { label: 'Seconds', value: timeLeft.seconds }
          ].map((item, index) => (
            <Card key={index} className="product-card text-center py-6">
              <div className="text-3xl md:text-4xl font-bold text-green-600 mb-2">
                {String(item.value).padStart(2, '0')}
              </div>
              <div className="text-sm md:text-base font-medium text-gray-600 uppercase tracking-wider">
                {item.label}
              </div>
            </Card>
          ))}
        </div>

        <div className="bg-gradient-to-r from-green-50 to-blue-50 rounded-2xl p-8">
          <div className="flex flex-col md:flex-row items-center justify-between">
            <div className="text-left mb-6 md:mb-0">
              <h3 className="text-2xl font-bold text-gray-900 mb-2">Early Bird Special</h3>
              <div className="flex items-center space-x-4">
                <span className="text-3xl font-bold text-green-600">$299</span>
                <span className="text-xl text-gray-500 line-through">$399</span>
                <span className="bg-green-100 text-green-800 px-3 py-1 rounded-full text-sm font-semibold">
                  Save $100
                </span>
              </div>
              <p className="text-gray-600 mt-2">Full course access + certificate + lifetime updates</p>
            </div>
            
            <div className="flex flex-col sm:flex-row gap-4">
              <button className="btn-primary text-lg px-8 py-4">
                <Users className="mr-2 h-5 w-5" />
                Claim Early Bird Price
              </button>
              <button className="btn-secondary text-lg px-8 py-4">
                <Clock className="mr-2 h-5 w-5" />
                Remind Me Later
              </button>
            </div>
          </div>
        </div>

        <div className="mt-6 flex items-center justify-center space-x-6 text-sm text-gray-500">
          <div className="flex items-center">
            <Users className="h-4 w-4 mr-1" />
            <span>47 spots left</span>
          </div>
          <div className="flex items-center">
            <Clock className="h-4 w-4 mr-1" />
            <span>Next cohort: January 15th</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CountdownTimer;