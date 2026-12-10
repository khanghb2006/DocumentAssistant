# Tìm đoạn liên tiếp dài nhất trong xâu chỉ gồm A và B sao cho số chữ A bằng số chữ B

## [0.262] HSG9_002.pdf - trang 1
Trang 2/3  
BÀI 3. (5.0 điểm) 
Trong chuyến thám hiểm đến hành tinh Golden, nhóm bạn Nô-bi-ta vô tình khám 
phá một căn hầm bí mật, họ buộc phải nhập mật mã mới mở được cánh cửa. Trên cửa có 
khắc một đoạn mật mã S chỉ gồm hai loại ký tự là 'A' và 'B'. Nô-bi-ta phát hiện thấy một 
phiến đá viết hướng dẫn cách duy nhất để mở cánh cửa, đó là phải tìm được độ dài của 
đoạn chữ cân bằng hoàn hảo dài nhất của S. Một đoạn chữ liên tiếp được đánh giá là cân 
bằng hoàn hảo nếu số lượng ký tự 'A' trong đoạn đó bằng chính xác số lượng ký tự 'B'. 
Do đoạn mật mã rất dài nên các bạn giúp đỡ nhóm Nô-bi-ta hoàn thành nhiệm vụ trên. 
Yêu cầu: Hãy tìm và in ra độ dài của đoạn chữ cân bằng hoàn hảo dài nhất trong 
đoạn mật mã S. 
Dữ liệu vào: Từ tệp văn bản BAI3.INP gồm một xâu S (chỉ gồm hai loại ký tự 'A' và 
'B'). Độ dài của S không vượt quá 106. 
Dữ liệu ra: Ghi ra tệp văn bản BAI3.OUT số nguyên duy nhất là độ dài của đoạn chữ 
cân bằng hoàn hảo dài nhất tìm được. In ra 0 nếu S không có đoạn cân bằng hoàn hảo. 
Ví dụ: 
 
BAI3.INP BAI3.OUT Giải thích 
AABABB 6 Xâu 'AABABB' có 3 ký tự 'A' và 3 ký 
tự 'B', nên đoạn chữ cân bằng hoàn 
hảo dài nhất là 6. 
AAB 2 Đoạn chữ cân bằng hoàn hảo dài nhất 
là 'AB', có độ dài 2. 
Ràng buộc: 
• Subtask 1 (50% số điểm): Độ dài xâu S ≤ 103; 
• Subtask 2 (50% số điểm): Độ dài xâu S ≤ 106. 
BÀI 4. (5.0 điểm) 
Trong tựa game chiến thuật "Đế Chế Cổ Đại", bạn đóng vai một vị tướng quân

## [0.275] HSG9_002.pdf - trang 0
Trang 1/3  
 
SỞ GIÁO DỤC VÀ ĐÀO TẠO 
QUẢNG NGÃI 
 
ĐỀ CHÍNH THỨC 
(Đề thi có 03 trang) 
KỲ THI CHỌN HỌC SINH GIỎI CẤP TỈNH LỚP 9 
NĂM HỌC 2025-2026 
Ngày thi: 27/3/2026 
Môn thi: Tin học 
Thời gian làm bài: 150 phút 
TỔNG QUAN ĐỀ THI 
 
Tên bài File chương trình File dữ liệu vào File dữ liệu ra Thời gian chạy tối đa 
Bài 1 BAI1.* BAI1.INP BAI1.OUT 1 giây 
Bài 2 BAI2.* BAI2.INP BAI2.OUT 1 giây 
Bài 3 BAI3.* BAI3.INP BAI3.OUT 1 giây 
Bài 4 BAI4.* BAI4.INP BAI4.OUT 1 giây 
(Dấu * được thay thế bởi PY hoặc CPP của ngôn ngữ lập trình được sử dụng tương 
ứng là Python hoặc C++) 
Lập trình giải các bài toán sau: 
Bài 1. (5,0 điểm) 
Cho số nguyên dương N (0 < N ≤ 2 × 109). 
Yêu cầu: Tính tổng bình phương các chữ số của N. 
Dữ liệu vào: Từ tệp văn bản BAI1.INP gồm một số nguyên dương N. 
Dữ liệu ra: Ghi ra tệp văn bản BAI1.OUT số nguyên duy nhất là kết quả tìm được. 
Ví dụ: 
 
