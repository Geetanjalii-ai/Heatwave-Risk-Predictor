import React from 'react';
import { useNavigate } from 'react-router-dom';
import './Home.css';

function Home() {
  const navigate = useNavigate();

  return (
    <div className="home-container">
      <div className="home-content">
        {/* Hero Section */}
        <div className="hero-section animate-fade-in">
          <div className="hero-icon animate-pulse">
            <span>🌡️</span>
          </div>
          
          <h1 className="hero-title gradient-text">
            RestQHeat
          </h1>
          
          <p className="hero-subtitle">
            AI-Powered Heatwave Health Risk Predictor
          </p>
          
          <p className="hero-description">
            Stay safe during extreme heat conditions. Get personalized risk assessments 
            and safety recommendations based on your health profile and local weather.
          </p>

          {/* CTA Button */}
          <button
            onClick={() => navigate('/risk-form')}
            className="cta-button"
          >
            <span className="cta-button-text">
              Check My Heat Risk
              <svg className="cta-arrow" width="20" height="20" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
              </svg>
            </span>
          </button>
        </div>

        {/* Features Section */}
        <div className="features-grid">
          <div className="feature-card">
            <div className="feature-icon red">
              <span>🤖</span>
            </div>
            <h3 className="feature-title">AI-Powered Analysis</h3>
            <p className="feature-description">
              Advanced machine learning model analyzes multiple health and environmental factors
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon orange">
              <span>🌤️</span>
            </div>
            <h3 className="feature-title">Real-Time Weather</h3>
            <p className="feature-description">
              Get current temperature and weather conditions for your location
            </p>
          </div>

          <div className="feature-card">
            <div className="feature-icon yellow">
              <span>💡</span>
            </div>
            <h3 className="feature-title">Personalized Advice</h3>
            <p className="feature-description">
              Receive customized safety recommendations based on your risk profile
            </p>
          </div>
        </div>

        {/* Stats Section */}
        <div className="stats-section card">
          <h2 className="stats-title">Why Heat Risk Matters</h2>
          <div className="stats-grid">
            <div className="stat-item">
              <div className="stat-number red-text">12,000+</div>
              <div className="stat-label">Heat-related deaths annually</div>
            </div>
            <div className="stat-item">
              <div className="stat-number orange-text">65,000+</div>
              <div className="stat-label">Emergency room visits yearly</div>
            </div>
            <div className="stat-item">
              <div className="stat-number yellow-text">2x</div>
              <div className="stat-label">Higher risk for elderly individuals</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Home;