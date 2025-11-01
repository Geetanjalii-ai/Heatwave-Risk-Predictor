import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import './RiskForm.css';

function RiskForm() {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    age: '',
    city: '',
    healthCondition: 'none',
    occupation: 'indoor'
  });

  const [errors, setErrors] = useState({});

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: ''
      }));
    }
  };

  const validateForm = () => {
    const newErrors = {};

    if (!formData.name.trim()) {
      newErrors.name = 'Name is required';
    }

    if (!formData.age) {
      newErrors.age = 'Age is required';
    } else if (formData.age < 1 || formData.age > 120) {
      newErrors.age = 'Please enter a valid age (1-120)';
    }

    if (!formData.city.trim()) {
      newErrors.city = 'City is required';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validateForm()) {
      return;
    }

    setLoading(true);

    try {
      const apiData = {
        name: formData.name,
        age: parseInt(formData.age),
        city: formData.city,
        health_condition: formData.healthCondition,
        occupation: formData.occupation
      };

      const response = await axios.post(
        'http://localhost:5000/predict',
        apiData,
        {
          headers: {
            'Content-Type': 'application/json'
          }
        }
      );

      navigate('/result', {
        state: {
          userData: formData,
          prediction: response.data
        }
      });
    } catch (error) {
      console.error('Error submitting form:', error);
      alert(
        error.response?.data?.error || 
        'Failed to connect to server. Please make sure the Flask backend is running on http://localhost:5000'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="form-container">
      <div className="form-wrapper">
        <div className="form-card">
          {/* Header */}
          <div className="form-header">
            <h1 className="form-title">Heat Risk Assessment</h1>
            <p className="form-subtitle">Fill in your details to get personalized risk analysis</p>
          </div>

          {/* Form */}
          <form onSubmit={handleSubmit} className="risk-form">
            {/* Name Field */}
            <div className="form-group">
              <label htmlFor="name" className="form-label">
                Full Name *
              </label>
              <input
                type="text"
                id="name"
                name="name"
                value={formData.name}
                onChange={handleChange}
                className={`form-input ${errors.name ? 'error' : ''}`}
                placeholder="Enter your full name"
              />
              {errors.name && (
                <p className="error-message">{errors.name}</p>
              )}
            </div>

            {/* Age Field */}
            <div className="form-group">
              <label htmlFor="age" className="form-label">
                Age *
              </label>
              <input
                type="number"
                id="age"
                name="age"
                value={formData.age}
                onChange={handleChange}
                className={`form-input ${errors.age ? 'error' : ''}`}
                placeholder="Enter your age"
                min="1"
                max="120"
              />
              {errors.age && (
                <p className="error-message">{errors.age}</p>
              )}
            </div>

            {/* City Field */}
            <div className="form-group">
              <label htmlFor="city" className="form-label">
                City *
              </label>
              <input
                type="text"
                id="city"
                name="city"
                value={formData.city}
                onChange={handleChange}
                className={`form-input ${errors.city ? 'error' : ''}`}
                placeholder="Enter your city"
              />
              {errors.city && (
                <p className="error-message">{errors.city}</p>
              )}
            </div>

            {/* Health Condition Field */}
            <div className="form-group">
              <label htmlFor="healthCondition" className="form-label">
                Health Condition
              </label>
              <select
                id="healthCondition"
                name="healthCondition"
                value={formData.healthCondition}
                onChange={handleChange}
                className="form-select"
              >
                <option value="none">No pre-existing conditions</option>
                <option value="heart_disease">Heart Disease</option>
                <option value="diabetes">Diabetes</option>
                <option value="respiratory">Respiratory Issues</option>
                <option value="kidney">Kidney Disease</option>
                <option value="multiple">Multiple Conditions</option>
              </select>
            </div>

            {/* Occupation Field */}
            <div className="form-group">
              <label htmlFor="occupation" className="form-label">
                Work Environment
              </label>
              <select
                id="occupation"
                name="occupation"
                value={formData.occupation}
                onChange={handleChange}
                className="form-select"
              >
                <option value="indoor">Indoor Work (Air-conditioned)</option>
                <option value="outdoor">Outdoor Work</option>
                <option value="construction">Construction/Heavy Labor</option>
                <option value="delivery">Delivery/Transportation</option>
                <option value="agriculture">Agriculture/Farming</option>
                <option value="retired">Retired/Not Working</option>
              </select>
            </div>

            {/* Submit Button */}
            <div className="form-submit">
              <button
                type="submit"
                disabled={loading}
                className={`submit-button ${loading ? 'loading' : ''}`}
              >
                {loading ? (
                  <span className="submit-loading">
                    <span className="spinner"></span>
                    Analyzing Your Risk...
                  </span>
                ) : (
                  'Get Risk Assessment'
                )}
              </button>
            </div>
          </form>

          {/* Info Box */}
          <div className="info-box">
            <div className="info-icon">
              <svg width="20" height="20" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="info-content">
              <p className="info-text">
                Your data is processed securely and used only for risk assessment. 
                We fetch real-time weather data for accurate predictions.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default RiskForm;