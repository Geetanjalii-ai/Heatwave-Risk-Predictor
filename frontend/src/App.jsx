// frontend/src/App.jsx
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import RiskForm from './pages/RiskForm';
import Result from './pages/Result';
import './index.css';

function App() {
  return (
    <Router>
      <div className="app">
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/risk-form" element={<RiskForm />} />
          <Route path="/result" element={<Result />} />
          <Route path="/about" element={<About />} />
        </Routes>
      </div>
    </Router>
  );
}

//About Page Component
// function About() {
//   return (
//     <div className="about-container">
//       <div className="about-content card">
//         <h1 className="about-title">About RestQHeat</h1>
//         <div className="about-text">
//           <p className="about-intro">
//             RestQHeat is an AI-powered heatwave health risk prediction system designed to help individuals
//             assess their vulnerability to heat-related health issues.
//           </p>
//           <p>
//             Our machine learning model analyzes multiple factors including age, location, health conditions,
//             and occupation to provide personalized risk assessments and safety recommendations.
//           </p>
//           <h2 className="about-section-title">How It Works</h2>
//           <ul className="about-list">
//             <li>Enter your personal information and health details</li>
//             <li>Our AI model processes your data along with real-time weather information</li>
//             <li>Receive a personalized risk score and tailored safety advice</li>
//             <li>Stay informed about current temperature conditions in your area</li>
//           </ul>
//           <h2 className="about-section-title">Technology</h2>
//           <p>
//             Built with React, Python Flask, and powered by a Random Forest machine learning model
//             trained on heat-health correlation data.
//           </p>
//         </div>
//       </div>
//     </div>
//   );
//}

export default App;