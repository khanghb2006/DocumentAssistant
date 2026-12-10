# Tìm đoạn liên tiếp dài nhất trong xâu chỉ gồm A và B sao cho số chữ A bằng số chữ B

## [0.255] HSG9_002.pdf - trang 1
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

## [0.260] HSG9_002.pdf - trang 1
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

## [0.265] HaiPhong2025.pdf - trang 2
Kỳ Thi HSG Thành Phố Cấp THCS
Năm học 2024 – 2025 Môn: Tin học
Bài 2
Cho một xâu S chỉ gồm các ký tự chữ cái trong bảng chữ cái tiếng Anh và các chữ số từ “0”
đến “9”. Một số trong xâu S được định nghĩa là một ký tự chữ số hoặc là các kí tự số liên
tiếp và không bao gồm các chữ số “0” không có nghĩa.
Ví dụ với xâu S = “05aAb21bc3956cDe488a” các số có trong xâu là: 5; 21; 3956; 488.
Yêu cầu: Cho xâu S chỉ gồm các kí tự chữ cái tiếng Anh và các chữ số. Hãy viết chương
trình tìm số chính phương lớn nhất có trong xâu S.
Input
Dữ liệu vào từ tệp văn bản BAI2.INP gồm xâu S chỉ chứa các ký tự chữ cái trong bảng
chữ cái tiếng Anh và chữ số (dữ liệu đảm bảo xâu S có không quá 18 chữ số có nghĩa liền
nhau và độ dài xâu không quá 105 ký tự).
Output

Kết quả: Đúng (top-1)