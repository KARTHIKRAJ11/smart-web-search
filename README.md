# Smart Web Search Application - Complete Guide

## 📋 Project Overview

This is a **Single-Page Application (SPA)** that allows users to search through website content using **semantic AI-powered search**. Instead of simple keyword matching, it understands the meaning of your query and finds the most relevant content with an intuitive side-by-side interface.

### What Makes It Special?

**Traditional Search**: Looks for exact keyword matches
- Query: "automobile" → Finds only pages with word "automobile"

**Our Semantic Search**: Understands meaning
- Query: "automobile" → Finds pages about "cars", "vehicles", "transportation", etc.

**Modern UI**: Side-by-side layout
- Search form on the left (sticky, always visible)
- Results on the right (scrollable, space-efficient)
- Collapsible HTML snippets for each result

---

## 🎯 Objective Fulfilled

As per requirements, this application:

✅ **Frontend**: React.js SPA with:
- Clean two-column layout (form left, results right)
- URL input field
- Search query input field
- Submit button with gradient styling
- Results displayed as expandable cards
- Match percentage badges (0-100%)
- Collapsible HTML snippet viewer per result
- Responsive design for mobile devices

✅ **Backend**: Flask Python framework with:
- HTML content fetching
- BeautifulSoup parsing (removes scripts/styles only)
- NLTK-based tokenization into 150-token chunks
- Fallback chunking for better content coverage
- Semantic search with sentence-transformers
- Returns top 10 results with similarity scores (0-100%)
- Individual HTML snippets for each result

✅ **Vector Database**: ChromaDB integration for:
- Indexing text chunks as embeddings (768-dimensional)
- Semantic search with cosine similarity
- Relevance-based ranking
- Fast retrieval of top matches

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Enters URL + Query
                     ↓
┌─────────────────────────────────────────────────────────────┐
│              REACT FRONTEND (Port 3000)                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  LEFT COLUMN (Sticky)      │  RIGHT COLUMN          │  │
│  │  • Input form (URL)        │  • Search Results     │  │
│  │  • Search Query field      │  • Match % badges     │  │
│  │  • Submit button           │  • Expandable cards   │  │
│  │  • Error display           │  • HTML snippets      │  │
│  │  (Always visible)          │  (Scrollable)         │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ POST /api/search
                     │ { url, query }
                     ↓
┌─────────────────────────────────────────────────────────────┐
│              FLASK BACKEND (Port 5000)                      │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Step 1: Fetch HTML (requests library)              │  │
│  │  Step 2: Clean HTML (BeautifulSoup - keeps more)    │  │
│  │  Step 3: Smart Tokenize & Chunk (NLTK - 150 tokens) │  │
│  │  Step 4: Fallback chunking if needed (800 chars)    │  │
│  │  Step 5: Create Embeddings (Sentence Transformers)  │  │
│  │  Step 6: Index in ChromaDB                          │  │
│  │  Step 7: Semantic Search                            │  │
│  │  Step 8: Extract HTML snippets per result           │  │
│  │  Step 9: Return Top 10 with similarity %            │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Stores & Searches
                     ↓
┌─────────────────────────────────────────────────────────────┐
│              CHROMADB (Vector Database)                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  • Stores text embeddings (768-dim vectors)         │  │
│  │  • Performs cosine similarity search                │  │
│  │  • Returns similarity scores (0-100%)               │  │
│  │  • Fast chunk retrieval                             │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Complete Setup Guide

### Prerequisites

Before starting, install:

1. **Python 3.8+**
   - Download: https://www.python.org/downloads/
   - ✅ Check "Add Python to PATH" during installation

2. **Node.js 16+** (includes npm)
   - Download: https://nodejs.org/
   - Verify: Open PowerShell and run:
     ```powershell
     node --version
     npm --version
     ```

### Step-by-Step Installation

#### Phase 1: Backend Setup

1. **Open PowerShell** and navigate to project directory:
   ```powershell
   cd "Asyc Asessment"
   ```

2. **Navigate to backend folder**:
   ```powershell
   cd backend
   ```

3. **Create virtual environment** (recommended):
   ```powershell
   python -m venv venv
   ```

4. **Activate virtual environment**:
   ```powershell
   .\venv\Scripts\Activate
   ```
   You should see `(venv)` at the start of your prompt.

5. **Install Python dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
   
   This installs:
   - Flask (web framework)
   - BeautifulSoup4 (HTML parser)
   - ChromaDB (vector database)
   - Sentence Transformers (AI embeddings)
   - And other required libraries
   
   ⏱️ **Note**: First install may take 5-10 minutes (downloads AI models)

6. **Start the backend server**:
   ```powershell
   python app.py
   ```
   
   ✅ Success message: `Starting Flask server on http://localhost:5000`

#### Phase 2: Frontend Setup

