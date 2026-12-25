# AGENTS.md — Findly

## Project overview

Findly is a local-first, AI-powered desktop application for searching files with natural-language queries. Users explicitly select local directories; Findly indexes supported files and retrieves relevant documents for queries such as "Find my college documents" or "Show me my semester results."

The goal is both to build a useful desktop product and to learn the software engineering and AI concepts behind it. Prefer clear, maintainable implementations over clever abstractions.

## Product principles

1. **Local-first and private:** File contents, metadata, embeddings and indexes stay on the user's machine. Do not send documents to cloud services or external AI APIs.
2. **Explicit access:** Only scan directories the user explicitly selects. Never silently scan the whole disk or home directory.
3. **Read-only by default:** Findly searches and opens files. It must not modify, move, rename or delete original files.
4. **Useful retrieval:** Support meaning-based searches and exact keyword/identifier searches.
5. **Transparent results:** Show filenames, paths, file types and useful snippets. Similarity scores are ranking signals, not guarantees.
6. **Reliable indexing:** Handle unreadable, unsupported, malformed, changed and deleted files without crashing the entire application.
7. **Incremental development:** Build and test one phase at a time. Avoid premature features and abstractions.

## Version 1 scope

### Include
- Local desktop application.
- Explicitly selected directories and recursive scanning.
- PDF, DOCX and TXT extraction.
- SQLite metadata and document/chunk records.
- Text chunking with source-file references.
- Local sentence embeddings.
- FAISS vector search.
- Keyword search and hybrid ranking.
- Ranked results with snippets and paths.
- Open selected files through the operating system.
- Indexing progress and useful error reporting.

### Defer until the core workflow works
- OCR for scanned PDFs and images.
- Image, audio and video understanding.
- Chat with documents and generated summaries.
- Autonomous file organization or modification.
- Cloud synchronization or hosted inference.
- Complex agent workflows and support for every file format.

Do not add deferred features unless the project owner explicitly changes the scope.

## Preferred technology stack

These are defaults, not reasons to introduce every technology immediately.

| Area | Technology | Responsibility |
|---|---|---|
| Desktop shell | Tauri | Native desktop packaging and OS integration |
| Frontend | React + TypeScript | User interface |
| Backend | Python + FastAPI | Local API and orchestration |
| File scanning | `pathlib` | Directory traversal and metadata |
| PDF extraction | PyMuPDF | PDF text |
| DOCX extraction | `python-docx` | Word document text |
| Metadata database | SQLite | Folders, files, chunks and indexing state |
| Embeddings | Sentence Transformers | Text and query vectors |
| Initial model | `all-MiniLM-L6-v2` | Lightweight local embeddings |
| Vector index | FAISS | Nearest-neighbour retrieval |
| Keyword search | SQLite FTS5 or BM25 | Exact and lexical retrieval |
| Change detection | Metadata/hash initially; Watchdog later | Incremental indexing |

Do not introduce LangChain, an LLM API, another database or extra infrastructure without a concrete reason.

## Architecture and responsibilities

Keep the Python search/indexing engine independent of the desktop UI.

### Desktop frontend — `desktop/`
- Let users select and manage indexed directories.
- Submit queries and display results, snippets and filters.
- Show indexing progress, loading, empty and error states.
- Request safe file-opening operations.
- Do not implement extraction or ML logic in the frontend.

### Python backend — `backend/`
- Validate requests and approved directory boundaries.
- Coordinate scanning, extraction, chunking, indexing and retrieval.
- Expose a local API to the desktop application.
- Report progress and errors.
- Keep business logic testable without the UI.

### Scanner and extraction
- Traverse only approved directories.
- Identify supported files and extract metadata/text.
- Handle permission errors, malformed documents and unsupported formats.
- Never alter original files.

### Indexing and storage
- Store stable file and chunk records in SQLite.
- Generate embeddings locally.
- Maintain a reliable mapping between FAISS vector IDs and database chunk IDs.
- Detect new, changed and deleted files.
- Make indexing restartable and avoid duplicate records.

### Search engine
- Embed queries using the same model used for document chunks.
- Retrieve semantically similar chunks.
- Retrieve exact/lexical matches.
- Combine and rank results.
- Group chunk matches by source file where appropriate.
- Return file metadata and useful snippets.

## Suggested repository structure

