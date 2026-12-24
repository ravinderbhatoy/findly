# Findly --- Project Roadmap

A step-by-step development plan for building a local-first, AI-powered
desktop application that searches files using natural-language queries.

## Project goal

Build a desktop application that lets a user select one or more local
directories, indexes supported files, and finds relevant documents when
the user asks questions such as:

-   "Find my college documents."
-   "Show me my semester results."
-   "Find the Python project where I implemented authentication."

The first version should run locally. User files and embeddings should
remain on the user's machine; no cloud AI API is required.

## Guiding approach

Follow this cycle for every topic:

1.  **Learn** the concept and why the project needs it.
2.  **Experiment** with a small standalone example.
3.  **Implement** the concept in Findly.
4.  **Test** it with realistic files and queries.
5.  **Document** what you learned and any design decisions.

Do not move to the next phase just because the code runs. Move on when
you can explain the important decisions and tests.

------------------------------------------------------------------------

## Phase 0 --- Understand the architecture

**Purpose:** Understand what the application does and how its parts
communicate before writing substantial code.

### Learn

-   What a desktop application is and how it differs from a web
    application.
-   Basic client/server architecture.
-   What a filesystem, directory, file path and file metadata are.
-   What indexing means and why search engines index content.
-   What local-first software means.
-   The responsibilities of the desktop UI, Python backend, database and
    search engine.

### Explore

-   Python `pathlib` documentation.
-   FastAPI's introductory tutorial.
-   Tauri's getting-started documentation.

### Tasks

-   Draw the high-level architecture.
-   Write down the responsibilities of each component.
-   Decide which file types will be supported in version 1.
-   Decide what data must be stored and what should never leave the
    machine.

### Deliverable

A one-page architecture diagram and a short explanation of the data
flow.

### Completion checklist

-   [ ] I can explain the difference between scanning and indexing.
-   [ ] I can explain what each major component is responsible for.
-   [ ] I can trace a search query from the UI to the results.

------------------------------------------------------------------------

## Phase 1 --- Python filesystem engineering

**Purpose:** Build a reliable scanner that discovers files in
directories selected by the user.

### Learn

-   `pathlib` and `os`.
-   Recursive directory traversal.
-   File extensions and basic file-type detection.
-   File metadata: path, size, modified time and timestamps.
-   Exception handling and permission errors.
-   File hashing and why hashes can help detect changes.
-   Handling hidden files, symlinks and inaccessible directories.

### Build

Create a small command-line program that: 1. Accepts a directory path.
2. Scans it recursively. 3. Collects metadata for each file. 4. Skips
directories and handles unreadable files safely. 5. Prints or exports
the results.

### Test

Try an empty directory, nested folders, duplicate filenames, large
files, hidden files and a directory without read permission.

### Deliverable

A reusable Python directory scanner.

### Completion checklist

-   [ ] The scanner walks nested directories.
-   [ ] It records a stable file path and useful metadata.
-   [ ] It handles errors without crashing the entire scan.
-   [ ] It avoids following symlinks in an unsafe or uncontrolled way.
-   [ ] I can explain how a file's modification time and hash can help
    detect changes.

------------------------------------------------------------------------

## Phase 2 --- Document extraction and indexing

**Purpose:** Extract useful text from files and create a searchable
catalogue.

### Learn

-   Difference between file metadata and file contents.
-   Text extraction from PDF, DOCX and TXT files.
-   Basic text normalization.
-   Why large documents may need to be split into chunks.
-   How to represent documents and chunks in a database.
-   SQLite tables, primary keys, foreign keys and basic queries.

### Suggested libraries

-   **PyMuPDF:** PDF text extraction.
-   **python-docx:** Word document extraction.
-   **SQLite:** Persistent metadata and extracted text.
-   **openpyxl / python-pptx:** Optional later support for spreadsheets
    and presentations.

### Build

1.  Extract text from PDF, DOCX and TXT files.
2.  Store file metadata in SQLite.
3.  Store extracted text or references to extracted content.
4.  Record extraction status and errors.
5.  Split long text into manageable chunks, preserving each chunk's file
    and page/section reference where possible.

### Important considerations

-   Some PDFs are scans and contain no selectable text. OCR is out of
    scope for the first version.
-   Avoid loading very large files entirely into memory where possible.
-   Do not overwrite user documents. Findly should read them, not modify
    them.

### Deliverable

A document indexer that scans supported files, extracts text and stores
records in SQLite.

### Completion checklist

-   [ ] PDF, DOCX and TXT extraction works on sample files.
-   [ ] Extraction failures are recorded clearly.
-   [ ] Extracted text can be retrieved from SQLite.
-   [ ] Chunks retain their source file and location information.
-   [ ] Re-running the indexer does not create uncontrolled duplicates.

------------------------------------------------------------------------