1. **Open a NEW PowerShell window** (keep backend running)

2. **Navigate to frontend folder**:
   ```powershell
   cd "Asyc Asessment\frontend"
   ```

3. **Install Node dependencies**:
   ```powershell
   npm install
   ```
   
   This installs:
   - React (UI library)
   - Vite (build tool)
   - Axios (HTTP client)
   
   ⏱️ **Note**: Should take 1-2 minutes

4. **Start the development server**:
   ```powershell
   npm run dev
   ```
   
   ✅ Success message: `Local: http://localhost:3000`

5. **Open your browser**:
   - Navigate to: http://localhost:3000
   - You should see the Web Content Search interface!

---

## 📖 How to Use the Application

### Basic Usage

1. **Enter a Website URL**
   - Example: `https://en.wikipedia.org/wiki/Artificial_intelligence`
   - Must be a valid HTTP/HTTPS URL
   - Works best with static HTML sites (no JavaScript rendering)

2. **Enter Your Search Query**
   - Example: `machine learning applications`
   - Can be a word, phrase, or question
   - Uses semantic understanding (finds related concepts)

3. **Click "Search"**
   - Loading spinner appears
   - Backend fetches and processes content
   - Usually takes 3-10 seconds

4. **View Results**
   - **Left Column**: Search form stays visible (sticky positioning)
   - **Right Column**: Top 10 most relevant results displayed
   - Each card shows:
     - Bold summary (1-2 sentences)
     - Green match percentage badge (0-100%)
     - Expandable "View HTML" button
     - Full chunk text
     - Source HTML snippet (when expanded)

### Example Queries

| URL | Query | What It Finds |
|-----|-------|---------------|
| Wikipedia article on Python | "data science libraries" | Sections about NumPy, Pandas, etc. |
| News article | "economic impact" | Paragraphs discussing economy |
| Documentation page | "how to install" | Installation instructions |

---

## 🔍 Technical Deep Dive

### How Each Component Works

#### 1. **HTML Fetching** (`fetch_html`)

**Problem**: Need to get webpage content

**Solution**:
```python
response = requests.get(url, headers={'User-Agent': '...'})
```

**Why User-Agent?**
- Some websites block requests without User-Agent header
- Makes our request look like a normal browser

**What Could Go Wrong?**
- Website is down → Error handled
- Invalid URL → Validation catches it
- Website blocks bots → Shows error to user

#### 2. **HTML Cleaning** (`clean_html`)

**Problem**: HTML has lots of noise (tags, scripts, styles)

**Solution**:
```python
soup = BeautifulSoup(html, 'html.parser')
soup(['script', 'style']).decompose()  # Remove
text = soup.get_text()
```

**What Gets Removed?**
- `<script>` tags (JavaScript code)
- `<style>` tags (CSS styling)
- `<meta>` tags (metadata)
- HTML tags themselves

**What Stays?**
- Visible text content
- Headings, paragraphs, lists
- Links text (not URLs)

#### 3. **Tokenization & Chunking** (`chunk_text`)

**Problem**: Long text needs to be split for effective search

**What's a Token?**
- Think of it as a "word piece"
- "running" might be 1 token, "extraordinary" might be 2
- Roughly: 1 token ≈ 0.75 words
- 150 tokens ≈ 112 words ≈ 1-2 short paragraphs

**Tokenization Method**:
- Uses **NLTK** `word_tokenize` (Python 3.13 compatible)
- Fallback to simple `split()` if NLTK data unavailable
- More accurate than basic splitting

**Chunking Strategy**:
1. Split by sentences using improved regex: `(?<=[.!?])\s+`
2. Filter sentences: >10 characters
3. Group sentences into chunks
4. Keep each chunk ≤ 150 tokens
5. **Fallback chunking**: If <3 chunks from >500 chars, split by 800-char blocks

**Why 150 tokens?**
- **More granular**: Finds specific relevant sections
- **Better matches**: Smaller chunks = more precise results
- **More chunks**: 15-30+ chunks from typical pages (vs 2-4 with 500 tokens)
- **Optimal for embeddings**: Maintains context while being specific

#### 4. **Embeddings** (Sentence Transformers)

**What Are Embeddings?**

Think of embeddings as **GPS coordinates for meaning**:
- Each piece of text → 768 numbers (vector)
- Similar meanings → Similar numbers
- Different meanings → Different numbers

**Example**:
```
"The car is fast" → [0.23, -0.45, 0.67, ..., 0.12]
"The automobile is quick" → [0.21, -0.43, 0.69, ..., 0.14]
"Pizza is delicious" → [0.89, 0.12, -0.34, ..., -0.56]
```

Notice: First two are similar (both about fast vehicles)

