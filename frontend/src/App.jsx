/**
 * Main App Component
 *
 * This is the main React component that contains our entire application.
 *
 * WHAT IT DOES:
 * 1. Shows a form with URL and search query inputs
 * 2. Sends search request to backend when user submits
 * 3. Displays the top 10 matching results in cards
 * 4. Handles loading states and errors
 *
 * REACT CONCEPTS USED:
 * - useState: For managing component state (data that changes)
 * - Event handlers: For responding to user actions
 * - Conditional rendering: Show different things based on state
 */

import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  // STATE MANAGEMENT
  // Think of state as the "memory" of our component

  // Form inputs
  const [url, setUrl] = useState(""); // Stores the URL user enters
  const [query, setQuery] = useState(""); // Stores the search query

  // Results and UI state
  const [results, setResults] = useState([]); // Stores search results from backend
  const [loading, setLoading] = useState(false); // True when waiting for backend
  const [error, setError] = useState(""); // Stores error messages if something fails
  const [totalChunks, setTotalChunks] = useState(0); // Total chunks created from webpage
  const [expandedIndex, setExpandedIndex] = useState(null); // Track which result's HTML is expanded

  /**
   * Handles form submission
   *
   * WHY: We need to send user's URL and query to the backend
   * HOW:
   *   1. Prevents default form behavior (page refresh)
   *   2. Validates inputs
   *   3. Makes API call to backend
   *   4. Updates state with results or errors
   */
  const handleSubmit = async (e) => {
    e.preventDefault(); // Prevent page refresh on form submit

    // Reset previous state
    setError("");
    setResults([]);
    setTotalChunks(0);

    // Validate inputs
    if (!url || !query) {
      setError("Please enter both URL and search query");
      return;
    }

    // Validate URL format
    try {
      new URL(url); // This throws error if URL is invalid
    } catch {
      setError("Please enter a valid URL (e.g., https://example.com)");
      return;
    }

    setLoading(true); // Show loading indicator

    try {
      // Make POST request to backend API
      // WHY: Backend does the heavy lifting (fetch, parse, search)
      const response = await axios.post("http://localhost:5000/api/search", {
        url: url,
        query: query,
      });

      // Update state with results
      setResults(response.data.matches);
      setTotalChunks(response.data.total_chunks);
    } catch (err) {
      // Handle errors (network issues, backend errors, etc.)
      const errorMessage =
        err.response?.data?.error || err.message || "An error occurred";
      setError(errorMessage);
      console.error("Search error:", err);
    } finally {
      setLoading(false); // Hide loading indicator
    }
  };

  /**
   * Truncates text to a maximum length for display
   *
   * WHY: Some chunks might be very long, we want to show a preview
   * HOW: Cuts text at maxLength and adds "..." if truncated
   */
  const truncateText = (text, maxLength = 300) => {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + "...";
  };

  // RENDER THE UI
  // JSX (JavaScript XML) lets us write HTML-like code in JavaScript
  return (
    <div className="App">
      {/* Header */}
      <header className="App-header">
        <h1>Smart Web Search</h1>
        <p>AI-powered semantic search across any website</p>
      </header>

      {/* Main Content - Two Column Layout */}
      <main className="App-main">
        <div className="layout-container">
          {/* Left Column - Search Form */}
          <div className="left-column">
            <form onSubmit={handleSubmit} className="search-form">
              <div className="form-group">
                <label htmlFor="url">Website URL:</label>
                <input
                  type="text"
                  id="url"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  placeholder="https://example.com"
                  className="form-input"
                  disabled={loading}
                />
              </div>

              <div className="form-group">
                <label htmlFor="query">Search Query:</label>
                <input
                  type="text"
                  id="query"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="What are you looking for?"
                  className="form-input"
                  disabled={loading}
                />
              </div>

              <button
                type="submit"
                className="submit-button"
                disabled={loading}
              >
                {loading ? "Searching..." : "Search"}
              </button>
            </form>

            {/* Error Message */}
            {error && (
              <div className="error-message">
                <strong>Error:</strong> {error}
              </div>
            )}
          </div>

          {/* Right Column - Results */}
          <div className="right-column">
            {/* Loading Indicator */}
            {loading && (
              <div className="loading">
                <div className="spinner"></div>
                <p>Fetching and analyzing content...</p>
              </div>
            )}

            {/* Results Section - Only shown if we have results */}
            {results.length > 0 && !loading && (
              <div className="results-section">
                <h2>Search Results</h2>

                <div className="results-grid">
                  {results.map((result, index) => {
                    const isExpanded = expandedIndex === index;

                    // Create 1-2 line summary of the entire chunk
                    const cleanText = result.chunk.trim();

                    // Smart summarization function
                    const createSummary = (text) => {
                      // Remove extra whitespace and normalize
                      const normalized = text.replace(/\s+/g, " ").trim();

                      // Extract first 1-2 sentences (up to ~200 chars for 2 lines)
                      const sentences = normalized.split(/(?<=[.!?])\s+/);
                      let summary = "";

                      // Add sentences until we reach ~200 chars (roughly 2 lines)
                      for (
                        let i = 0;
                        i < sentences.length && summary.length < 200;
                        i++
                      ) {
                        const nextSentence = sentences[i].trim();
                        if (summary.length + nextSentence.length <= 220) {
                          summary += nextSentence + " ";
                        } else {
                          break;
                        }
                      }

                      // If we got nothing or very little, take first 200 chars
                      if (summary.length < 30) {
                        summary = normalized.substring(0, 220);
                        const lastSpace = summary.lastIndexOf(" ");
                        if (lastSpace > 100) {
                          summary = summary.substring(0, lastSpace);
                        }
                        summary += "...";
                      } else {
                        summary = summary.trim();
                        // Add ellipsis if there's more content
                        if (
                          summary.length < normalized.length - 10 &&
                          !summary.match(/[.!?]$/)
                        ) {
                          summary += "...";
                        }
                      }

                      return summary;
                    };

                    const displaySummary = createSummary(cleanText);

                    return (
                      <div key={index} className="result-card">
                        <div className="result-title">{displaySummary}</div>
                        <div className="result-meta">
                          <span className="result-path">Path: /content</span>
                          <span className="result-score">
                            {result.similarity.toFixed(0)}% match
                          </span>
                        </div>
                        <button
                          className="view-html-toggle"
                          onClick={() =>
                            setExpandedIndex(isExpanded ? null : index)
                          }
                        >
                          <span className="toggle-icon">
                            {isExpanded ? "▼" : "▶"}
                          </span>
                          View HTML
                        </button>
                        {isExpanded && (
                          <div className="html-container">
                            <pre className="html-code-inline">
                              <code>
                                {result.html_snippet ||
                                  "<p>No HTML available</p>"}
                              </code>
                            </pre>
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              </div>
            )}

            {/* No Results Message */}
            {!loading && results.length === 0 && !error && (
              <div className="empty-state">
                <p>Enter a URL and search query to get started!</p>
              </div>
            )}
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="App-footer">
        <p>Powered by Flask, React, and ChromaDB</p>
      </footer>
    </div>
  );
}

export default App;
