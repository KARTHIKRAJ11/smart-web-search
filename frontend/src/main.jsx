/**
 * Main Entry Point for React Application
 *
 * WHY: This file bootstraps the entire React app
 * HOW:
 *   1. Imports React and ReactDOM libraries
 *   2. Imports our main App component
 *   3. Renders the App into the HTML element with id="root"
 */

import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App.jsx";
import "./index.css";

// Find the root element in index.html and render our App component into it
// StrictMode helps catch potential problems during development
ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
