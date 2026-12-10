# Đề Bắc Giang: đếm số cặp (i, j) sao cho a_i bằng b_j, giới hạn dữ liệu là bao nhiêu?

## [0.245] HSG_005.pdf - trang 1
Trang 2 
 
Ví dụ: 
TNUM.INP TNUM.OUT 
3  
4 5 6 
YES  
NO  
NO 
Giới hạn: 
• Subtask 1: có 28 test (70%) tương ứng 4,2 điểm với ai≤104 (i=1..N), N≤ 104; 
• Subtask 2: có 6 test (15%) tương ứng 0,9 điểm với 104<ai≤1010 (i=1..N), 104<N≤ 105; 
• Subtask 3: có 6 test (15%) tương ứng 0,9 điểm với 1010<ai≤1012 (i=1..N), 105<N≤106. 
Bài 3 (4 điểm). Cặp số bằng nhau 
Cho hai dãy số nguyên dương a1, a2, ..,aN và b1, b2,..bM. Hỏi có bao nhiêu cặp số (i, j), 
1≤i≤N, 1≤j≤M sao cho ai=bj? 
Dữ liệu: Vào từ tệp văn bản CAPSO.INP gồm: 
- Dòng 1 ghi hai số nguyên dương N, M; 
- Dòng 2 ghi N số a1, a2, ..,aN (ai≤106, i=1..N); 
- Dòng 3 ghi M số b1, b2,..bM (bj≤106, j=1..M). 
Kết quả: Ghi ra tệp văn bản CAPSO.OUT một số duy nhất là kết quả của bài toán. 
Ví dụ: 
CAPSO.INP CAPSO.OUT 
3 4 
1 5 0 
0 1 7 5 
 
3 
Giới hạn: 
• Subtask 1: có 25 test (62,5%) tương ứng 2,5 điểm với N, M≤ 103; 
• Subtask 2: có 10 test (25%) tương ứng 1,0 điểm với 103<N, M≤105; 
• Subtask 3: có 5 test (12,5%) tương ứng 0,5 điểm với 105<N, M≤107. 
Bài 4 (4 điểm). Chia quà 
Bố của hai anh em Bắc và Giang vừa có một chuyến đi công tác về. Ông đã chuẩn bị N 
gói quà, các gói quà được đánh số từ 1 đến N, gói quà thứ i có giá trị là ai. Ông sẽ chia hết số 
quà cho hai anh em Bắc và Giang vì hai anh em đã động viên ông trong suốt quãng thời gian 
ông đi công tác. Ông chia quà thành hai phần với tổng giá trị của từng phần là S1 và S2, độ

## [0.278] Array.pdf - trang 7
Vòng Lặp – Mảng – Sắp Xếp
Training Contest
H. Cặp Số Gần Nhau
Time limit: 1 second Memory limit: 256MB
Cho dãy số nguyên a1, a2, . . . , an và số nguyên k.
Yêu cầu: Đếm số cặp chỉ số (i, j) sao cho i < j và |ai − aj| ≤ k.
Input
• Dòng đầu tiên chứa hai số nguyên n, k (1 ≤ n ≤ 2 · 105, 0 ≤ k ≤ 2 · 109).
• Dòng thứ hai chứa n số nguyên a1, a2, . . . , an (|ai| ≤ 109).
Output
• In ra số cặp thoả mãn.
Subtasks
• 60% số điểm: n ≤ 5000.
• 40% số điểm: không có ràng buộc gì thêm.
Sample Input 1 Sample Output 1
5 2
7 1 3 8 4
3
Notes
Ba cặp giá trị thoả mãn là (1, 3), (3, 4) và (7, 8).
AlgoCore 2026 H. Cặp Số Gần Nhau 8

## [0.280] Array.pdf - trang 9
Vòng Lặp – Mảng – Sắp Xếp
Training Contest
J. Bộ Ba Tổng Không
Time limit: 2 seconds Memory limit: 256MB
Cho dãy số nguyên a1, a2, . . . , an.
Yêu cầu: Đếm số bộ ba chỉ số (i, j, k) sao cho i < j < k và ai + aj + ak = 0.
Input
• Dòng đầu tiên chứa số nguyên n (3 ≤ n ≤ 5000).
• Dòng thứ hai chứa n số nguyên a1, a2, . . . , an (|ai| ≤ 109).
Output
• In ra số bộ ba thoả mãn.
Subtasks
• 40% số điểm: n ≤ 300.
• 60% số điểm: không có ràng buộc gì thêm.
Sample Input 1 Sample Output 1
6
-1 0 1 2 -1 -4
3
Notes
Các bộ giá trị là (−1, 0, 1) (xuất hiện 2 lần do có hai số −1) và (−1,−1, 2).
AlgoCore 2026 J. Bộ Ba Tổng Không 10

Kết quả: Đúng (top-1)