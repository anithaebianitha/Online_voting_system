import React, { useEffect, useState } from "react";
import { getCandidates, castVote } from "../api";

function VotePage({ token }) {
  const [candidates, setCandidates] = useState([]);
  const [message, setMessage] = useState("");

  useEffect(() => {
    const loadCandidates = async () => {
      try {
        const response = await getCandidates();
        setCandidates(response.data);
      } catch (error) {
        setMessage("Failed to load candidates");
      }
    };
    loadCandidates();
  }, []);

  const handleVote = async (candidateId) => {
    if (!token) {
      setMessage("Please login first to vote");
      return;
    }

    try {
      const response = await castVote(candidateId, token);
      setMessage(response.data.message);
    } catch (error) {
      setMessage(error.response?.data?.detail || "Vote failed");
    }
  };

  return (
    <div className="page-container">
      <h2>Vote for Your Candidate</h2>
      {message && <p className="message">{message}</p>}
      <div className="card-grid">
        {candidates.map((candidate) => (
          <div className="candidate-card" key={candidate.id}>
            <h3>{candidate.name}</h3>
            <p>{candidate.party}</p>
            <button onClick={() => handleVote(candidate.id)}>Vote</button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default VotePage;