## Phase 3 --- NLP and embedding fundamentals

**Purpose:** Understand how text can be represented numerically so that
search can compare meaning rather than only matching words.

### Learn in order

1.  Basic NLP concepts.
2.  Tokens and tokenization.
3.  Vectors and vector dimensions.
4.  Word embeddings versus sentence embeddings.
5.  Transformer models at a high level.
6.  Semantic similarity.
7.  Cosine similarity.
8.  Model size, inference speed and memory use.

### Suggested resources

-   Sentence Transformers documentation: https://www.sbert.net/
-   Hugging Face NLP course: https://huggingface.co/learn/nlp-course/

### Experiment

Use Sentence Transformers with `all-MiniLM-L6-v2`: - Encode a handful of
sentences. - Inspect the embedding shape. - Compare related and
unrelated sentences. - Calculate cosine similarity. - Change the query
and observe how rankings change.

### Questions to answer

-   What does one embedding represent?
-   Why do embeddings have a fixed number of dimensions?
-   Why can sentences with different words have similar embeddings?
-   Why is a similarity score not a guarantee that a result is correct?

### Deliverable

A standalone semantic-search experiment that ranks sample sentences for
a natural-language query.

### Completion checklist

-   [ ] I can explain embeddings in my own words.
-   [ ] I understand what cosine similarity measures.
-   [ ] I can generate and compare sentence embeddings.
-   [ ] I understand the limitations of the chosen model.

------------------------------------------------------------------------

## Phase 4 --- Vector search engine

**Purpose:** Search document chunks using embeddings and retrieve the
most relevant source files.

### Learn

-   Vector indexes and nearest-neighbour search.
-   FAISS basics.
-   Similarity metrics and index choices.
-   Top-K retrieval.
-   Mapping vector IDs back to document chunks.
-   Saving and loading an index.
-   Updating and deleting indexed vectors.

### Build

1.  Generate embeddings for extracted document chunks.
2.  Add embeddings to a FAISS index.
3.  Keep a reliable mapping from vector IDs to chunk and file IDs.
4.  Embed a user's query.
5.  Retrieve the top matching chunks.
6.  Group chunk matches by source file where appropriate.
7.  Return file paths, snippets and scores.

### Deliverable

A command-line semantic search engine that searches the indexed sample
directory and returns the top five matching files.

### Completion checklist

-   [ ] The index can be saved and loaded.
-   [ ] Search results point to the correct source files.
-   [ ] Multiple matching chunks from one file are handled sensibly.
-   [ ] Missing or stale files do not crash searches.
-   [ ] I can explain how the vector index relates to SQLite records.

------------------------------------------------------------------------

## Phase 5 --- Retrieval quality and hybrid search

**Purpose:** Make results useful for both broad natural-language
searches and exact queries.

### Learn

-   Information retrieval fundamentals.
-   Keyword search and BM25.
-   Semantic retrieval versus lexical retrieval.
-   Hybrid search.
-   Ranking and reranking.
-   Metadata filters.
-   Reciprocal Rank Fusion (RRF).
-   Search evaluation: precision at K and manually labelled test
    queries.

### Build

-   Add keyword search, for example with SQLite FTS5 or a BM25
    implementation.
-   Combine keyword and semantic rankings.
-   Add filters for file type and modification date.
-   Show a useful text snippet for each result.
-   Create a small test set of queries and expected relevant files.
-   Compare results before and after hybrid search.

### Example query types

-   "Find my college documents." --- semantic search.
-   "Find registration number 12345." --- exact keyword search.
-   "Find my third semester marksheet." --- hybrid search.
-   "Show PDFs modified last month." --- metadata filtering.

### Deliverable

A hybrid retrieval engine with a small repeatable evaluation set.

### Completion checklist

-   [ ] Exact identifiers can be found through keyword search.
-   [ ] Meaning-based queries work through semantic search.
-   [ ] Hybrid ranking improves or preserves results on the test set.
-   [ ] Filters work independently of semantic relevance.
-   [ ] I can explain how I evaluated search quality.

------------------------------------------------------------------------

## Phase 6 --- Backend engineering with FastAPI

**Purpose:** Turn the search engine into a local service that the
desktop application can use.

### Learn

-   FastAPI fundamentals.
-   HTTP methods, status codes and JSON.
-   Request and response models.
-   Input validation.
-   Background jobs and task status.
-   Logging and error handling.
-   Local service lifecycle and port management.

### Suggested API

  Method   Endpoint          Responsibility
  -------- ----------------- -----------------------------------
  POST     `/folders`        Add a user-selected directory
  GET      `/folders`        List configured directories
  POST     `/index`          Start or request indexing
  GET      `/index/status`   Read indexing progress
  GET      `/search?q=...`   Search indexed files
  GET      `/files/{id}`     Get file details
  DELETE   `/folders/{id}`   Remove a directory from the index

