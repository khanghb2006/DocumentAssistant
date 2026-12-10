# Tuần 1: Ingest (chunking + embedding)

## Đã làm

```
data/docs/*.pdf -> load (theo trang) -> chunk -> embed (multilingual-e5-small) -> Chroma (chroma_db/)
câu hỏi -> embed -> similarity search top-k -> chunk + file + trang
```

| File                | Việc                                                  |
| ------------------- | ----------------------------------------------------- |
| `app/loaders.py`    | Đọc PDF/MD/TXT, giữ metadata `source`, `page`         |
| `app/chunking.py`   | `RecursiveCharacterTextSplitter`                      |
| `app/embeddings.py` | e5 + tiền tố `passage:` / `query:`                    |
| `app/store.py`      | Chroma, id = hash nội dung (chạy lại không nạp trùng) |
| `app/ingest.py`     | `python -m app.ingest`                                |
| `app/retriever.py`  | `python -m app.retriever "câu hỏi"`                   |
| `eval/run_eval.py`  | Chấm tự động 10 câu trong `test/questions/`           |

## Kết quả

| chunk_size | overlap | Số chunk | Hit rate@3 |
| ---------- | ------- | -------- | ---------- |
| 300        | 0       | 111/11   | 10/10      |
| **800**    | **80**  | \_\_\_   | **10/10**  |
| 1500       | 300     | 30/30    | 10/10      |

**Chọn: 800 / 80.** Cả 3 cấu hình cùng điểm, nên chọn mức giữa: đủ chứa trọn một đề bài, ít chunk hơn 300.

## Phát hiện

- **5/10 PDF là bản scan, không trích được chữ:** `AnGiang`, `HaiPhong2627`, `HG9_006`, `HSG9_001`, `TS10_ĐHSPHN(2025)`. Chúng không có trong kho. Cần OCR (ngoài phạm vi).
- **Bộ câu hỏi quá dễ:** câu hỏi bám sát chữ trong đề, chỉ 5 file. Cả 3 cấu hình đều 10/10 nên chưa phân biệt được cấu hình nào tốt hơn.
- **Tải model mỗi lần search rất chậm:** đã sửa bằng `lru_cache` trong `retriever.py`.

## Ghi chú cuối tuần

- Cấu hình chunk: 800 / 80, vì một đề bài trọn vẹn nằm gọn trong một chunk.
- Số câu đúng trong top-3: 10/10.
- Chunk "dở" nhất: trang PDF scan, không có chữ nên không tạo được chunk nào.

## Tuần 2

- Thêm câu hỏi khó hơn: diễn đạt khác đề, hỏi chéo nhiều file, câu ngoài tài liệu.
- `generator.py`: Gemini trả lời có trích `[file, trang]`.
- Ngưỡng điểm để từ chối câu hỏi ngoài tài liệu.
