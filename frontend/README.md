# Frontend Setup and Installation Guide

## What This Frontend Does

This React single-page application (SPA) provides a modern, professional dashboard interface for Smart Web Search. It:

1. **Two-column layout** for optimal space usage:
   - **Left column (450px, sticky)**: Search form always visible
   - **Right column (flexible, scrollable)**: Results area

2. **Displays an enhanced form** for users to input:
   - Website URL to search
   - Search query (what to look for)
   - Form stays visible while scrolling results

3. **Communicates with backend** via Axios API calls

4. **Shows results** in beautiful, responsive cards with:
   - Top 10 most relevant content chunks
   - **Match percentage badges** (0-100%, green)
   - **Bold, smart summaries** (1-2 sentences)
   - Full chunk text
   - **Collapsible HTML viewer** (inline expansion)
   - Original HTML snippets per result

5. **Handles edge cases**:
   - Loading states with spinner while searching
   - Error messages if something goes wrong
   - Input validation
   - Responsive mobile design

## Technology Stack

### React
- **What**: JavaScript library for building user interfaces
- **Why**: Makes creating interactive UIs simple
- **How**: Uses components (reusable UI pieces) and state management

### Vite
- **What**: Modern frontend build tool
- **Why**: Much faster than traditional tools like Webpack
- **How**: Uses native ES modules for instant hot reload

### Axios
- **What**: HTTP client for making API requests
- **Why**: Easier than fetch API, better error handling
- **How**: Sends POST requests to backend with URL and query

## Installation Steps

### Prerequisites
- Node.js installed (download from https://nodejs.org/)
- npm (comes with Node.js)

### Steps

1. **Navigate to frontend folder**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

This installs:
- React and React-DOM
- Vite (build tool)
- Axios (for API calls)

3. **Run development server**
```bash
npm run dev
```

Frontend will start on `http://localhost:3000`

4. **Build for production** (optional)
```bash
npm run build
```

Creates optimized production build in `dist/` folder

## File Structure Explanation

```
frontend/
├── index.html          # Main HTML file (entry point)
├── package.json        # Dependencies and scripts
├── vite.config.js      # Vite configuration
└── src/
    ├── main.jsx        # React app entry point
    ├── App.jsx         # Main component (our entire UI)
    ├── App.css         # Component-specific styles
    └── index.css       # Global styles
```

## How the Frontend Works (Detailed)

### 1. Component Structure (`App.jsx`)

The App component manages the entire UI. It uses **React Hooks**:

#### **useState Hook**
```javascript
const [url, setUrl] = useState('')
```
- **What**: Creates a state variable
- **Why**: React re-renders when state changes
- **How**: `url` stores current value, `setUrl()` updates it

We have state for:
- `url`: Website URL from user
- `query`: Search query from user
- `results`: Search results from backend (with match %, HTML snippets)
- `loading`: Whether we're waiting for backend
- `error`: Error message if something fails
- `totalChunks`: How many chunks were created
- `expandedIndex`: Which result's HTML is currently expanded (null if none)

#### **Event Handlers**
```javascript
onChange={(e) => setUrl(e.target.value)}
```
- **What**: Functions that run when user interacts
- **Why**: Updates state when user types
- **How**: `e.target.value` gets the input's current value

### 2. Form Submission Flow

When user clicks "Search":

1. **Prevent default** (`e.preventDefault()`)
   - Stops page from refreshing
   
2. **Validate inputs**
   - Check if URL and query are provided
   - Validate URL format using `new URL()`
   
3. **Set loading state**
   - Shows spinner to user
   - Disables form inputs
   
4. **Make API call**
   ```javascript
   axios.post('http://localhost:5000/api/search', {
     url: url,
     query: query
   })
   ```
   - Sends data to backend
   - Waits for response
   
5. **Update state with results**
   - Stores matches in `results` state
   - React automatically re-renders to show results
   
6. **Handle errors** (if any)
   - Catches network errors or backend errors
   - Shows user-friendly error message

### 3. Conditional Rendering

Shows different UI based on state:

```javascript
{loading && <LoadingSpinner />}
{error && <ErrorMessage />}
{results.length > 0 && <Results />}
```

- **What**: Only render if condition is true
- **Why**: Show relevant content based on app state
- **How**: Uses `&&` operator and ternary expressions

### 4. Styling Approach

Uses plain CSS with modern features:

- **Two-column Layout**: Professional dashboard design
  ```css
  .layout-container { display: flex; gap: 2rem; }
  .left-column { flex: 0 0 450px; position: sticky; top: 2rem; }
  .right-column { flex: 1; min-width: 0; }
  ```
  - Left column stays visible (sticky)
  - Right column scrolls independently
  
- **Flexbox**: For alignment and spacing
  
- **Transitions**: Smooth animations on hover
  
- **Gradients**: Beautiful backgrounds
  
- **Media Queries**: Responsive design for mobile (stacks vertically)
  
- **Custom Properties**: Consistent spacing and colors

### 5. Results Display

Each result is shown in a card with:
- **Number**: Position in results (1-10)
- **Match Percentage Badge**: Green label showing 0-100% similarity
- **Bold Summary**: Smart 1-2 sentence extraction (up to 220 chars)
- **Full Chunk Text**: Complete content of the matching chunk
- **Collapsible HTML Button**: "View HTML" toggle with arrow icon
- **HTML Snippet**: Original HTML context (when expanded, max-height 300px)
- **Read More**: Button to see full content

## Key React Concepts Used

### 1. **Components**
Reusable pieces of UI. Our entire app is one component (App), but in larger apps you'd have many.

### 2. **State Management**
Data that changes over time. When state updates, React re-renders the UI automatically.

### 3. **Props**
Data passed to components (we don't use props here since we have one component).

### 4. **Event Handling**
Responding to user actions (clicks, typing, etc.).

### 5. **Conditional Rendering**
Showing different UI based on state.

### 6. **Lists & Keys**
Rendering arrays of data (our results):
```javascript
results.map((result, index) => <Card key={index} />)
```

## How Frontend & Backend Connect

1. **Frontend runs on**: `http://localhost:3000`
2. **Backend runs on**: `http://localhost:5000`

3. **API Call**:
   ```javascript
   axios.post('http://localhost:5000/api/search', data)
   ```

4. **CORS enabled on backend** allows cross-origin requests

5. **Data flow**:
   ```
   User Input → React State → Axios POST → Flask Backend
   ↓
   Backend Processing (fetch, parse, search)
   ↓
   JSON Response → React State Update → UI Re-render
   ```

## Troubleshooting

### Port Already in Use
Change port in `vite.config.js`:
```javascript
server: { port: 3001 }
```

### Can't Connect to Backend
- Make sure backend is running on port 5000
- Check CORS is enabled in Flask
- Verify URL in axios call

### Module Not Found Errors
```bash
npm install
```

### White Screen / No Display
- Check browser console for errors
- Make sure all files are saved
- Try clearing cache and hard reload (Ctrl+Shift+R)

## Development Tips

### Hot Reload
Vite automatically reloads when you save files - no need to refresh!

### React DevTools
Install React DevTools browser extension to inspect components and state.

### Console Logging
Add `console.log()` to debug:
```javascript
console.log('Results:', results)
```

### Error Boundaries
For production, add error boundaries to catch React errors gracefully.

## Next Steps / Enhancements

- Add pagination for more than 10 results
- Show snippet highlights matching the query
- Add filters (date, relevance threshold)
- Save search history
- Dark mode toggle
- Export results to CSV/PDF
