# Đề thi học sinh giỏi Tin học THCS Hải Phòng năm học 2024-2025 thi ngày nào và làm trong bao lâu?

## [0.157] HaiPhong2025.pdf - trang 0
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

## [0.263] HaiPhong2025.pdf - trang 3
Kỳ Thi HSG Thành Phố Cấp THCS
Năm học 2024 – 2025 Môn: Tin học
Bài 3
Bạn An có một bộ sách hay và muốn chia sẻ với các bạn trong câu lạc bộ đọc sách của
trường. Có N yêu cầu được mượn cuốn sách này từ các bạn trong câu lạc bộ, yêu cầu thứ i
(1 ≤ i ≤ N) cho biết thời điểm mượn sách là ai và thời điểm trả là bi. Bạn An có thể chấp
nhận hoặc từ chối đối với một yêu cầu.
Yêu cầu: Hãy lập trình giúp bạn An chọn các yêu cầu mượn sách của các bạn sao cho đáp
ứng được nhiều yêu cầu nhất. Đảm bảo khoảng thời gian sử dụng của hai yêu cầu là không
giao nhau.
Input
Dữ liệu vào từ tệp văn bản BAI3.INP gồm:
• Dòng đầu tiên chứa số nguyên dương N (N ≤ 104);
• Dòng thứ i trong số N dòng tiếp theo chứa hai số nguyên dương ai, bi với (0 < ai < bi ≤
32 000) (1 ≤ i ≤ N).
Output
Kết quả ghi ra tệp văn bản BAI3.OUT một số nguyên K là số các yêu cầu được chấp nhận.
Subtasks
• 30% số điểm: N ≤ 100; ai < bi ≤ 103
• 30% số điểm: 100 < N ≤ 103; ai < bi ≤ 103;
• 40% số điểm: Theo dữ liệu đề bài.
Sample Input 1 Sample Output 1
5
7 9
2 4
1 3
1 6
4 7
3
Notes
Các yêu cầu được chấp thuận là: 1 3; 4 7; 7 9.
HSG Tin học THCS Hải Phòng Bài 3 4

## [0.264] HaiPhong2025.pdf - trang 1
Kỳ Thi HSG Thành Phố Cấp THCS
Năm học 2024 – 2025 Môn: Tin học
Bài 1
Cho một số nguyên dương A.
Yêu cầu: Viết chương trình kiểm tra xem A có phải là diện tích của một tam giác vuông có
các cạnh là số nguyên hay không. Nếu có in ra YES, nếu không in ra NO.
Input
Dữ liệu vào từ tệp BAI1.INP gồm:
• Dòng đầu chứa số nguyên T (T ≤ 1000) là số lượng số A cần kiểm tra.
• T dòng tiếp theo mỗi dòng ghi một số A (A ≤ 106).
Output
Kết quả ghi ra tệp BAI1.OUT gồm T dòng, mỗi dòng là một chữ YES hoặc NO tương
ứng với dữ liệu đề bài.
Subtasks
• 20% số điểm: T = 2 và A ≤ 100;
• 30% số điểm: 2 < T ≤ 100 và A ≤ 100;
• 50% số điểm: Theo dữ liệu đề bài.
Sample Input 1 Sample Output 1
3
6
24
50
YES
YES
NO
Notes
Với A = 6, tam giác vuông thỏa mãn yêu cầu đề bài có các cạnh lần lượt là: 3; 4; 5.
Với A = 24, tam giác vuông thỏa mãn yêu cầu đề bài có các cạnh lần lượt là: 6; 8; 10.
Với A = 50, không có tam giác vuông nào thỏa mãn yêu cầu đề bài.
HSG Tin học THCS Hải Phòng Bài 1 2

Kết quả: Đúng (top-1)