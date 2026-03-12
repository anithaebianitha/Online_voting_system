import React from "react";
import { Link } from "react-router-dom";

function Dashboard() {
  return (
    <div className="page-container">
      <h2>Welcome to the Simple Online Voting System</h2>
      <p>Cast your vote for your preferred candidate. You can vote only once.</p>
      <Link to="/vote" className="primary-link">
        Go to Vote Page
      </Link>
    </div>
  );
}

export default Dashboard;
