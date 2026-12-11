# Tuần 2: Retrieval và Grounded Generation

## Tóm tắt

| Mục tiêu                              | Kết quả          |
| ------------------------------------- | ---------------- |
| Hit rate@3 (15 câu, có 5 câu diễn đạt lại) | 15/15, đều top-1 |
| Từ chối câu ngoài tài liệu            | 5/5              |
| Câu trả lời có trích nguồn            | Có, dạng `[file, trang]` |
| Chat nhiều lượt, streaming            | Có               |

Cấu hình chốt: `k = 8`, `max_distance = 0.40`, LLM `gemini-3.5-flash-lite`.

## Pipeline

```
câu hỏi
  -> rewrite()        câu tiếp nối -> câu độc lập (dùng 3 lượt gần nhất)
  -> search(k=8)      lấy 8 chunk gần nhất
  -> distance > 0.40? -> "Không tìm thấy trong tài liệu." (không gọi LLM)
  -> Gemini           chỉ dùng context, trích [file, trang]
  -> stream           in từng phần câu trả lời
```

| File               | Thay đổi                                                         |
| ------------------ | ---------------------------------------------------------------- |
| `app/generator.py` | Mới. Chat loop, rewrite, threshold, streaming, bắt lỗi API       |
| `app/retriever.py` | Thêm `search_mmr` để so sánh với similarity search               |
| `app/config.py`    | Thêm `llm_model`, `max_distance`                                 |
| `test/questions/`  | Thêm câu 11-15 (diễn đạt lại, không chép chữ trong đề)           |
| `PLAN.md`          | Đổi LLM từ Claude sang Gemini                                    |

## Chọn ngưỡng

Distance của chunk gần nhất (nhỏ hơn = giống hơn):

```
0.15      0.20      0.25      0.30      0.35      0.40      0.45
  |---------|---------|---------|---------|---------|---------|
  [====== trong tài liệu: 0.157 - 0.320 ======]
            [== ngoài, cùng chủ đề: 0.185 - 0.287 ==]
                                              [= ngoài, khác chủ đề: 0.353 - 0.438 =]
                                                        ^ ngưỡng 0.40
```

Hai nhóm "trong tài liệu" và "ngoài tài liệu, cùng chủ đề" chồng lên nhau, nên ngưỡng không tách được chúng. Hệ thống chặn theo 2 lớp:

| Lớp                  | Chặn                                      | Chi phí           |
| -------------------- | ----------------------------------------- | ----------------- |
| Ngưỡng 0.40          | Câu lạc đề hẳn (Pháp, phở)                | 0 lượt gọi LLM    |
| Prompt "chỉ dùng context" | Câu cùng chủ đề (TSP, Dijkstra, đề Nghệ An) | 1 lượt gọi LLM |

Không dùng 0.34 vì nó chặn nhầm câu hỏi trừu tượng có trong tài liệu (distance 0.376).

## Thử phá hệ thống

| Câu hỏi                                     | Loại      | Trước (k=4, 0.34)           | Sau (k=8, 0.40, prompt mới)        |
| ------------------------------------------- | --------- | --------------------------- | ---------------------------------- |
| bài này giải thế nào                        | Mơ hồ     | Đạt: từ chối                | Đạt                                |
| giới hạn n là bao nhiêu                     | Mơ hồ     | Sai: chỉ thấy 1 file        | Đạt: liệt kê theo từng bài, 3 file |
| Bài xếp phòng họp nằm trong file nào?       | Mơ hồ     | Đạt                         | Đạt                                |
| Hải Phòng và Quảng Ngãi, đề nào làm lâu hơn? | Ghép file | Sai: từ chối                | Sai: không kết luận "bằng nhau"    |
| Những đề nào thi năm 2025-2026?             | Ghép file | Sai: bịa, thiếu Tuyên Quang | Một phần: đủ đề, còn tính nhầm AlgoCore |
| Bài nào về khoảng thời gian không chồng nhau? | Ghép file | Sai: ngưỡng chặn nhầm     | Đạt                                |
| Số đặc biệt là gì?                          | Mâu thuẫn | Đạt                         | Đạt (Tuyên Quang là "bội số đặc biệt", khái niệm khác) |
| Thời gian làm bài là bao nhiêu phút?        | Mâu thuẫn | Sai: chỉ "150 phút"         | Đạt: liệt kê theo đề, có Bắc Giang 120 |

