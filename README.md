# 📚 Agentic RAG Document Q&A System

## 1. Project Overview

This project is an **Agentic RAG (Retrieval-Augmented Generation) system** that allows users to ask questions about a collection of PDF documents.

The system first searches the uploaded documents for relevant information. If the retrieved information is sufficient, it generates an answer using the documents.

If the documents do not contain enough information, the system asks the user for permission before performing a web search.

The project uses:

* **Python** – Programming language
* **ChromaDB** – Vector database
* **Sentence Transformers** – Creates embeddings
* **Groq** – Large Language Model (LLM)
* **Tavily** – Web search
* **Streamlit** – Web interface

## 2. How the System Works

The overall workflow is:

```text
User Question
      ↓
Create Question Embedding
      ↓
Search ChromaDB
      ↓
Retrieve Relevant Document Chunks
      ↓
Check Whether Context Is Sufficient
      ↓
   ┌───────────────┐
   │               │
  YES              NO
   ↓                ↓
Generate Answer   Ask Permission
from Documents    for Web Search
                    ↓
               ┌────┴────┐
               │         │
              YES        NO
               ↓          ↓
          Web Search     Stop
               ↓
        Generate Answer
```

## 3. Project Structure

```text
pdf_project/
│
├── app.py
├── retrieval.py
├── embeddings.py
├── vector_space.py
├── .env
├── .gitignore
│
├── data/
│   └── PDF files
│
├── output/
│   └── Extracted text files
│
└── chroma_db/
    └── ChromaDB data
```

### File descriptions

**`app.py`**

Contains the Streamlit web interface and connects the different parts of the application.

**`retrieval.py`**

Contains the retrieval, context sufficiency checking, permission handling, web search, and answer generation logic.

**`embeddings.py`**

Reads the document chunks and creates embeddings using the Sentence Transformer model.

**`vector_space.py`**

Stores the document chunks and their embeddings inside ChromaDB.

**`data/`**

Contains the input PDF documents.

**`output/`**

Contains the extracted text from the PDF documents.

**`chroma_db/`**

Contains the persistent ChromaDB vector database.

**`.env`**

Stores API keys such as the Groq and Tavily API keys.

## 4. Technologies Used

### Python

Python is used to build the complete application.

### Sentence Transformers

The project uses:

```text
all-MiniLM-L6-v2
```

to convert questions and document chunks into numerical vectors called embeddings.

### ChromaDB

ChromaDB stores the embeddings and allows the system to retrieve document chunks that are semantically similar to the user's question.

### Groq

Groq provides the LLM used to:

1. Check whether the retrieved context is sufficient.
2. Generate answers from the retrieved context.
3. Generate answers using web-search results.

### Tavily

Tavily is used to perform web searches when the user gives permission.

### Streamlit

Streamlit provides the browser-based interface for the application.

## 5. Installation

Create and activate a Python virtual environment.

Then install the required packages:

```bash
pip install chromadb
pip install sentence-transformers
pip install groq
pip install python-dotenv
pip install tavily-python
pip install streamlit
```

Alternatively:

```bash
pip install chromadb sentence-transformers groq python-dotenv tavily-python streamlit
```

## 6. Environment Variables

Create a file called:

```text
.env
```

in the main project directory.

Add:

```text
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Replace the values with your actual API keys.

Do not share or publish your API keys.

## 7. Preparing the Documents

Place the PDF files inside:

```text
data/
```

The documents are processed and divided into smaller chunks.

The chunks are converted into embeddings and stored in ChromaDB.

This allows the system to retrieve relevant portions of the documents instead of sending the entire documents to the LLM.

## 8. Running the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open this URL in a browser.

## 9. Asking Questions

Enter a question in the Streamlit interface.

For example:

```text
What is the main topic discussed in the documents?
```

The system retrieves relevant chunks from ChromaDB and checks whether those chunks contain enough information.

### If enough information is available

The system generates an answer using the document context.

### If enough information is NOT available

The system asks:

```text
Would you like me to search the web?
```

The web search is performed only if the user gives permission.

## 10. RAG Pipeline

The RAG pipeline consists of the following stages:

### Step 1 – Document Processing

PDF documents are converted into text.

### Step 2 – Chunking

The extracted text is divided into smaller chunks.

### Step 3 – Embeddings

Each chunk is converted into an embedding using Sentence Transformers.

### Step 4 – Vector Storage

The embeddings and document chunks are stored in ChromaDB.

### Step 5 – Retrieval

When the user asks a question, the question is converted into an embedding and compared with the stored embeddings.

The most relevant chunks are retrieved.

### Step 6 – Context Sufficiency

Groq checks whether the retrieved context contains enough information to answer the question.

### Step 7 – Generation

If the context is sufficient, Groq generates an answer using the retrieved context.

### Step 8 – Web Search

If the context is insufficient, the system asks the user for permission to search the web.

If permission is given, Tavily searches the web and the results are provided to Groq to generate an answer.

## 11. Example Workflow

```text
Question:
"What does the document say about artificial intelligence?"
        ↓
Sentence Transformer
        ↓
Question Embedding
        ↓
ChromaDB
        ↓
Top Relevant Chunks
        ↓
Context Sufficiency Check
        ↓
YES
        ↓
Groq
        ↓
Answer
```

If the information isn't available:

```text
Question
   ↓
ChromaDB
   ↓
Insufficient Context
   ↓
Ask User
   ↓
"Search the web?"
   ↓
YES
   ↓
Tavily
   ↓
Web Results
   ↓
Groq
   ↓
Answer
```

## 12. Important Security Note

Never upload API keys to GitHub or share them publicly.

The `.env` file should be added to `.gitignore`:

```text
.env
```

This prevents the API keys from accidentally being committed to the repository.

## 13. Current Features

The current project includes:

* PDF document processing
* Text chunking
* Embeddings
* ChromaDB vector storage
* Semantic retrieval
* Context sufficiency checking
* Groq LLM integration
* User permission before web search
* Tavily web search
* Streamlit interface
## DEMO VIDEO
[Watch Demo VIDEO]<https://1drv.ms/v/c/753a35889f0fc55f/IQBw_lfTCTHRTINtu41fMJ6BAUtvp_0AaHyXerv_tVhaktg?e=lGgaDl>

## 14. Future Improvements

Possible future improvements include:

* Document names and page-number citations
* Better source display
* Self-correction
* Conversation history
* Improved Streamlit UI
* More robust error handling
* Evaluation of retrieval quality
* Better web-search source presentation