BAI1.INP BAI1.OUT 
12 5 
Bài 2. (5,0 điểm) 
An muốn cắt sợi dây có chiều dài N mét thành ba đoạn dây có chiều dài mỗi 
đoạn là số nguyên dương (đơn vị mét) sao cho ba đoạn dây này là ba cạnh của một 
tam giác cân có cạnh đáy lớn hơn cạnh bên. 
Tam giác cân là tam giác có hai cạnh bên bằng nhau, cạnh còn lại gọi là cạnh đáy. 
Yêu cầu: Em hãy giúp An tính có bao nhiêu cách cắt sợi dây này. 
Dữ liệu vào: Từ tệp văn bản BAI2.INP gồm một số nguyên dương N (0 < N ≤ 1016). 
Dữ liệu ra: Ghi ra tệp văn bản BAI2.OUT số nguyên duy nhất là số cách cắt sợi dây 
theo yêu cầu. Nếu không thỏa mãn, in ra 0. 
Ví dụ:

## [0.286] HSG_005.pdf - trang 0
Trang 1 
 
SỞ GIÁO DỤC VÀ ĐÀO TẠO 
BẮC GIANG 
 
ĐỀ THI CHÍNH THỨC 
(Đề thi có 03 trang) 
ĐỀ THI CHỌN HỌC SINH GIỎI VĂN HOÁ CẤP TỈNH 
NĂM HỌC 2024 - 2025 
MÔN THI: TIN HỌC - THCS 
Ngày thi: 18/01/2025 
Thời gian làm bài 120 phút, không kể thời gian giao đề 
 
TỔNG QUAN VỀ ĐỀ THI 
Tên bài Tên tệp chương trình Tên tệp dữ liệu vào Tên tệp kết quả Điểm 
Bài 1. Chia hết CHIAHET.* CHIAHET.INP CHIAHET.OUT 6,0 
Bài 2. Số có 3 ước TNUM.* TNUM.INP TNUM.OUT 6,0 
Bài 3. Cặp số bằng nhau CAPSO.* CAPSO.INP CAPSO.OUT 4,0 
Bài 4. Chia quà CHIAQUA.* CHIAQUA.INP CHIAQUA.OUT 4,0 
Chú ý: Dấu * được thay thế bởi pas, cpp hoặc py của ngôn ngữ lập trình được sử dụng 
(Pascal, Free Pascal, C++ hoặc Python) 
Bài 1 (6 điểm). Chia hết 
 Cho số nguyên dương N và hai số nguyên tố A, B. Hỏi có bao nhiêu số không lớn hơn 
N chỉ chia hết cho A hoặc B? 
Dữ liệu: Vào từ tệp văn bản CHIAHET.INP gồm:  
- Dòng 1 ghi số nguyên dương N; 
- Dòng 2 ghi 2 số nguyên tố A, B. 
Kết quả: Ghi ra tệp văn bản CHIAHET.OUT một số là kết quả của bài toán. 
Ví dụ:  
CHIAHET.INP CHIAHET.OUT Giải thích 
10 
2 3 
6 Các số chia hết cho 2 là 2, 4, 6, 8, 10. 
Các số chia hết cho 3 là 3, 6, 9. 
Các số chỉ chia hết cho 2 hoặc 3 là 2, 3, 4, 
8, 9, 10 (6 số). Số 6 chia hết cho cả 2 và 3. 
Giới hạn: 
 Subtask 1: Có 36 test (90%) tương ứng 5,4 điểm với N≤106, A, B<N; 
 Subtask 2: Có 4 test (10%) tương ứng với 0,6 điểm với 106<N≤109, A, B<N. 
Bài 2 (6 điểm). Số có 3 ước

Kết quả: Đúng (top-1)