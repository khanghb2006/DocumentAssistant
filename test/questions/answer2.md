# Viết liền các số 1, 2, 3, ... thành một dãy chữ số, làm sao tìm chữ số ở vị trí thứ k?

## [0.219] Array.pdf - trang 1
Vòng Lặp – Mảng – Sắp Xếp
Training Contest
B. Chữ Số Thứ K
Time limit: 1 second Memory limit: 256MB
Viết liên tiếp các số nguyên dương 1, 2, 3, . . . ta được dãy chữ số vô hạn:
123456789101112131415 . . .
Yêu cầu: Tìm chữ số ở vị trí thứ k của dãy (vị trí đánh số từ 1).
Input
• Một dòng duy nhất chứa số nguyên k (1 ≤ k ≤ 1015).
Output
• In ra chữ số ở vị trí thứ k.
Subtasks
• 50% số điểm: k ≤ 106.
• 50% số điểm: không có ràng buộc gì thêm.
Sample Input 1 Sample Output 1
15 2
Sample Input 2 Sample Output 2
10 1
Notes
Chín vị trí đầu là các số từ 1 đến 9. Vị trí 10, 11 thuộc số 10; vị trí 14, 15 thuộc số 12.
AlgoCore 2026 B. Chữ Số Thứ K 2

## [0.274] HaiPhong2025.pdf - trang 4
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

## [0.286] HSG9_004.pdf - trang 2
Trang 3/3 
Bài 4 (5,0 điểm). CHỤP ẢNH 
 Dọc theo con đường dẫn vào nhà ông bà BiBo được trang trí bởi 𝑛 chậu hoa, mỗi chậu 
hoa trồng một loại hoa khác nhau. Chậu hoa thứ 𝑖 có 𝑎𝑖 bông hoa. BiBo quyết định chọn một 
dãy các chậu hoa liên tiếp dọc theo lối đi để bố trí khu vực chụp ảnh cho khách đến chơi nhà. 
Để khu vực chụp ảnh không quá đơn điệu, BiBo muốn dãy các chậu hoa được chọn có đúng 
𝑘 chậu hoa có số bông hoa là số lẻ. Vì có quá nhiều cách chọn, BiBo đang phân vân không 
biết chọn như thế nào. 
Yêu cầu: Em hãy giúp BiBo đếm số cách chọn dãy các chậu hoa thoả mãn điều kiện đưa ra. 
Dữ liệu vào: Có cấu trúc như sau: 
+ Dòng 1: Hai số nguyên 𝑛, 𝑘 (0 ≤ 𝑘 ≤ 𝑛); 
+ Dòng 2: 𝑛 số nguyên 𝑎1, 𝑎2, … , 𝑎𝑛. 
Kết quả: In ra một số nguyên duy nhất thỏa mãn yêu cầu bài toán. 
Ví dụ:

Kết quả: Đúng (top-1)