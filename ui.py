"""Streamlit chat UI. Run from the project root: streamlit run ui.py"""

import re
from pathlib import Path

import streamlit as st

from app.chunking import split_documents
from app.config import settings
from app.generator import NOT_FOUND, answer, rewrite
from app.loaders import _LOADERS
from app.retriever import get_store, search
from app.store import add_chunks

# Must match the default k of answer(), so the sources shown are the ones the LLM saw
TOP_K = 8
USER_AVATAR = ":material/person:"
BOT_AVATAR = ":material/auto_awesome:"


def find_sources(question: str, reply: str) -> list[tuple[str, str]]:
    # Returns (label, text) of the cited pages, or every retrieved page if none matches
    if reply.strip() == NOT_FOUND:
        return []
    pages: dict[str, str] = {}
    for doc, _ in search(question, TOP_K):
        label = f"{Path(doc.metadata['source']).name}, trang {doc.metadata.get('page', 0) + 1}"
        pages.setdefault(label, doc.page_content)
    # (?!\d) stops "trang 1" from matching "trang 12"
    cited = [p for p in pages.items() if re.search(re.escape(p[0]) + r"(?!\d)", reply)]
    return cited or list(pages.items())


def show_sources(sources: list[tuple[str, str]]) -> None:
    if not sources:
        return
    with st.expander(f"Nguồn tham khảo ({len(sources)})", icon=":material/menu_book:"):
        for label, text in sources:
            st.markdown(f"**{label}**")
            st.text(text)  # raw PDF text, do not render as markdown


def ingest_upload(file) -> None:
    # Path(...).name drops any directory part sent by the browser
    path = settings.docs_dir / Path(file.name).name
    if path.exists():
        # ponytail: no replace/delete, old chunks would stay in the store
        st.warning(f"{path.name} đã có sẵn, bỏ qua.")
        return
    try:
        path.write_bytes(file.getvalue())
        docs = _LOADERS[path.suffix.lower()](path).load()
        chunks = split_documents(docs, settings.chunk_size, settings.chunk_overlap)
        if not chunks:
            raise ValueError("không đọc được chữ nào (PDF scan?)")
        added = add_chunks(get_store(), chunks)
        st.success(f"{path.name}: đã nạp {added} đoạn.")
    except Exception as e:
        path.unlink(missing_ok=True)  # allow uploading the same file again
        st.error(f"Không nạp được {path.name}: {e}")


st.set_page_config(page_title="Document Assistant", page_icon=BOT_AVATAR)
turns = st.session_state.setdefault("turns", [])
settings.docs_dir.mkdir(parents=True, exist_ok=True)

with st.spinner("Đang tải mô hình..."):
    get_store()

with st.sidebar:
    if st.button("Cuộc trò chuyện mới", icon=":material/add_comment:", width="stretch"):
        turns.clear()

    st.subheader("Thêm tài liệu")
    files = st.file_uploader(
        "Thêm tài liệu",
        type=[s.lstrip(".") for s in _LOADERS],
        accept_multiple_files=True,
        label_visibility="collapsed",
    )
    if st.button("Nạp vào kho", type="primary", width="stretch", disabled=not files):
        with st.spinner("Đang xử lý..."):
            for f in files:
                ingest_upload(f)

    names = sorted(p.name for p in settings.docs_dir.iterdir() if p.suffix.lower() in _LOADERS)
    st.subheader(f"Tài liệu ({len(names)})")
    # A file on disk is searchable only if the store has chunks from it (scanned PDFs have none)
    metadatas = get_store().get(include=["metadatas"])["metadatas"]
    indexed = {Path(m["source"]).name for m in metadatas}
    for name in names:
        if name in indexed:
            st.caption(f":material/description: {name}")
        else:
            st.caption(f":orange[:material/warning: {name} (chưa tìm kiếm được)]")
    if set(names) - indexed:
        st.caption("File có cảnh báo chưa được nạp, hoặc là PDF scan không có chữ.")

st.title("Document Assistant")
if not turns:
    st.caption("Hỏi bất cứ điều gì về tài liệu của bạn. Câu trả lời luôn kèm nguồn.")

for turn in turns:
    st.chat_message("user", avatar=USER_AVATAR).markdown(turn["question"])
    with st.chat_message("assistant", avatar=BOT_AVATAR):
        st.markdown(turn["reply"])
        show_sources(turn["sources"])

if question := st.chat_input("Nhập câu hỏi..."):
    st.chat_message("user", avatar=USER_AVATAR).markdown(question)
    with st.chat_message("assistant", avatar=BOT_AVATAR):
        try:
            with st.spinner("Đang tìm trong tài liệu..."):
                standalone = rewrite(question, [(t["question"], t["reply"]) for t in turns])
            if standalone != question:
                st.caption(f"Đang tìm: {standalone}")
            reply = st.write_stream(answer(standalone, TOP_K))
            sources = find_sources(standalone, reply)
            show_sources(sources)
            turns.append({"question": question, "reply": reply, "sources": sources})
        except Exception as e:
            st.error(f"Có lỗi (có thể hết quota Gemini): {e}")