Create directories only when needed. This is a target structure, not a requirement to scaffold everything immediately.

```text
findly/
├── AGENTS.md
├── README.md
├── docs/
│   ├── architecture.md
│   └── decisions.md
├── desktop/
│   ├── src/
│   └── src-tauri/
└── backend/
    ├── app/
    │   ├── main.py
    │   ├── api/
    │   ├── scanner/
    │   ├── extraction/
    │   ├── indexing/
    │   ├── ml/
    │   └── database/
    └── tests/
```

## Development roadmap

Follow these phases in order. Do not start the desktop UI before the core Python search engine works.

### Phase 0 — Understand the architecture
- Understand filesystem paths, metadata and recursive scanning.
- Understand indexing versus searching.
- Understand the responsibilities of the UI, backend, database and ML engine.
- Draw a simple architecture diagram and record key decisions.

**Deliverable:** A one-page architecture diagram and an explanation of how a query becomes a result linked to an original file.

### Phase 1 — Python filesystem engineering
- Learn `pathlib`, recursive traversal and file metadata.
- Implement `scan_directory(directory)`.
- Return filename, absolute path, extension, size and modification time.
- Handle missing paths, permission errors and inaccessible files.
- Test nested directories and duplicate filenames.

**Deliverable:** A tested command-line directory scanner.

### Phase 2 — Document extraction and indexing
- Extract text from PDF, DOCX and TXT.
- Store file metadata and extracted content in SQLite.
- Design document and chunk records.
- Split long documents into chunks while retaining source references.
- Record extraction status and errors.
- Avoid duplicate records on repeated indexing.

**Deliverable:** A local document indexer backed by SQLite.

### Phase 3 — NLP and embeddings
- Learn tokens, vectors, sentence embeddings and cosine similarity.
- Experiment with Sentence Transformers and `all-MiniLM-L6-v2`.
- Compare related and unrelated sentences.
- Observe how query wording changes similarity rankings.
- Understand model limitations and local resource requirements.

**Deliverable:** A standalone semantic-search experiment over sample text.

### Phase 4 — Vector retrieval
- Learn FAISS and nearest-neighbour retrieval.
- Embed document chunks and queries.
- Save and reload the vector index.
- Map vector IDs reliably to SQLite chunk/file records.
- Retrieve top-K matches and group them by file.

**Deliverable:** A CLI that searches indexed documents semantically.

### Phase 5 — Hybrid retrieval and evaluation
- Add keyword search using SQLite FTS5 or BM25.
- Combine keyword and semantic rankings.
- Learn ranking and Reciprocal Rank Fusion (RRF).
- Add file-type and date filters.
- Create representative test queries and expected relevant files.
- Evaluate results rather than relying only on similarity scores.

**Deliverable:** A hybrid search engine with a repeatable test set.

### Phase 6 — FastAPI backend
- Define request and response models.
- Add folder management, indexing, status and search endpoints.
- Run long indexing work as background work where appropriate.
- Add validation, logging and error handling.
- Test the API independently of the desktop frontend.
- Restrict operations to explicitly approved directories.

Suggested endpoints:

| Method | Endpoint | Responsibility |
|---|---|---|
| POST | `/folders` | Add a user-selected directory |
| GET | `/folders` | List configured directories |
| POST | `/index` | Start/request indexing |
| GET | `/index/status` | Read indexing progress |
| GET | `/search?q=...` | Search indexed files |
| GET | `/files/{id}` | Get file details |
| DELETE | `/folders/{id}` | Remove a directory from the index |

**Deliverable:** A tested local API for the search engine.

### Phase 7 — React and Tauri desktop application
- Build search and folder-management screens.
- Connect the frontend to the local backend.
- Add indexing progress, loading and error states.
- Add safe file-opening integration.
- Handle backend startup and shutdown.
- Package a working desktop build.

**Deliverable:** A usable desktop application.

### Phase 8 — Reliability and optimization
- Implement incremental indexing.
- Detect new, modified and deleted files.
- Recover from interrupted indexing.
- Rebuild or validate indexes when needed.
- Test large directories and resource usage.
- Improve diagnostics and packaging.
- Document privacy and filesystem access behaviour.

**Deliverable:** A reliable, installable version 1 release.

## Engineering rules

