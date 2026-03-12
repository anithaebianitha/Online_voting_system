import React, { useEffect, useState } from "react";
import { getResults } from "../api";

function ResultsPage({ token }) {
  const [results, setResults] = useState([]);
  const [message, setMessage] = useState("");

  useEffect(() => {
    const loadResults = async () => {
      if (!token) {
        setMessage("Please login to see results");
        return;
      }

      try {
        const response = await getResults(token);
        setResults(response.data);
      } catch (error) {
        setMessage(error.response?.data?.detail || "Failed to load results");
      }
    };

    loadResults();
  }, [token]);

  return (
    <div className="page-container">
      <h2>Voting Results</h2>
      {message && <p className="message">{message}</p>}
      <div className="card-grid">
        {results.map((result) => (
          <div className="candidate-card" key={result.name}>
            <h3>{result.name}</h3>
            <p>{result.party}</p>
            <p>
              <strong>Votes:</strong> {result.vote_count}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ResultsPage;
