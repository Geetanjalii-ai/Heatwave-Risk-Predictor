import React, { useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import './Result.css';

function Result() {
  const location = useLocation();
  const navigate = useNavigate();
  const { userData, prediction } = location.state || {};

  useEffect(() => {
    if (!userData || !prediction) {
      navigate('/risk-form');
    }
  }, [userData, prediction, navigate]);

  if (!userData || !prediction) {
    return null;
  }

  const getRiskLevel = () => {
    const riskScore = prediction.risk_score || 0;
    
    if (riskScore >= 0.7) {
      return {
        level: 'High Risk',
        color: 'red',
        icon: '⚠️',
        description: 'Immediate precautions recommended'
      };
    } else if (riskScore >= 0.4) {
      return {
        level: 'Moderate Risk',
        color: 'orange',
        icon: '⚡',
        description: 'Take preventive measures'
      };
    } else {
      return {
        level: 'Low Risk',
        color: 'green',
        icon: '✓',
        description: 'Continue normal activities with basic precautions'
      };
    }
  };

  const riskInfo = getRiskLevel();

  return (
    <div className="result-container">
      <div className="result-content">
        {/* Header */}
        <div className="result-header">
          <h1 className="result-title">Your Heat Risk Assessment</h1>
          <p className="result-subtitle">Based on your profile and current weather conditions</p>
        </div>

        {/* Risk Level Card */}
        <div className={`risk-card risk-${riskInfo.color}`}>
          <div className="risk-icon">{riskInfo.icon}</div>
          <h2 className={`risk-level risk-level-${riskInfo.color}`}>{riskInfo.level}</h2>
          <p className="risk-description">{riskInfo.description}</p>
          
          {/* Risk Score Bar */}
          <div className="risk-score-container">
            <div className="risk-score-header">
              <span>Risk Score</span>
              <span className="risk-score-value">{(prediction.risk_score * 100).toFixed(0)}%</span>
            </div>
            <div className="risk-score-bar">
              <div 
                className={`risk-score-fill risk-fill-${riskInfo.color}`}
                style={{ width: `${(prediction.risk_score * 100).toFixed(0)}%` }}
              ></div>
            </div>
          </div>
        </div>

        {/* User Info & Weather */}
        <div className="info-grid">
          {/* User Information */}
          <div className="info-card">
            <h3 className="info-card-title">
              <span className="info-icon">👤</span>
              Your Profile
            </h3>
            <div className="info-list">
              <div className="info-row">
                <span className="info-label">Name:</span>
                <span className="info-value">{userData.name}</span>
              </div>
              <div className="info-row">
                <span className="info-label">Age:</span>
                <span className="info-value">{userData.age} years</span>
              </div>
              <div className="info-row">
                <span className="info-label">Location:</span>
                <span className="info-value">{userData.city}</span>
              </div>
              <div className="info-row">
                <span className="info-label">Health:</span>
                <span className="info-value">
                  {userData.healthCondition === 'none' 
                    ? 'No conditions' 
                    : userData.healthCondition.split('_').map(word => 
                        word.charAt(0).toUpperCase() + word.slice(1)
                      ).join(' ')
                  }
                </span>
              </div>
              <div className="info-row">
                <span className="info-label">Work:</span>
                <span className="info-value">
                  {userData.occupation.split('_').map(word => 
                    word.charAt(0).toUpperCase() + word.slice(1)
                  ).join(' ')}
                </span>
              </div>
            </div>
          </div>

          {/* Weather Information */}
          <div className="weather-card">
            <h3 className="info-card-title">
              <span className="info-icon">🌤️</span>
              Current Weather
            </h3>
            <div className="weather-content">
              <div className="weather-temp">
                {prediction.temperature ? `${Math.round(prediction.temperature)}°C` : 'N/A'}
              </div>
              <p className="weather-description">
                {prediction.weather_description || 'Weather data unavailable'}
              </p>
              {prediction.humidity && (
                <div className="weather-details">
                  <div className="weather-detail">
                    <div className="weather-detail-label">Humidity</div>
                    <div className="weather-detail-value">{prediction.humidity}%</div>
                  </div>
                  {prediction.feels_like && (
                    <div className="weather-detail">
                      <div className="weather-detail-label">Feels Like</div>
                      <div className="weather-detail-value">{Math.round(prediction.feels_like)}°C</div>
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Safety Advice */}
        <div className="advice-card">
          <h3 className="advice-title">
            <span className="advice-icon">💡</span>
            Personalized Safety Advice
          </h3>
          <div className="advice-list">
            {prediction.advice && prediction.advice.length > 0 ? (
              prediction.advice.map((tip, index) => (
                <div key={index} className="advice-item">
                  <div className="advice-number">{index + 1}</div>
                  <p className="advice-text">{tip}</p>
                </div>
              ))
            ) : (
              <>
                <div className="advice-item-simple">
                  <span className="bullet">•</span>
                  <p>Stay hydrated by drinking plenty of water throughout the day</p>
                </div>
                <div className="advice-item-simple">
                  <span className="bullet">•</span>
                  <p>Avoid strenuous outdoor activities during peak heat hours (10 AM - 4 PM)</p>
                </div>
                <div className="advice-item-simple">
                  <span className="bullet">•</span>
                  <p>Wear light-colored, loose-fitting clothing</p>
                </div>
                <div className="advice-item-simple">
                  <span className="bullet">•</span>
                  <p>Check on elderly neighbors and those with chronic health conditions</p>
                </div>
                <div className="advice-item-simple">
                  <span className="bullet">•</span>
                  <p>Never leave children or pets in parked vehicles</p>
                </div>
              </>
            )}
          </div>
        </div>

        {/* Warning Signs */}
        <div className="warning-card">
          <h3 className="warning-title">
            <span className="warning-icon">🚨</span>
            Warning Signs of Heat-Related Illness
          </h3>
          <div className="warning-grid">
            <div className="warning-column">
              <h4 className="warning-subtitle">Heat Exhaustion:</h4>
              <ul className="warning-list">
                <li>• Heavy sweating</li>
                <li>• Weakness or fatigue</li>
                <li>• Dizziness or nausea</li>
                <li>• Rapid heartbeat</li>
              </ul>
            </div>
            <div className="warning-column">
              <h4 className="warning-subtitle">Heat Stroke (Emergency!):</h4>
              <ul className="warning-list">
                <li>• High body temperature (&gt;40°C)</li>
                <li>• Confusion or altered mental state</li>
                <li>• Hot, dry skin (no sweating)</li>
                <li>• Loss of consciousness</li>
              </ul>
            </div>
          </div>
          <p className="warning-emergency">
            ⚠️ If you experience severe symptoms, call emergency services immediately!
          </p>
        </div>

        {/* Action Buttons */}
        <div className="action-buttons">
          <button onClick={() => navigate('/risk-form')} className="action-button primary">
            Check Again
          </button>
          <button onClick={() => navigate('/')} className="action-button secondary">
            Back to Home
          </button>
        </div>

        {/* Disclaimer */}
        <div className="disclaimer">
          <p>
            This assessment is for informational purposes only and does not replace professional medical advice. 
            Consult a healthcare provider for personalized medical guidance.
          </p>
        </div>
      </div>
    </div>
  );
}

export default Result;