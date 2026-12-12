# RAG Document Assistant

A retrieval-augmented question-answering system over PDF, Markdown and text documents, with a Streamlit chat UI. Answers come only from retrieved passages, are written in Vietnamese and cite their source as `[file, trang N]` (page N). When the documents do not contain the answer, the assistant says so.

## Features

- Chat UI with streaming answers and the cited passages shown under each reply
- Document upload from the sidebar (PDF, Markdown, text)
- Follow-up questions rewritten into standalone ones using the chat history
- Off-topic questions refused by a distance threshold, without calling the LLM
- Command-line chat and an automated evaluation script

## Architecture

```
INGEST   PDF / MD / TXT -> load (per page) -> chunk -> embed -> ChromaDB (persisted, with source + page)
QUERY    question -> rewrite (if follow-up) -> embed -> top-k search -> threshold -> grounded prompt -> Gemini -> answer + citations
```

| Module | Responsibility |
|---|---|
| `ui.py` | Streamlit chat UI, source display, document upload |
| `app/loaders.py` | Loads PDF/MD/TXT and keeps `source` and `page` metadata |
| `app/chunking.py` | Recursive character splitting with overlap |
| `app/embeddings.py` | `multilingual-e5` embeddings with the required `passage:` / `query:` prefixes |
| `app/store.py` | ChromaDB persistence; content-hash IDs make re-ingestion idempotent |
| `app/ingest.py` | Ingestion entry point |
| `app/retriever.py` | Top-k similarity search with a cached model and store |
| `app/generator.py` | Question rewriting, refusal threshold, grounded prompt, command-line chat |
| `app/config.py` | Paths, model names, chunk size, distance threshold |
| `eval/run_eval.py` | Retrieval, refusal and citation evaluation |

## Quick start

Requires Python 3.12+.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                 # add GOOGLE_API_KEY

# Put documents in data/docs/, then:
python -m app.ingest                                 # build / update the vector store
streamlit run ui.py                                  # chat in the browser
```

Run all commands from the project root.

Other entry points:

```bash
python -m app.generator                  # chat in the terminal
python -m app.retriever "your question"  # inspect the retrieved chunks
python -m eval.run_eval --no-llm         # retrieval evaluation only, no API calls
python -m eval.run_eval                  # full evaluation, calls Gemini
python -m eval.run_eval 3 7 --show       # selected case ids, print the replies
```

## Design decisions

- **Local multilingual embeddings (`intfloat/multilingual-e5-small`).** The corpus is Vietnamese, so a multilingual model is required. Running it locally means no API cost and no rate limits for retrieval. E5 is trained with asymmetric `passage:` / `query:` prefixes, so the wrapper adds them automatically.
- **Idempotent ingestion.** Each chunk ID is a SHA-1 hash of source, page and content, so re-running ingestion never duplicates data.
- **Page-level metadata from the start.** Citations depend on `source` and `page`, so the loader keeps them on every chunk.
- **Chunk size 800/80.** Three configurations (300/0, 800/80, 1500/300 characters) scored the same on the first 10-question test set, so 800/80 was picked because it keeps one full exam problem in a single chunk.
- **`k = 8`.** Broad and cross-document questions need chunks from several files.
- **Two layers of refusal.** A distance threshold (0.40) blocks clearly off-topic questions before the LLM; the prompt handles questions that are on topic but not answered by the documents.
- **Similarity search over MMR.** MMR pulled in off-topic chunks and dropped ones needed for multi-part questions.

## Evaluation

The test set in `eval/questions.json` has 28 cases: 10 single-source, 5 paraphrased, 6 cross-document and 7 out-of-scope. Retrieval counts as a hit only when **all** expected pages are in the top-k results.

| Metric | Result |
|---|---|
| Hit rate@3 (21 in-scope cases) | 16 / 21 |
| Hit rate@8 (21 in-scope cases) | 21 / 21 |

The full run also reports correct refusals, false refusals and valid citations.

**Caveat:** the set is small and the settings were tuned against this corpus, so the numbers show trends rather than general performance.

## Limitations

- **Scanned PDFs are not supported.** Files without extractable text cannot be ingested; OCR is out of scope.
- **Weak at whole-document questions.** Search returns only the closest chunks and ignores file names, so counting or listing everything in one file can fail.
- **No document removal.** The UI can add documents but not replace or delete them. To start over, delete `chroma_db/` and re-run ingestion.
- **Chat history is not saved.** Reloading the page clears it.
- **Single-user, local-only.** There is no authentication and no production deployment.

## Roadmap

- [x] Ingestion pipeline: load, chunk, embed, store
- [x] Top-k retrieval and automated hit-rate evaluation
- [x] Grounded generation with citations (Gemini)
- [x] Relevance threshold to refuse out-of-scope questions
- [x] Multi-turn question rewriting and streaming
- [x] Streamlit chat UI with source display and document upload
- [x] Larger evaluation set with out-of-scope cases
- [ ] Before/after tuning table
- [ ] Demo screenshot and clean-machine setup check
