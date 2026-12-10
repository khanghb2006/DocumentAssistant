# PLAN: RAG-based Document Assistant (3 tuần)

Chatbot trả lời câu hỏi dựa trên PDF và tài liệu nội bộ. Mục tiêu chính là **học** năm kỹ năng: document chunking, embedding, vector search, retrieval, grounded generation.

---

## 1. Phạm vi

**Làm:**
- Nạp PDF, .md, .txt vào kho tri thức
- Hỏi đáp có trích nguồn (tên file, số trang)
- Từ chối trả lời khi tài liệu không có thông tin
- Giao diện chat đơn giản
- Bộ đánh giá nhỏ đo chất lượng retrieval và câu trả lời

**Không làm:** đăng nhập/phân quyền, OCR PDF scan, fine-tune, triển khai production.

**Xong khi:**
- Hỏi được tài liệu của mình, câu trả lời có nguồn
- Hỏi ngoài tài liệu thì bot nói "không tìm thấy"
- Có số liệu eval và README có hướng dẫn chạy

## 2. Pipeline

```
INGEST (chạy 1 lần / khi có tài liệu mới)
 PDF/MD/TXT -> load -> chunk -> embed -> lưu Chroma (kèm metadata: file, trang)

QUERY (mỗi câu hỏi)
 câu hỏi -> embed -> vector search top-k -> (lọc ngưỡng) -> ghép prompt -> Claude -> câu trả lời + nguồn
```

## 3. Tech stack

| Phần | Chọn | Ghi chú |
|---|---|---|
| Ngôn ngữ | Python 3.11+ | |
| Orchestration | LangChain | `langchain`, `langchain-text-splitters`, `langchain-community`, `langchain-chroma`, `langchain-anthropic` |
| Vector DB | Chroma | lưu local, không cần dựng server |
| LLM | Gemini API (gói free) | model `gemini-3.5-flash-lite`, thư viện `langchain-google-genai` |
| **Embedding** | model local (sentence-transformers) | **Claude API không có embedding.** Chọn model đa ngôn ngữ nếu tài liệu có tiếng Việt, ví dụ họ `multilingual-e5` hoặc `bge-m3`. Cần `langchain-huggingface` |
| Giao diện | Streamlit | nhanh, ít code |
| Test | pytest | |

Kiểm tra tài liệu chính thức của từng thư viện khi cài, vì API LangChain đổi khá thường xuyên.

## 4. Cấu trúc thư mục

```
rag-doc-assistant/
├─ app/
│  ├─ ingest.py       # load + chunk + embed + lưu Chroma
│  ├─ retriever.py    # search, lọc ngưỡng
│  ├─ generator.py    # prompt + gọi Claude
│  ├─ chain.py        # nối retriever + generator
│  └─ config.py
├─ data/docs/         # tài liệu đầu vào
├─ eval/
│  ├─ questions.json  # câu hỏi + đáp án đúng + nguồn đúng
│  └─ run_eval.py
├─ ui.py              # Streamlit
├─ tests/
├─ .env.example
├─ PLAN.md
└─ README.md
```

---

## 5. Tuần 1: Ingest (chunking và embedding)

**Mục tiêu:** nạp tài liệu vào Chroma, tìm kiếm được bằng tay.

**Công việc**
- Ngày 1: Dựng repo, venv, `.env`. Chuẩn bị 5-10 tài liệu thật (PDF môn học, tài liệu kỹ thuật). Gọi thử Claude API một câu.
- Ngày 2: **Bản tay trước:** viết script nhỏ 4 chunk tự gõ, tự embed bằng model local, tự tính cosine, in ra chunk giống câu hỏi nhất. Chưa dùng LangChain. Mục đích: thấy cơ chế trước khi có framework che.
- Ngày 3: Load tài liệu bằng LangChain loader (PDF theo trang, giữ metadata `source`, `page`). Chunk bằng `RecursiveCharacterTextSplitter`.
- Ngày 4: Thử nghiệm chunking: thử 3 cỡ chunk (ví dụ 300, 800, 1500 ký tự) và overlap (0, 10%, 20%). In vài chunk ra xem có bị cắt giữa ý không.
- Ngày 5: Embed và lưu vào Chroma (persist ra đĩa). Viết lệnh `python -m app.ingest` chạy lại được, không nạp trùng. Thử `similarity_search` với 10 câu hỏi và xem kết quả.
- Cuối tuần: dọn code, viết tổng kết tuần.

