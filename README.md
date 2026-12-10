# RAG Document Assistant

A retrieval-augmented question-answering system over PDF, Markdown and text documents. Answers come from retrieved passages and cite their source as `[file, page]`.

> **Status:** Week 1 of 3 is complete (ingestion, retrieval and retrieval evaluation). Grounded generation, refusal handling and the chat UI are in progress. See [Roadmap](#roadmap).

## Architecture

```
INGEST   PDF / MD / TXT -> load (per page) -> chunk -> embed -> ChromaDB (persisted, with source + page)
QUERY    question -> embed -> top-k similarity search -> [threshold -> grounded prompt -> LLM] -> answer + citations
```

| Module | Responsibility |
|---|---|
| `app/loaders.py` | Loads PDF/MD/TXT and keeps `source` and `page` metadata |
| `app/chunking.py` | Recursive character splitting with overlap |
| `app/embeddings.py` | `multilingual-e5` embeddings with the required `passage:` / `query:` prefixes |
| `app/store.py` | ChromaDB persistence; content-hash IDs make re-ingestion idempotent |
| `app/ingest.py` | Ingestion entry point |
| `app/retriever.py` | Top-k similarity search with a cached model and store |
| `eval/run_eval.py` | Automated retrieval evaluation (hit rate@k) |

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                 # add GOOGLE_API_KEY (needed for generation only)

# Put documents in data/docs/, then:
python -m app.ingest                                 # build / update the vector store
python -m app.retriever "your question"              # inspect the top-k retrieved chunks
python -m eval.run_eval                              # run the retrieval evaluation
```

## Design decisions

- **Local multilingual embeddings (`intfloat/multilingual-e5-small`).** The corpus is Vietnamese, so a multilingual model is required. Running it locally means no API cost and no rate limits during experiments. E5 is trained with asymmetric `passage:` / `query:` prefixes, so the wrapper adds them automatically.
- **Idempotent ingestion.** Each chunk ID is a SHA-1 hash of source, page and content, so re-running ingestion never duplicates data.
- **Page-level metadata from the start.** Citations depend on `source` and `page`, so the loader keeps them on every chunk.
- **Chunk size chosen by experiment.** Three configurations were compared: 300/0, 800/80 and 1500/300 characters. All scored the same on the current test set, so 800/80 was picked because it keeps one full exam problem in a single chunk. Values live in `app/config.py`.
- **Evaluation before tuning.** Each test case lists the expected source file and page, and `run_eval.py` checks whether that page appears in the top-k results. This separates retrieval quality from generation quality.

## Evaluation

| Metric | Result |
|---|---|
| Hit rate@3 (retrieval) | 10 / 10 |

**Caveat:** the current 10 questions closely mirror the source wording and cover only 5 documents, so they cannot tell the chunking configurations apart. Harder questions (paraphrased, cross-document, out-of-scope) are planned.

## Limitations

- **Scanned PDFs are not supported.** Half of the sample corpus had no extractable text. OCR is out of scope.
- **The evaluation set is small and easy.** It shows trends, not statistically reliable conclusions.
- **Single-user, local-only.** There is no authentication and no production deployment.

## Roadmap

- [x] Ingestion pipeline: load, chunk, embed, store
- [x] Top-k retrieval and automated hit-rate evaluation
- [ ] Grounded generation with `[file, page]` citations (Gemini)
- [ ] Relevance threshold: refuse out-of-scope questions without calling the LLM
- [ ] Multi-turn question rewriting and streaming
- [ ] Streamlit chat UI with source display and document upload
- [ ] Larger evaluation set (20–30 questions plus out-of-scope cases) and a before/after tuning table
