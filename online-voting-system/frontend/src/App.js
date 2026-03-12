import React, { useState } from "react";
import { BrowserRouter as Router, Navigate, Route, Routes } from "react-router-dom";

import Navbar from "./components/Navbar";
import Register from "./components/Register";
import Login from "./components/Login";
import Dashboard from "./components/Dashboard";
import VotePage from "./components/VotePage";
import ResultsPage from "./components/ResultsPage";
import "./styles.css";

function App() {
  // Store token in state for simple authentication handling.
  const [token, setToken] = useState(localStorage.getItem("token") || "");

  return (
    <Router>
      <Navbar token={token} setToken={setToken} />
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/register" element={<Register />} />
        <Route path="/login" element={<Login setToken={setToken} />} />
        <Route path="/vote" element={<VotePage token={token} />} />
        <Route path="/results" element={<ResultsPage token={token} />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Router>
  );
}

export default App;
