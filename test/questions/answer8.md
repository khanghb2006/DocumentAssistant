# Bội số đặc biệt là gì? Số chỉ gồm toàn chữ số 9 và chia hết cho P

## [0.227] HSG9_004.pdf - trang 1
Trang 2/3 
Bài 2 (5.0 điểm). BỘI SỐ ĐẶC BIỆT 
Bo đang luyện thi vào lớp 10 chuyên Tin của trường THPT chuyên A. Chủ đề thầy giáo 
giao cho Bo tuần này là số học, trong quá trình học tập Bo phát hiện ra một điều thú vị về bội của 
một số và đặt tên là Bội số đặc biệt. Với một số nguyên dương 𝑃 không chia hết cho 2 và 5. Số 
𝑋 được gọi là một bội số đặc biệt của 𝑃 nếu 𝑋 chia hết cho 𝑃 và 𝑋 chỉ chứa toàn chữ số 9. 
Ví dụ: Với 𝑃 = 7 thì 𝑋 = 999999 là một bội số đặc biệt của số 𝑃 . 
Cho trước hai số nguyên dương 𝑃 và M . 
Yêu cầu: Cho biết có bao nhiêu số 𝑋 là bội số đặc biệt của 𝑃 và 𝑋 có số chữ số không vượt 
quá M. 
Dữ liệu vào: Gồm hai số nguyên 𝑃 và M  trên cùng một dòng. 
Kết quả: In ra một số duy nhất là số lượng các số 𝑋 thoả mãn yêu cầu. 
Ví dụ: 
INPUT OUTPUT Giải thích 
7 7 1 Với 𝑃 = 7 và 𝑀 = 7: có duy nhất một số  
 𝑋 = 999999 thoả mãn. 
Ràng buộc: 
- Subtask 1 (60% số điểm): P < 104; M  ≤ 18 . 
 - Subtask 3 (40% số điểm): 104 ≤ 𝑃 < 106; 𝑀 ≤ 107. 
Bài 3 (5.0 điểm). BÌNH CHỌN 
 Nhân dịp chào mừng ngày nhà giáo Việt Nam 20/11, Trường THCS X tổ chức cuộc 
thi làm video với chủ đề “Thầy cô trong mắt em”. Các tác phẩm dự thi sẽ được đăng tải trên 
fanpage của nhà trường để bình chọn bằng các lượt thích và chia sẻ. Mỗi lượt thích được tính 
1 điểm, mỗi lượt chia sẻ được tính 2 điểm. 
Kết thúc cuộc thi, ban tổ chức xuất được danh sách gồm 𝑛 số nguyên dương 
𝑎1, 𝑎2, . . . , 𝑎𝑛, trong đó 𝑎𝑖 là số điểm bình chọn của tác phẩm thứ 𝑖. 
 Ban tổ chức cần xử lí 𝑞 truy vấn.

## [0.272] HaiPhong2025.pdf - trang 4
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

## [0.313] HSG_005.pdf - trang 0
Các số chỉ chia hết cho 2 hoặc 3 là 2, 3, 4, 
8, 9, 10 (6 số). Số 6 chia hết cho cả 2 và 3. 
Giới hạn: 
 Subtask 1: Có 36 test (90%) tương ứng 5,4 điểm với N≤106, A, B<N; 
 Subtask 2: Có 4 test (10%) tương ứng với 0,6 điểm với 106<N≤109, A, B<N. 
Bài 2 (6 điểm). Số có 3 ước  
Một số nguyên dương có đúng 3 ước số nguyên dương khác nhau được gọi là số TNUM. 
Cho trước một dãy N số nguyên dương, xác định các số đã cho có phải là số TNUM hay 
không? 
Dữ liệu: Vào từ tệp văn bản TNUM.INP có cấu trúc như sau:  
- Dòng đầu tiên ghi số N; 
- Dòng tiếp theo ghi N số nguyên dương a1, a2 ... aN. 
Kết quả: Ghi ra tệp văn bản TNUM.OUT gồm N dòng, dòng thứ i ghi YES nếu số thứ i là số 
TNUM, ngược lại thì ghi NO.

Kết quả: Đúng (top-1)