# Tìm số chính phương lớn nhất xuất hiện trong một xâu gồm chữ cái và chữ số

## [0.213] HaiPhong2025.pdf - trang 2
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
Kết quả ghi ra tệp văn bản BAI2.OUT số chính phương lớn nhất tìm được hoặc số −1 nếu
không tìm được số chính phương nào.
Subtasks
• 30% số điểm: Xâu S có độ dài không quá 250 ký tự;
• 30% số điểm: Xâu S có độ dài không quá 103 ký tự;
• 40% số điểm: Theo dữ liệu đề bài.
Sample Input 1 Sample Output 1
aBc2144gHf81Dgf09gf 81
Sample Input 2 Sample Output 2
dGaf21eac056Ude00132aV -1
Notes
Test 1: Các số có trong xâu S là 2144; 81; 9. Số chính phương lớn nhất tìm được là 81.
Test 2: Các số có trong xâu S là 21; 56; 132 không có số chính phương.
HSG Tin học THCS Hải Phòng Bài 2 3

## [0.278] HaiPhong2025.pdf - trang 4
Kỳ Thi HSG Thành Phố Cấp THCS
Năm học 2024 – 2025 Môn: Tin học
Bài 4
Số X được gọi là số đặc biệt nếu tất cả các chữ số của X đều thuộc tập hợp {1; 3; 5; 7; 9}.
Người ta tạo ra các số đặc biệt, sau đó sắp xếp chúng theo thứ tự tăng dần để được một dãy
số A.
Ví dụ 20 số đặc biệt đầu tiên: 1; 3; 5; 7; 9; 11; 13; 15; 17; 19; 31; 33; 35; 37; 39; 51; 53; 55; 57; 59.
Yêu cầu: Cho số nguyên dương N, hãy tìm số đặc biệt thứ N trong dãy số A.
Input
Dữ liệu vào từ tệp văn bản BAI4.INP gồm 1 dòng duy nhất chứa số nguyên N (1 ≤ N ≤
1018).
Output
Kết quả ghi ra tệp BAI4.OUT số đặc biệt thứ N trong dãy số A.
Subtasks
• 50% số điểm: N ≤ 106;
• 30% số điểm: 106 < N ≤ 109;
• 20% số điểm: Theo dữ liệu đề bài.
Sample Input 1 Sample Output 1
8 15
Sample Input 2 Sample Output 2
29 97
Notes
Test 1: Số đặc biệt thứ 8 trong dãy là: 15
1; 3; 5; 7; 9; 11; 13; 15;
Test 2: Số đặc biệt thứ 29 trong dãy là: 97
1; 3; 5; 7; 9; 11; 13; 15; 17; 19; 31; 33; 35; 37; 39; 51; 53; 55; 57; 59; . . . ; 97;
HSG Tin học THCS Hải Phòng Bài 4 5

## [0.291] HaiPhong2025.pdf - trang 0
Kỳ Thi HSG Thành Phố Cấp THCS
Năm học 2024 – 2025 Môn: Tin học
SỞ GIÁO DỤC VÀ ĐÀO TẠO KỲ THI
HẢI PHÒNG CHỌN HỌC SINH GIỎI THÀNH
PHỐ CẤP THCS
NĂM HỌC 2024 – 2025
ĐỀ CHÍNH THỨC ĐỀ THI MÔN: TIN HỌC
(Đề thi gồm 04 bài) Thời gian làm bài: 150 phút (không kể thời
gian giao đề)
Ngày thi: 15/01/2025
TỔNG QUAN ĐỀ THI
File nguồn nộp File dữ liệu File kết quả Biểu điểm
Bài 1 BAI1.* BAI1.INP BAI1.OUT 6 điểm
Bài 2 BAI2.* BAI2.INP BAI2.OUT 7 điểm
Bài 3 BAI3.* BAI3.INP BAI3.OUT 8 điểm
Bài 4 BAI4.* BAI4.INP BAI4.OUT 9 điểm
Chú ý:
• Dấu * là CPP, PY hoặc PAS tương đương với ngôn ngữ C++, PYTHON hoặc PASCAL.
• Học sinh cần đặt tên file chương trình theo đúng quy định của từng bài, không ghi bất kì
thông tin cá nhân nào vào file bài làm.
Hãy lập trình giải các bài toán sau:
HSG Tin học THCS Hải Phòng 1

Kết quả: Đúng (top-1)