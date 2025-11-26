"""
Flask Backend for Web Content Search Application

This file serves as the main backend server that:
1. Fetches HTML content from any website URL
2. Cleans and processes the HTML (removes scripts, styles)
3. Splits content into manageable chunks (max 500 tokens each)
4. Uses AI embeddings to understand the meaning of text
5. Performs semantic search to find relevant content
6. Returns top 10 most relevant matches

Think of it as a smart search engine for website content!
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import chromadb
from chromadb.utils import embedding_functions
import re
from typing import List, Dict
import nltk
from nltk.tokenize import word_tokenize

# Initialize Flask application
app = Flask(__name__)
# Enable CORS - this allows our React frontend (running on a different port)
# to communicate with this backend server
CORS(app)

# Download NLTK data (required for tokenization)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

# Initialize ChromaDB client
# ChromaDB is a vector database that stores text with AI embeddings
# Embeddings are numerical representations that capture meaning
chroma_client = chromadb.Client()

# Use sentence transformers for creating embeddings
# This model converts text into numbers that represent its meaning
# Similar texts will have similar embeddings
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)


def fetch_html(url: str) -> str:
    """
    Fetches the HTML content from a given URL

    WHY: We need to get the raw HTML from websites to process it
    HOW: Uses the 'requests' library to download the webpage

    Args:
        url: The website address (e.g., "https://example.com")

    Returns:
        The HTML content as a string

    Raises:
        Exception if the website can't be reached or returns an error
    """
    try:
        # Set a user agent to avoid being blocked by websites
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        # Send GET request to fetch the webpage
        response = requests.get(url, headers=headers, timeout=10)
        # Raise an error if the status code indicates failure (404, 500, etc.)
        response.raise_for_status()
        return response.text
    except Exception as e:
        raise Exception(f"Error fetching URL: {str(e)}")


def clean_html(html_content: str) -> str:
    """
    Cleans HTML content by removing unwanted elements

    WHY: Scripts, styles, and HTML tags don't contain useful text for searching
    HOW: Uses BeautifulSoup to parse HTML and extract only readable text

    Args:
        html_content: Raw HTML string

    Returns:
        Clean text without HTML tags, scripts, or styles
    """
    # Parse HTML using BeautifulSoup - it understands HTML structure
    soup = BeautifulSoup(html_content, 'html.parser')

    # Remove only truly useless elements (scripts, styles, etc.)
    # Keep header, footer, nav as they often contain real content on some sites
    for script in soup(['script', 'style', 'meta', 'link', 'noscript']):
        script.decompose()  # Completely remove these elements

    # Get all text from the page with better formatting
    # Add newlines after block elements for better sentence splitting
    for tag in soup.find_all(['p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'td', 'th', 'br']):
        tag.append('\n')

    # Get all text from the page
    text = soup.get_text(separator=' ', strip=True)

    # Clean up whitespace but preserve paragraph breaks
    # Replace multiple spaces with a single space
    text = re.sub(r' +', ' ', text)
    # Replace multiple newlines with single newline
    text = re.sub(r'\n+', '\n', text)

    # Remove very short lines (likely artifacts) - reduced from 10 to 5 chars
    lines = [line.strip()
             for line in text.split('\n') if len(line.strip()) > 5]
    text = '\n'.join(lines)

    return text.strip()


def find_html_for_chunk(html_content: str, chunk_text: str) -> str:
    """
    Finds the HTML snippet that contains the given text chunk

    WHY: Users want to see the original HTML markup for their search result, not entire page
    HOW: Parse HTML, find elements containing chunk text, extract minimal surrounding HTML

    Args:
        html_content: Full HTML of the webpage
        chunk_text: The text chunk to find in HTML

    Returns:
        HTML snippet containing the chunk text
    """
    soup = BeautifulSoup(html_content, 'html.parser')

    # Remove unwanted elements
    for script in soup(['script', 'style', 'meta', 'link', 'noscript']):
        script.decompose()

    # Get first ~100 characters of chunk to search for (normalized)
    search_text = ' '.join(chunk_text.split()[:15])  # First 15 words

    # Try to find the element containing this text
    found_element = None
    for tag in soup.find_all(['p', 'div', 'section', 'article', 'li', 'td', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
        tag_text = tag.get_text(strip=True)
        if search_text[:50] in tag_text:  # Check if our chunk is in this element
            found_element = tag
            break

    if found_element:
        # Get the element and a bit of context
        html_snippet = str(found_element)

        # If the snippet is too long, truncate it
        if len(html_snippet) > 5000:
            html_snippet = html_snippet[:5000] + \
                '\n\n<!-- HTML truncated for display -->'

        return html_snippet
    else:
        # Fallback: return the chunk wrapped in a simple div
        return f'<div>\n  <p>{chunk_text}</p>\n  <p><em>Note: Could not locate original HTML element</em></p>\n</div>'


def count_tokens(text: str) -> int:
    """
    Counts the number of tokens in a text string

    WHY: We need to ensure chunks are not longer than 500 tokens
    HOW: Uses NLTK word tokenizer (approximates AI model token counting)

    Args:
        text: The text to count tokens in

    Returns:
        Number of tokens in the text (approximate)
    """
    try:
        # Word tokenize and return count
        # This approximates token count (roughly 1 word = 1-1.5 tokens)
        tokens = word_tokenize(text)
        return len(tokens)
    except:
        # Fallback: simple word count
        return len(text.split())


def chunk_text(text: str, max_tokens: int = 150) -> List[str]:
    """
    Splits text into chunks with a maximum number of tokens

    WHY: Large texts need to be broken down for effective searching
         - Smaller chunks = more precise search results
         - 150 tokens ≈ 110 words (about 1 paragraph)

    HOW: Splits by sentences first, then groups them into chunks

    Args:
        text: The full text to split
        max_tokens: Maximum tokens per chunk (default 150)

    Returns:
        List of text chunks, each ≤ max_tokens
    """
    # More forgiving sentence splitting - don't require capital letter after period
    # Split on period, exclamation, or question mark followed by space
    sentences = re.split(r'(?<=[.!?])\s+', text)

    # Less aggressive filtering - keep sentences with 10+ chars instead of 20+
    sentences = [s.strip() for s in sentences if len(s.strip()) > 10]

    chunks = []
    current_chunk = ""
    current_tokens = 0

    for sentence in sentences:
        sentence_tokens = count_tokens(sentence)

        # If a single sentence is too long, split it by words
        if sentence_tokens > max_tokens:
            # Save current chunk if it has content
            if current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = ""
                current_tokens = 0

            # Split long sentence into smaller parts
            words = sentence.split()
            temp_chunk = ""
            temp_tokens = 0

            for word in words:
                word_tokens = count_tokens(word + " ")
                if temp_tokens + word_tokens <= max_tokens:
                    temp_chunk += word + " "
                    temp_tokens += word_tokens
                else:
                    if temp_chunk:
                        chunks.append(temp_chunk.strip())
                    temp_chunk = word + " "
                    temp_tokens = word_tokens

            if temp_chunk:
                chunks.append(temp_chunk.strip())

        # If adding this sentence exceeds max_tokens, save current chunk
        elif current_tokens + sentence_tokens > max_tokens:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = sentence + " "
            current_tokens = sentence_tokens

        # Otherwise, add sentence to current chunk
        else:
            current_chunk += sentence + " "
            current_tokens += sentence_tokens

    # Add the last chunk if it has content
    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    # Fallback: if we got very few chunks, split by fixed character count
    if len(chunks) < 3 and len(text) > 500:
        print(
            f"Warning: Only {len(chunks)} chunks created. Using fallback chunking...")
        chunks = []
        # Split into ~800 character chunks (roughly 150 tokens)
        chunk_size = 800
        for i in range(0, len(text), chunk_size):
            chunk = text[i:i + chunk_size]

            # Ensure chunk starts with a complete word (except first chunk)
            if i > 0 and chunk:
                # Find first space to start at a word boundary
                first_space = chunk.find(' ')
                if first_space > 0:
                    chunk = chunk[first_space + 1:]

            # Ensure chunk ends with a complete word (except last chunk)
            if i + chunk_size < len(text) and chunk:
                # Find last space to end at a word boundary
                last_space = chunk.rfind(' ')
                if last_space > 0:
                    chunk = chunk[:last_space]

            chunk = chunk.strip()
            if len(chunk) > 50:  # Only keep meaningful chunks
                chunks.append(chunk)
        print(f"Fallback created {len(chunks)} chunks")

    return chunks


def create_collection_and_index(chunks: List[str], collection_name: str = "web_content"):
    """
    Creates a vector database collection and indexes the text chunks

    WHY: Vector databases allow semantic search (understanding meaning, not just keywords)
         - "car" and "automobile" have similar meanings even though different words
         - Traditional search only finds exact keyword matches

    HOW: 
         1. Creates embeddings (number representations) for each chunk
         2. Stores them in ChromaDB for fast semantic search

    Args:
        chunks: List of text chunks to index
        collection_name: Name for this collection in the database

    Returns:
        The ChromaDB collection object
    """
    try:
        # Delete old collection if it exists (fresh start each time)
        chroma_client.delete_collection(collection_name)
    except:
        pass  # Collection doesn't exist yet, that's fine

    # Create a new collection with our embedding function
    collection = chroma_client.create_collection(
        name=collection_name,
        embedding_function=embedding_function
    )

    # Add all chunks to the collection
    # ChromaDB automatically creates embeddings for each chunk
    collection.add(
        documents=chunks,  # The actual text chunks
        ids=[f"chunk_{i}" for i in range(len(chunks))],  # Unique IDs
        metadatas=[{"index": i}
                   for i in range(len(chunks))]  # Metadata for sorting
    )

    return collection


def search_chunks(collection, query: str, top_k: int = 10) -> List[Dict]:
    """
    Performs semantic search on the indexed chunks

    WHY: Find the most relevant content based on meaning, not just exact words
    HOW: 
         1. Convert query to embedding (number representation)
         2. Find chunks with similar embeddings (similar meaning)
         3. Return top matches sorted by relevance

    Args:
        collection: ChromaDB collection with indexed chunks
        query: The search query from the user
        top_k: Number of top results to return (default 10)

    Returns:
        List of dictionaries containing matched chunks and their relevance scores
    """
    # Perform the search - ChromaDB finds similar embeddings
    results = collection.query(
        query_texts=[query],
        n_results=top_k
    )

    # Format results for the frontend
    matches = []
    if results['documents'] and len(results['documents']) > 0:
        for i, doc in enumerate(results['documents'][0]):
            # Convert distance to similarity percentage
            # ChromaDB returns squared L2 distance for cosine similarity
            # Lower distance = more similar
            # Convert to 0-100% where 100% = perfect match
            distance = results['distances'][0][i] if results['distances'] else 0
            # For cosine distance, values typically range 0-2
            # Similarity = (1 - distance/2) * 100 to get percentage
            similarity = max(0, min(100, (1 - distance / 2) * 100))

            matches.append({
                'chunk': doc,  # The actual text content
                'similarity': similarity,  # 0-100% similarity score
                'distance': distance,  # Raw distance for debugging
                'index': i  # Position in results
            })

    return matches


@app.route('/api/search', methods=['POST'])
def search():
    """
    Main API endpoint that handles search requests

    This is the route the frontend calls when user submits the form

    Request body should contain:
        - url: The website to search
        - query: The search query

    Returns:
        JSON with top 10 matching chunks or error message
    """
    try:
        # Get data from the request
        data = request.json
        url = data.get('url')
        query = data.get('query')

        # Validate inputs
        if not url or not query:
            return jsonify({'error': 'URL and query are required'}), 400

        # Step 1: Fetch HTML from the URL
        print(f"Fetching content from: {url}")
        html_content = fetch_html(url)

        # Step 2: Clean the HTML (remove scripts, tags, etc.)
        print("Cleaning HTML content...")
        clean_text = clean_html(html_content)

        # Step 3: Split into chunks (max 150 tokens each for better granularity)
        print("Chunking text...")
        chunks = chunk_text(clean_text, max_tokens=150)
        print(f"Created {len(chunks)} chunks")

        # Step 4: Index chunks in vector database
        print("Indexing chunks in ChromaDB...")
        collection = create_collection_and_index(chunks)

        # Step 5: Search for relevant chunks
        print(f"Searching for: {query}")
        matches = search_chunks(collection, query, top_k=10)

        # Step 6: Find HTML snippet for each matched chunk
        print("Extracting HTML snippets for matches...")
        for match in matches:
            match['html_snippet'] = find_html_for_chunk(
                html_content, match['chunk'])

        # Return results
        return jsonify({
            'success': True,
            'matches': matches,
            'total_chunks': len(chunks)
        })

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """
    Health check endpoint to verify server is running

    WHY: Useful for testing and monitoring
    """
    return jsonify({'status': 'healthy'})


if __name__ == '__main__':
    # Run the Flask server
    # debug=False to avoid reloading issues with model downloads
    # port=5000 means server runs on http://localhost:5000
    print("Starting Flask server on http://localhost:5000")
    print("Server is ready to accept requests!")
    app.run(debug=False, port=5000)