**Model Used**: `all-MiniLM-L6-v2`
- **Size**: 80MB (relatively small)
- **Speed**: Very fast
- **Quality**: Good for most use cases
- **Dimensions**: 768 (each text → 768 numbers)

#### 5. **ChromaDB** (Vector Database)

**What It Does**:
- Stores text chunks + their embeddings
- Performs fast similarity search
- Uses cosine similarity (angle between vectors)

**How It Works**:
1. **Indexing**:
   ```python
   collection.add(
       documents=chunks,
       ids=["chunk_0", "chunk_1", ...],
   )
   ```
   ChromaDB automatically creates embeddings

2. **Searching**:
   ```python
   results = collection.query(
       query_texts=["your query"],
       n_results=10
   )
   ```
   Finds 10 most similar chunks

**Why ChromaDB vs Others?**

| Database | Pros | Cons |
|----------|------|------|
| **ChromaDB** | ✅ Simple setup<br>✅ No server needed<br>✅ Perfect for small projects | ❌ Not for massive scale |
| **Pinecone** | ✅ Managed cloud service | ❌ Requires account/API key |
| **Milvus** | ✅ Highly scalable | ❌ Complex setup |
| **Weaviate** | ✅ Feature-rich | ❌ Heavier installation |

For this project, ChromaDB is perfect!

#### 6. **Semantic Search & Similarity Calculation**

**Search Flow**:
```
User Query: "machine learning"
     ↓
Convert to Embedding: [0.34, -0.12, 0.56, ...]
     ↓
Compare to All Chunks (ChromaDB cosine distance):
  - Chunk 1: Distance = 0.82 → Similarity = 59%
  - Chunk 2: Distance = 0.15 → Similarity = 92% ← Best match!
  - Chunk 3: Distance = 1.23 → Similarity = 38%
  - ...
     ↓
Sort by Similarity (Descending)
     ↓
Return Top 10 with match percentages
```

**Similarity Formula**:
```python
# ChromaDB returns distance (lower = more similar)
# Convert to percentage (0-100%, higher = more similar)
similarity = max(0, min(100, (1 - distance / 2) * 100))
```

**Why This Formula?**
- ChromaDB cosine distance typically ranges 0-2
- Formula ensures 0-100% output range
- Distance 0 → 100% match (identical)
- Distance 1 → 50% match (somewhat similar)
- Distance 2+ → 0% match (very different)

#### 7. **HTML Snippet Extraction** (`find_html_for_chunk`)

**New Feature**: Each result includes its source HTML!

**How It Works**:
1. Parse original HTML with BeautifulSoup
2. For each matching chunk text:
   - Search through all HTML elements (p, div, span, li, h1-h6)
   - Find element containing the chunk text
   - Extract that specific element's HTML
3. Return snippet with each result

**Why Useful?**
- See the original formatting context
- Understand where content appeared on page
- Debug why certain content matched

#### 8. **React State Management**

**What's State?**
- Data that can change over time
- When state changes, UI updates automatically

**Our States**:
```javascript
const [url, setUrl] = useState('')          // User's input URL
const [query, setQuery] = useState('')      // User's search query
const [results, setResults] = useState([])  // Search results
const [loading, setLoading] = useState(false) // Is searching?
const [error, setError] = useState('')      // Error message
const [expandedIndex, setExpandedIndex] = useState(null) // Expanded HTML card
```

**State Flow**:
```
User types URL → setUrl(value) → url state updates → Input shows new value
User clicks Search → setLoading(true) → Spinner appears
Backend responds → setResults(data) → Cards appear with match %
User clicks "View HTML" → setExpandedIndex(i) → HTML snippet expands inline
```

---

## 🎓 Learning Points (Beginner-Friendly)

### Concept 1: API Communication

**Frontend → Backend** communication:

```javascript
// Frontend sends request
axios.post('http://localhost:5000/api/search', {
  url: 'https://example.com',
  query: 'search term'
})

// Backend receives and processes
@app.route('/api/search', methods=['POST'])
def search():
    data = request.json  # Gets the data sent from frontend
    url = data['url']
    query = data['query']
    # ... process ...
    return jsonify({'matches': results})  # Sends back results

// Frontend receives response
.then(response => {
  setResults(response.data.matches)
})
```

### Concept 2: Asynchronous Operations

**Why `async/await`?**

Fetching from websites takes time. We don't want to freeze the UI!

```javascript
// ❌ Bad: Blocks everything
const data = fetch(url)  // Wait here... UI freezes!
showData(data)

// ✅ Good: Doesn't block
const data = await fetch(url)  // UI still responsive
showData(data)
```

### Concept 3: Component Re-rendering

React re-renders when state changes:

```javascript
// Initial render
results = []  → Shows "No results"

// User searches
setResults([...data])  → React detects change → Re-renders → Shows results!
```

### Concept 4: Semantic vs Keyword Search