The API is local-only. Validate paths and ensure requests cannot use the
service to access arbitrary files outside approved directories.

### Deliverable

A running local FastAPI backend exposing folder management, indexing
status and search.

### Completion checklist

-   [ ] API requests and responses are documented.
-   [ ] Invalid inputs return useful errors.
-   [ ] Long indexing work does not block search requests unnecessarily.
-   [ ] The backend only operates on approved directories.
-   [ ] API tests cover normal and failure cases.

------------------------------------------------------------------------

## Phase 7 --- Desktop application with React and Tauri

**Purpose:** Build the user-facing desktop application and connect it to
the local backend.

### Learn

-   React components, props, state and effects.
-   Tauri's architecture and command model.
-   Basic Rust concepts needed to understand Tauri integration.
-   Native folder selection.
-   Secure communication between the UI and local backend.
-   Opening files with the operating system.
-   Packaging a desktop application.

### Build the first interface

-   Home/search screen.
-   Folder selection and configured-folder list.
-   Search bar.
-   Search results with filename, type, path and snippet.
-   Indexing progress and status.
-   Empty, loading and error states.
-   Button to open a result in the default application.
-   Basic settings.

### Security and reliability

-   Ask the user to select directories explicitly.
-   Keep filesystem permissions narrow.
-   Do not expose an unrestricted local API.
-   Handle backend startup and shutdown cleanly.
-   Do not render untrusted document content as executable HTML.

### Deliverable

A desktop application that can select a directory, index it and display
natural-language search results.

### Completion checklist

-   [ ] The app starts and shuts down cleanly.
-   [ ] The user can select and remove indexed folders.
-   [ ] Search results display useful file information.
-   [ ] A selected file opens through the operating system.
-   [ ] Errors and indexing progress are visible.
-   [ ] The application works without cloud AI services.

------------------------------------------------------------------------

## Phase 8 --- Reliability, optimization and advanced features

**Purpose:** Make Findly robust enough for everyday use and prepare it
for future capabilities.

### Core improvements

-   Incremental indexing for new, modified and deleted files.
-   Background directory monitoring using filesystem events.
-   Recovery after an interrupted indexing job.
-   Rebuilding or validating the vector index.
-   Memory and CPU usage monitoring.
-   Large-directory performance tests.
-   Logging and diagnostics.
-   Cross-platform packaging and installation testing.

### Advanced features --- after version 1

  Feature                    Concepts involved
  -------------------------- ----------------------------------------
  Scanned PDF support        OCR
  Image search               Image embeddings and multimodal models
  Multilingual search        Multilingual embeddings
  Document summaries         Local LLM inference
  Natural-language filters   Query interpretation
  Smart file categories      Classification
  Search across code         Code-aware retrieval

### Deliverable

A tested, installable desktop application with reliable incremental
indexing.

### Completion checklist

-   [ ] New and changed files are detected.
-   [ ] Deleted files are removed from the index.
-   [ ] Indexing can recover from interruptions.
-   [ ] Large directories have been tested.
-   [ ] Installation and startup instructions are documented.
-   [ ] Privacy and filesystem access behaviour are documented.

------------------------------------------------------------------------

## Version 1 release criteria

Do not consider version 1 complete until a user can:

1.  Install and launch Findly.
2.  Select a local directory.
3.  Index PDF, DOCX and TXT files.
4.  Search using natural language.
5.  Search using exact keywords or identifiers.
6.  See ranked results with useful snippets and file paths.
7.  Open a result in the operating system.
8.  Use the application without sending documents to a cloud AI service.

## Suggested repository structure

``` text
findly/
├── desktop/
│   ├── src/
│   └── src-tauri/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── scanner/
│   │   ├── extraction/
│   │   ├── ml/
│   │   ├── indexing/
│   │   └── database/
│   └── tests/
├── docs/
│   ├── architecture.md
│   └── decisions.md
├── README.md
└── .gitignore
```

This is a suggested structure, not a requirement to create every
directory immediately. Add modules as the project grows.

## Recommended references

### Python and backend

-   Python tutorial: https://docs.python.org/3/tutorial/
-   pathlib: https://docs.python.org/3/library/pathlib.html
-   FastAPI: https://fastapi.tiangolo.com/
-   SQLite: https://www.sqlitetutorial.net/

### NLP and retrieval

-   Sentence Transformers: https://www.sbert.net/
-   Hugging Face NLP course: https://huggingface.co/learn/nlp-course/
-   FAISS: https://github.com/facebookresearch/faiss

### Desktop

-   Tauri: https://tauri.app/
-   React: https://react.dev/learn

## Working rule

Build one phase at a time. Keep the deliverable small, test it, and
write down what you learned. Avoid adding OCR, LLM chat, image
understanding or other advanced features until the core local search
workflow works reliably.
