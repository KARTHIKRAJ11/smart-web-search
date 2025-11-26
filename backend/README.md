# Backend Setup and Installation Guide

## What This Backend Does

This Flask backend is the "brain" of our Smart Web Search application. It:
1. **Fetches** website content when you give it a URL
2. **Cleans** the HTML to get only readable text (removes scripts, styles)
3. **Chunks** the text into pieces (max 150 tokens each, optimized granularity)
4. **Indexes** chunks using AI embeddings (768-dimensional vectors)
5. **Searches** for relevant chunks using semantic similarity
6. **Calculates** match percentages (0-100% similarity scores)
7. **Extracts** HTML snippets for each matching result
8. **Returns** the top 10 most relevant results with metadata

## Installation Steps

### 1. Install Python (if not already installed)
- Download from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

### 2. Create a Virtual Environment (Recommended)
```bash
# Navigate to the backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- **Flask**: Web server framework
- **BeautifulSoup**: HTML parser
- **ChromaDB**: Vector database
- **Sentence Transformers**: AI model for embeddings (all-MiniLM-L6-v2)
- **NLTK**: Natural Language Toolkit for tokenization (Python 3.13 compatible)
- And other required libraries

### 4. Run the Server
```bash
python app.py
```

Server will start on `http://localhost:5000`

## API Endpoints

### POST /api/search
Searches website content for a query

**Request Body:**
```json
{
  "url": "https://example.com",
  "query": "search term"
}
```

**Response:**
```json
{
  "success": true,
  "matches": [
    {
      "chunk": "text content here...",
      "similarity": 92,
      "distance": 0.15,
      "html_snippet": "<p>Original HTML context...</p>",
      "index": 0
    }
  ],
  "total_chunks": 25
}
```

### GET /api/health
Check if server is running

**Response:**
```json
{
  "status": "healthy"
}
```

## How It Works (Detailed Explanation)

### 1. HTML Fetching (`fetch_html`)
- Uses `requests.get()` to download webpage
- Includes headers to avoid being blocked
- Returns raw HTML content

### 2. HTML Cleaning (`clean_html`)
- Parses HTML with BeautifulSoup
- Removes `<script>`, `<style>`, `<meta>` tags
- Extracts only visible text
- Cleans up extra whitespace

### 3. Tokenization & Chunking (`chunk_text`)
- **Tokens** are word units used for text analysis
- Uses **NLTK** `word_tokenize` (Python 3.13 compatible)
- Fallback to simple `split()` if NLTK data unavailable
- ~1 token ≈ 1 word (with NLTK)
- Splits text into chunks ≤ 150 tokens (optimized for precision)
- Improved sentence splitting: `(?<=[.!?])\s+`
- Filters: Lines >5 chars, sentences >10 chars
- **Fallback chunking**: If <3 chunks from >500 chars, splits by 800-char blocks
- Preserves sentence boundaries when possible
- Generates 15-30+ chunks from typical pages

### 4. Vector Database Indexing (`create_collection_and_index`)
- **Embeddings** are numerical representations of text meaning
- Similar meanings = similar numbers
- Example: "car" and "automobile" have similar embeddings
- ChromaDB stores these embeddings for fast search

### 5. Semantic Search (`search_chunks`)
- Converts query to embedding (768-dimensional vector)
- Finds chunks with similar embeddings (cosine distance)
- **Distance** = how far apart embeddings are (0-2 typical)
- **Similarity %** = converted percentage (0-100%, higher = better)
- Formula: `max(0, min(100, (1 - distance / 2) * 100))`
- Extracts HTML snippet for each match using `find_html_for_chunk`
- Searches original HTML for element containing chunk text
- Returns top 10 most similar chunks with:
  - Chunk text
  - Similarity percentage (0-100%)
  - Raw distance value
  - Original HTML snippet
  - Chunk index

## Why We Use These Technologies

### Flask
- Simple Python web framework
- Easy to create API endpoints
- Perfect for small to medium applications

### ChromaDB (Vector Database)
- **Better than keyword search**: Understands meaning, not just exact words
- Example: Query "vehicle" finds text about "cars" and "trucks"
- Fast similarity search on millions of items
- Open-source and free

### Sentence Transformers
- Creates high-quality embeddings
- Model: `all-MiniLM-L6-v2` (small, fast, accurate)
- Trained on millions of sentence pairs
- Captures semantic meaning well

### BeautifulSoup
- Industry standard for HTML parsing
- Handles messy/broken HTML gracefully
- Easy API for extracting text

## Troubleshooting

### Port Already in Use
```bash
# Change port in app.py:
app.run(debug=True, port=5001)  # Use different port
```

### ChromaDB Errors
- Make sure you have enough disk space
- Try deleting the `chroma` folder and restart

### Import Errors
- Activate virtual environment first
- Run `pip install -r requirements.txt` again

### Website Won't Load
- Some websites block automated requests
- Try with different URLs
- Check if website requires JavaScript (this app handles static HTML only)
