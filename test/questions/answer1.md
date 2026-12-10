# Bài nào yêu cầu tính tổng tất cả các ước nguyên dương của một số n lớn đến 10^12?

## [0.221] Array.pdf - trang 0
Vòng Lặp – Mảng – Sắp Xếp
Training Contest
A. Tổng Ước Số
Time limit: 1 second Memory limit: 256MB
Cho số nguyên dương n.
Yêu cầu: Tính tổng tất cả các ước nguyên dương của n.
Input
• Một dòng duy nhất chứa số nguyên n (1 ≤ n ≤ 1012).
Output
• In ra tổng các ước của n.
Subtasks
• 60% số điểm: n ≤ 106.
• 40% số điểm: không có ràng buộc gì thêm.
Sample Input 1 Sample Output 1
12 28
Notes
Các ước của 12 là 1, 2, 3, 4, 6, 12, có tổng bằng 28.
AlgoCore 2026 A. Tổng Ước Số 1

## [0.293] HSG9_002.pdf - trang 0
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

## [0.299] HaiPhong2025.pdf - trang 3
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

Kết quả: Đúng (top-1)