### General coding
- Prefer small functions with clear responsibilities.
- Use Python type hints and structured API models.
- Keep filesystem, extraction, database, embedding and retrieval logic separate.
- Avoid unnecessary abstractions and premature optimization.
- Add dependencies only when they solve a real requirement.
- Keep configuration separate from implementation.
- Write tests for normal behaviour, edge cases and failure paths.
- Use comments to explain non-obvious decisions, not every line.
- Do not silently swallow exceptions.
- Do not claim a feature is complete without testing it.

### Filesystem safety
- Treat user-provided paths as untrusted input.
- Ensure operations stay within directories the user approved.
- Do not follow symlinks outside approved roots without an explicit design decision.
- Never modify, move, rename or delete source files.
- Handle permission errors and files disappearing during scans.
- Do not expose an unrestricted local API that can read arbitrary paths.
- Validate file-opening requests against approved/indexed file records.

### Data and indexing
- Keep stable database identities for files and chunks.
- Store paths and enough metadata to detect changes.
- Maintain a deliberate mapping between FAISS IDs and database records.
- Make indexing idempotent where possible.
- Handle stale database rows and vectors deliberately.
- Avoid loading unnecessarily large documents into memory.
- Keep embeddings and indexes local.

### AI and retrieval
- Use the same embedding model for documents and queries.
- Record the model name/version and embedding dimension with index metadata.
- Rebuild embeddings if the model or relevant preprocessing changes.
- Treat similarity as a ranking signal, not a probability.
- Use keyword search for exact identifiers and semantic search for meaning.
- Evaluate retrieval with realistic queries and known relevant files.
- Do not add an LLM unless a clearly defined feature needs one.

### API and desktop security
- Bind the local backend to loopback by default, not a public network interface.
- Use a controlled startup/shutdown lifecycle.
- Restrict CORS and local communication to the desktop app's needs.
- Remember that a local service is not automatically safe from other local processes or websites.
- Validate every path and operation server-side.
- Keep Tauri filesystem permissions as narrow as practical.
- Never execute or render extracted document content as trusted code or HTML.

## Working with the project owner

The project owner is learning desktop development and AI engineering while building Findly.

- Do not write or modify application code unless the project owner gives explicit permission. The assistant's role is to guide the owner toward completing the project, explain concepts in simple terms, and help the owner reason through implementation choices. Treat this as a learning project: offer focused explanations, questions, and hints so the owner can write the code.

- Explain concepts in simple language before relying on unfamiliar terminology.
- Explain why a component is needed and how it fits into the architecture.
- Prefer small, incremental tasks over generating the whole application at once.
- Inspect existing code and preserve its conventions before proposing changes.
- When reviewing code, explain what is correct, what needs improvement, why it matters and how to fix it.
- When the owner is practicing, give hints and focused examples rather than replacing their work with a complete solution.
- Do not assume prior knowledge of Rust, Tauri, embeddings, FAISS or retrieval systems.
- Avoid introducing several new technologies in one step.
- Update the roadmap when a deliberate scope or architecture change is made.
- Ask before making a major architectural change or adding a cloud dependency.

## Definition of done — Version 1

A user can:
1. Install and launch Findly.
2. Select one or more local directories.
3. Index PDF, DOCX and TXT documents.
4. Search using natural-language descriptions.
5. Search exact keywords and identifiers.
6. See ranked results with filenames, paths and useful snippets.
7. Open a result in the operating system.
8. See indexing progress and understandable errors.
9. Use the core workflow without sending documents to a cloud AI service.

## Immediate next task

Continue with **Phase 2: Document extraction and indexing**, beginning with text extraction.

Guide the owner through extracting text from TXT, PDF, and DOCX files. Keep extraction separate from scanning and storage, and explain the purpose and tradeoffs of each part. Do not start Tauri or the embedding model yet.

## Useful references

- Python tutorial: https://docs.python.org/3/tutorial/
- Python `pathlib`: https://docs.python.org/3/library/pathlib.html
- FastAPI: https://fastapi.tiangolo.com/
- SQLite: https://www.sqlitetutorial.net/
- Sentence Transformers: https://www.sbert.net/
- Hugging Face NLP course: https://huggingface.co/learn/nlp-course/
- FAISS: https://github.com/facebookresearch/faiss
- Tauri: https://tauri.app/
- React: https://react.dev/learn