Tổng: 3/8 đạt trước khi sửa, 6/8 đạt sau khi sửa (thêm 1 câu đạt một phần).

## Các thay đổi đã thử

| Thay đổi                                     | Kết quả     | Lý do                                                  |
| -------------------------------------------- | ----------- | ------------------------------------------------------ |
| k: 4 -> 8                                    | Giữ         | Câu hỏi chung chung cần chunk từ nhiều file            |
| Ngưỡng: 0.34 -> 0.40                         | Giữ         | Hết chặn nhầm câu trừu tượng; prompt vẫn chặn câu ngoài |
| Prompt: liệt kê riêng từng tài liệu, trả lời một phần nếu thiếu | Giữ | Hết gộp nhiều đề thành một đáp án            |
| Prompt: "không suy đoán"                     | Bỏ          | Từ chối quá tay, hỏng 3 câu đang đúng                  |
| MMR thay similarity search                   | Bỏ          | Kéo chunk lạc đề, mất chunk cần cho câu ghép           |

## Phát hiện

| Vấn đề                         | Nguyên nhân                                         | Xử lý                                   |
| ------------------------------ | --------------------------------------------------- | --------------------------------------- |
| Mỗi lần chạy chờ khoảng 20s    | Nạp model 20.7s; tìm kiếm chỉ 0.02-0.17s            | Chat loop: nạp 1 lần, hỏi nhiều câu      |
| Câu "chia hết n" ra sai đề     | Đề Bắc Giang có bài tên "Chia hết"; câu hỏi mơ hồ   | Không sửa: lỗi ở câu hỏi, không ở retrieval |
| In ra list khối thay vì chữ    | Gemini 3 trả `content` dạng list, kèm `signature`   | Dùng `.text`                             |
| Số trang lệch 1                | Loader đánh số trang từ 0                           | Cộng 1 khi hiển thị                      |
| Crash khi Gemini báo 503       | Gói free hay quá tải                                | `try/except` trong chat loop             |

## Ghi chú cuối tuần

- **`k` và ngưỡng:** k = 8, ngưỡng 0.40. Ngưỡng chỉ lọc câu lạc đề hẳn; câu cùng chủ đề do prompt chặn.
- **Một câu bot từng bịa:** "Những đề nào thi năm 2025-2026?". Bot coi AlgoCore 2026 và một bài lẻ là đề thi, bỏ sót Tuyên Quang. Sửa bằng k=8 và prompt liệt kê theo tài liệu; AlgoCore vẫn còn bị nhầm.
- **"Chạy được" khác "đáng tin":** eval tuần 1 đạt 10/10, nhưng câu mơ hồ và câu ghép làm hỏng 5/8. Mỗi lần đổi prompt hay tham số phải đo lại, vì sửa chỗ này có thể làm hỏng chỗ khác.

## Tự kiểm tra

1. **Khi nào MMR tốt hơn top-k?** Khi kho có nhiều chunk trùng ý và câu hỏi cần nhiều nguồn. Kho này ít trùng (44 chunk), nên MMR không giúp.
2. **Vì sao không đặt `k` thật lớn?** Tốn token và quota, thêm chunk nhiễu khiến LLM dễ trộn sai, trả lời chậm hơn.
3. **Sai do tìm hay do prompt?** Xem chunk được tìm về trước. Không có chunk đúng thì lỗi retrieval; có mà vẫn sai thì lỗi prompt. Ví dụ: "Bài xếp phòng họp ở đề nào" có chunk đúng ở top-1 (0.225) nhưng vẫn bị từ chối, nên lỗi ở prompt.

## Tuần 3

- Chuyển câu hỏi sang `eval/questions.json` (20-30 câu, có đáp án), thêm câu ngoài tài liệu và câu ghép.
- Mở rộng `run_eval.py`: tỷ lệ từ chối đúng, tỷ lệ nguồn hợp lệ.
- Xử lý 2 lỗi còn lại: AlgoCore bị tính là đề thi, câu so sánh "đề nào lâu hơn".
- Giao diện Streamlit, README, demo.