**Keyword Search** (Traditional):
- Looks for exact words
- Query: "fast car" → Finds: "fast car"
- Misses: "quick automobile", "speedy vehicle"

**Semantic Search** (Our App):
- Understands meaning via embeddings
- Query: "fast car" → Finds: "quick automobile", "speedy vehicle", "rapid transportation"
- Much more powerful!

---

## 🐛 Troubleshooting Guide

### Backend Issues

#### "Port 5000 already in use"

**Solution 1**: Kill the process using port 5000
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Solution 2**: Change port in `app.py`:
```python
app.run(debug=True, port=5001)
```

#### "Import errors" even after installing requirements

**Solution**:
1. Make sure virtual environment is activated
2. Reinstall:
   ```powershell
   pip install --force-reinstall -r requirements.txt
   ```

#### "ChromaDB errors"

**Solution**:
1. Delete `chroma` folder if it exists
2. Restart backend server

### Frontend Issues

#### "Cannot connect to backend"

**Checklist**:
- ✅ Backend is running on port 5000?
- ✅ URL in axios call is correct?
- ✅ No firewall blocking?

#### "Module not found" errors

**Solution**:
```powershell
rm -r node_modules
rm package-lock.json
npm install
```

### Search Issues

#### "No results found"

**Possible causes**:
1. Website blocks bots → Try different URL
2. Website uses JavaScript rendering → Won't work (static HTML only)
3. Query too specific → Try broader terms
4. Website is down → Check in browser first

#### "Results not relevant"

**Tips**:
- Use more specific queries
- Try different phrasings
- Some websites have more structured content than others

---

## 📊 Performance Considerations

### Backend Performance

| Operation | Time | Notes |
|-----------|------|-------|
| Fetch HTML | 0.5-2s | Depends on website speed |
| Parse & Clean | 0.1-0.3s | Fast with BeautifulSoup |
| Chunking | 0.1-0.5s | Depends on content size |
| Create Embeddings | 1-3s | Main bottleneck |
| Index in ChromaDB | 0.1-0.5s | Very fast |
| Search | 0.05-0.1s | Extremely fast |

**Total**: Usually 3-10 seconds per search

### Optimization Ideas

1. **Cache embeddings**: Don't recreate for same URL
2. **Background processing**: Use task queue (Celery)
3. **Faster models**: Use smaller embedding models
4. **GPU acceleration**: For large-scale deployments

---

## 🔒 Security Considerations

### Current Limitations

⚠️ **This is a development/demo app**. For production:

1. **Input Validation**: Add URL whitelisting
2. **Rate Limiting**: Prevent abuse
3. **HTTPS Only**: Don't allow HTTP URLs
4. **Error Messages**: Don't expose internal details
5. **Authentication**: Add user accounts
6. **CORS**: Restrict to specific origins

---

## 🎯 Testing the Application

### Test Cases

1. **Basic Search**:
   - URL: `https://en.wikipedia.org/wiki/Python_(programming_language)`
   - Query: `web development`
   - Expected: Results about Flask, Django, web frameworks

2. **Semantic Understanding**:
   - URL: `https://en.wikipedia.org/wiki/Car`
   - Query: `transportation methods`
   - Expected: Results about vehicles, travel (not just exact "transportation")

3. **Error Handling**:
   - URL: `invalid-url`
   - Expected: Error message about invalid URL

4. **Long Content**:
   - URL: Any long article (e.g., Wikipedia page)
   - Expected: 15-30+ chunks, all ≤ 150 tokens

5. **Match Percentages**:
   - URL: Any Wikipedia article
   - Query: Related topic
   - Expected: Match percentages between 60-95% for good results

---

## 📚 Further Learning

### To Understand Better

1. **Vector Embeddings**:
   - https://www.pinecone.io/learn/vector-embeddings/
   
2. **Semantic Search**:
   - https://www.sbert.net/examples/applications/semantic-search/README.html

3. **React Hooks**:
   - https://react.dev/reference/react/hooks

4. **Flask APIs**:
   - https://flask.palletsprojects.com/

### Next Steps to Enhance

1. Add user authentication
2. Save search history
3. Support JavaScript-rendered sites (Selenium)
4. Add filters (date, content type)
5. Export results to PDF
6. Dark mode
7. Multi-language support
8. Advanced analytics dashboard

---

## 📄 License & Credits

### Technologies Used

- **Backend**: Python, Flask, BeautifulSoup, ChromaDB
- **Frontend**: React, Vite, Axios
- **AI**: Sentence Transformers (Hugging Face)
- **Database**: ChromaDB

### Created For

Async Assessment - Web Content Search Application

---

## 🤝 Support

For questions or issues:

1. Check the troubleshooting section above
2. Review backend/README.md and frontend/README.md
3. Check browser console for frontend errors
4. Check terminal output for backend errors

---


