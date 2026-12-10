# Cần tối thiểu bao nhiêu phòng để tổ chức mọi buổi gặp mặt mà không buổi nào bị trùng giờ?

## [0.289] Array.pdf - page 8
Vòng Lặp – Mảng – Sắp Xếp
Training Contest
I. Xếp Phòng Họp
Time limit: 1 second Memory limit: 256MB
Có n cuộc họp, cuộc họp thứ i diễn ra trong khoảng thời gian [si, ei). Hai cuộc họp có thời
gian giao nhau không thể dùng chung phòng. Một cuộc họp kết thúc tại thời điểm t thì phòng
đó dùng được ngay cho cuộc họp bắt đầu tại t.
Yêu cầu: Tìm số phòng ít nhất để tổ chức tất cả các cuộc họp.
Input
• Dòng đầu tiên chứa số nguyên n (1 ≤ n ≤ 2 · 105).
• n dòng tiếp theo, mỗi dòng chứa hai số nguyên si, ei (0 ≤ si < ei ≤ 109).
Output
• In ra số phòng ít nhất.
Subtasks
• 60% số điểm: n ≤ 5000.
• 40% số điểm: không có ràng buộc gì thêm.
Sample Input 1 Sample Output 1
4
1 5
2 6
4 8
5 9
3
Notes
Tại thời điểm 4 có ba cuộc họp cùng diễn ra. Cuộc họp thứ tư dùng lại phòng của cuộc họp
thứ nhất.

## [0.308] Array.pdf - page 8
thứ nhất.
AlgoCore 2026 I. Xếp Phòng Họp 9

## [0.343] HSG9_004.pdf - page 1
Ban tổ chức cần xử lí 𝑞 truy vấn.  
Yêu cầu: Với mỗi truy vấn, hãy cho biết có bao nhiêu tác phẩm có đúng 𝑘 điểm bình chọn. 
Dữ liệu vào: Có cấu trúc như sau: 
+ Dòng 1: Hai số nguyên dương 𝑛 và 𝑞; 
+ Dòng 2: 𝑛 số nguyên dương 𝑎1, 𝑎2, . . . , 𝑎𝑛; 
+ 𝑞 dòng tiếp theo, mỗi dòng một số nguyên 𝑘. 
Kết quả: In ra 𝑞 dòng, dòng thứ 𝑖 là số lượng tác phẩm có đúng 𝑘𝑖 điểm bình chọn. 
Ví dụ: 
INPUT OUTPUT Giải thích 
7 3 
4 2 7 2 5 2 1 
2 
8 
1 
3 
0 
1 
+ Có 3 tác phẩm có điểm bình chọn là 2. 
+ Không có tác phẩm nào có điểm bình chọn là 8. 
+ Có 1 tác phẩm có điểm bình chọn là 1. 
Ràng buộc: 
- Subtask 1 (30% số điểm): 1 ≤ 𝑛, 𝑞 < 2. 103. 
 - Subtask 2 (30% số điểm): 2. 103 ≤ 𝑛 ≤ 105; 1 ≤ 𝑞 ≤ 105; 𝑎𝑖, 𝑘 ≤ 106. 
 - Subtask 3 (40% số điểm): 2. 103 ≤ 𝑛 ≤ 105; 1 ≤ 𝑞 ≤ 105; 𝑎𝑖, 𝑘 ≤ 109.

Result: Hit (top-1)