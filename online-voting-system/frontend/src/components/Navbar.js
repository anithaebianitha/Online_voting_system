import React from "react";
import { Link, useNavigate } from "react-router-dom";

function Navbar({ token, setToken }) {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("userName");
    setToken("");
    navigate("/login");
  };

  return (
    <nav className="navbar">
      <div className="nav-brand">Simple Online Voting</div>
      <div className="nav-links">
        <Link to="/">Home</Link>
        <Link to="/vote">Vote</Link>
        <Link to="/results">Results</Link>
        {token ? (
          <button className="link-button" onClick={handleLogout}>
            Logout
          </button>
        ) : (
          <Link to="/login">Login</Link>
        )}
      </div>
    </nav>
  );
}

export default Navbar;
