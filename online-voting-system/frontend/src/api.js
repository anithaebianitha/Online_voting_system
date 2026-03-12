// Centralized API helper functions for backend communication.

import axios from "axios";

const API_BASE_URL = "http://localhost:8000";

export const registerUser = (payload) => axios.post(`${API_BASE_URL}/register`, payload);

export const loginUser = (payload) => axios.post(`${API_BASE_URL}/login`, payload);

export const getCandidates = () => axios.get(`${API_BASE_URL}/candidates`);

export const castVote = (candidateId, token) =>
  axios.post(
    `${API_BASE_URL}/vote`,
    { candidate_id: candidateId },
    {
      headers: { Authorization: `Bearer ${token}` },
    }
  );

export const getResults = (token) =>
  axios.get(`${API_BASE_URL}/results`, {
    headers: { Authorization: `Bearer ${token}` },
  });
