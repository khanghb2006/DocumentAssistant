# Đề Bắc Giang: đếm số cặp (i, j) sao cho a_i bằng b_j, giới hạn dữ liệu là bao nhiêu?

## [0.256] HSG_005.pdf - trang 1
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

## [0.264] HSG_005.pdf - trang 2
Trang 3 
 
Dữ liệu: Vào từ tệp văn bản CHIAQUA.INP gồm: 
- Dòng 1 ghi số nguyên dương N; 
- Dòng 2 ghi N số a1, a2,..aN (1≤ai≤10000, i=1..N); 
- Dòng 3 ghi dãy gồm N số (số 1 hoặc số 2) tương ứng với cách chia quà ban đầu của 
bố Bắc và Giang (số thứ i bằng 1 thì ông chia gói quà thứ i cho Bắc, số thứ i bằng 2 thì ông 
chia gói quà thứ i cho Giang). 
Kết quả: Ghi ra tệp văn bản CHIAQUA.OUT gồm: 
- Dòng 1 ghi độ chênh lệch của cách chia ban đầu; 
- Dòng 2 ghi độ chênh lệch nhỏ nhất tìm được. 
Ví dụ: 
CHIAQUA.INP CHIAQUA.OUT 
5 
10 15 14 8 10 
1 2 1 2 1 
11 
1 
Giới hạn: 
• Subtask 1: có 30 test (75%) tương ứng 3,0 điểm với 1<N≤20; 
• Subtask 2: có 10 test (25%) tương ứng 1,0 điểm với 20<N≤100. 
Ghi chú: Với mỗi bộ test thí sinh đưa ra kết quả dòng một đúng được 75% điểm, kết quả

## [0.277] HSG_005.pdf - trang 1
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
chệnh lệch giữa hai phần quà là |S1-S2| và mỗi anh em sẽ nhận một trong hai phần quà đó.

Kết quả: Đúng (top-1)