**Sản phẩm:** kho Chroma có dữ liệu; script tìm kiếm in ra top-k chunk kèm file và trang.

**Xong khi:** 10 câu hỏi thử, ít nhất 7 câu có chunk đúng trong top-3 (đánh giá bằng mắt).

### Tuần 1: học được gì
- **Chunking:** chunk to thì nhiễu, chunk nhỏ thì mất ngữ cảnh. Overlap giúp không cắt đứt ý. Metadata (file, trang) là thứ cho phép trích nguồn sau này.
- **Embedding:** biến văn bản thành vector sao cho nghĩa gần thì vector gần. Hai câu khác từ nhưng cùng nghĩa vẫn gần nhau. Cùng một model phải dùng cho cả tài liệu và câu hỏi.

Tự kiểm tra:
1. Vì sao không thể embed cả cuốn sách thành một vector?
2. Đổi cỡ chunk từ 300 lên 1500 thì kết quả tìm kiếm đổi thế nào, vì sao?
3. Điều gì hỏng nếu embed tài liệu bằng model A, embed câu hỏi bằng model B?

Ghi vào cuối tuần:
- Cấu hình chunk chọn (cỡ, overlap) và lý do: ______
- Số câu đúng trong top-3 trên 10 câu: ______
- Chunk "dở" nhất tìm thấy và vì sao dở: ______

---

## 6. Tuần 2: Retrieval và Grounded Generation

**Mục tiêu:** hỏi đáp end-to-end, có trích nguồn, biết từ chối.

**Công việc**
- Ngày 1: Làm `retriever.py`. So sánh `similarity_search` và MMR (đa dạng hóa kết quả). Thử `k` = 2, 4, 8. Lấy điểm tương đồng và đặt ngưỡng.
- Ngày 2: Làm `generator.py`: system prompt "chỉ dùng tài liệu", mỗi ý ghi `[file, trang]`. Gọi Claude bằng `langchain-anthropic`.
- Ngày 3: Xử lý "không biết": nếu không chunk nào qua ngưỡng, trả "không tìm thấy trong tài liệu" mà không gọi LLM. Thử các câu hỏi ngoài tài liệu.
- Ngày 4: Hội thoại nhiều lượt: viết lại câu hỏi tiếp nối ("còn cái thứ hai thì sao?") thành câu hỏi độc lập trước khi tìm kiếm. Thêm streaming câu trả lời.
- Ngày 5: Thử phá hệ thống: câu hỏi mơ hồ, câu hỏi cần ghép hai tài liệu, câu hỏi tài liệu có thông tin mâu thuẫn. Ghi lại lỗi và sửa prompt hoặc tham số.
- Cuối tuần: dọn code, viết tổng kết tuần.

**Sản phẩm:** chạy được trong terminal: hỏi, nhận câu trả lời có nguồn; hỏi ngoài tài liệu thì từ chối.

**Xong khi:** 5 câu hỏi ngoài tài liệu đều bị từ chối đúng; câu hỏi trong tài liệu đều có nguồn hợp lệ.

### Tuần 2: học được gì
- **Vector search và retrieval:** top-k, ngưỡng, MMR. Retrieval quyết định phần lớn chất lượng cuối cùng.
- **Grounded generation:** ép model chỉ dựa trên ngữ cảnh đưa vào, bắt trích nguồn, cho phép nói "không biết". Đây là cách giảm hallucination.
- **Debug RAG:** khi trả lời sai, luôn xem chunk được tìm về trước. Sai ở retrieval hay ở generation?

Tự kiểm tra:
1. Khi nào MMR tốt hơn top-k thuần?
2. Vì sao không nên đặt `k` thật lớn "cho chắc"?
3. Khi bot trả lời sai, làm sao biết lỗi do tìm sai hay do prompt?

Ghi vào cuối tuần:
- Giá trị `k` và ngưỡng chọn: ______
- Một câu bot từng bịa và cách đã sửa: ______
- Điều khác biệt giữa "chạy được" và "trả lời đáng tin": ______

---

## 7. Tuần 3: Giao diện, đánh giá, đóng gói

**Mục tiêu:** có số liệu chất lượng và một sản phẩm đưa người khác dùng thử được.

**Công việc**
- Ngày 1: Làm `eval/questions.json`: 20-30 câu hỏi, mỗi câu có đáp án đúng và nguồn đúng; thêm 5 câu ngoài tài liệu.
- Ngày 2: Viết `run_eval.py`. Chỉ số: **hit rate@k** (nguồn đúng có nằm trong top-k không), tỷ lệ từ chối đúng, tỷ lệ câu trả lời có nguồn hợp lệ. Có thể thêm bước dùng Claude làm "giám khảo" chấm câu trả lời có đúng với đáp án không, nhưng ghi rõ giới hạn.
- Ngày 3: Dùng kết quả eval để chỉnh: so sánh 2-3 cấu hình (cỡ chunk, k, ngưỡng), ghi bảng trước/sau.
- Ngày 4: Giao diện Streamlit: khung chat, hiện nguồn dưới mỗi câu trả lời, nút nạp thêm tài liệu. Xử lý lỗi (hết quota, file hỏng).
- Ngày 5: README, sơ đồ pipeline, ảnh/GIF demo, kiểm tra chạy từ máy sạch.
- Cuối tuần: tổng kết cả project.

**Sản phẩm:** repo hoàn chỉnh, bảng eval, README.

**Xong khi:** người khác làm theo README, chạy được trong dưới 10 phút.

### Tuần 3: học được gì
- **Đánh giá RAG:** tách đánh giá retrieval (tìm đúng chưa) và generation (trả lời đúng chưa). Không có eval thì chỉnh tham số chỉ là đoán.
- **Hạn chế của eval nhỏ:** 25 câu cho xu hướng, không cho kết luận chắc chắn.
- **Độ bền hệ thống:** xử lý lỗi API, file hỏng, đầu vào bất thường.

Tự kiểm tra:
1. Hit rate cao nhưng câu trả lời vẫn sai, nghĩa là lỗi ở đâu?
2. Dùng LLM làm giám khảo có thiên lệch gì?
3. Nếu có 1000 tài liệu thay vì 10, phần nào của hệ thống sẽ chậm hoặc kém đi trước?

Ghi vào cuối tuần:
- Số liệu eval cuối (hit rate, từ chối đúng): ______
- Thay đổi cho cải thiện nhiều nhất: ______
- Nếu có thêm 2 tuần, sẽ làm gì (ví dụ hybrid search, reranking): ______

---

## 8. Rủi ro

| Rủi ro | Cách xử lý |
|---|---|
| PDF trích văn bản lỗi (cột, bảng, font) | Kiểm tra văn bản sau khi load; chọn tài liệu sạch trước |
| Embedding tiếng Việt kém | Dùng model đa ngôn ngữ; so sánh với model khác trên cùng bộ câu hỏi |
| LangChain đổi API | Ghim phiên bản trong `requirements.txt`, đọc docs đúng bản |
| Hiểu nông vì framework che mất bước | Làm bản tay ngày 2 tuần 1; khi lỗi, in chunk và prompt ra xem |
| Scope phình ra | Ý mới ghi vào "Hướng phát triển", không làm trong 3 tuần |

## 9. Checklist hồ sơ

- [ ] README: mô tả, sơ đồ pipeline, GIF demo, cách chạy
- [ ] Bảng eval trước/sau khi chỉnh
- [ ] Mục "Quyết định thiết kế" (vì sao chọn cỡ chunk, model embedding, ngưỡng)
- [ ] Mục "Hạn chế và hướng phát triển"
- [ ] Bullet CV: "Xây pipeline RAG (chunking, embedding, vector search, grounded generation) trên Chroma + Claude; đạt ___% hit rate@4 và ___% từ chối đúng trên bộ ___ câu hỏi đánh giá."

## 10. Quy tắc làm việc

- Commit nhỏ, thường xuyên.
- Cuối tuần điền phần "học được gì" rồi mới sang tuần sau.
- Mỗi lỗi mất hơn 1 giờ, ghi nguyên nhân vào nhật ký.
- Dùng AI hỗ trợ code thì tự đọc và giải thích được từng đoạn trước khi commit.
