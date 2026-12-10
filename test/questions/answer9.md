# Đếm số cách chọn dãy chậu hoa liên tiếp có đúng k chậu có số bông hoa lẻ

## [0.178] HSG9_004.pdf - trang 2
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
INPUT OUTPUT Giải thích 
4 2 
1 3 2 3 
3 Có 3 cách chọn thoả mãn ở các vị trí bắt 
đầu và kết thúc là (1,2), (1,3) và (2,4). 
Ràng buộc: 
- Subtask 1 (30% số điểm): 1 ≤ 𝑛 < 100; 
 - Subtask 2 (30% số điểm): 100 ≤ 𝑛 ≤ 5.103.  
 - Subtask 3 (40% số điểm): không có ràng buộc gì thêm.  
 
 
--------------HẾT------------- 
 
Họ và tên...................................................... Số báo danh...............................

## [0.276] HSG9_004.pdf - trang 1
1 điểm, mỗi lượt chia sẻ được tính 2 điểm. 
Kết thúc cuộc thi, ban tổ chức xuất được danh sách gồm 𝑛 số nguyên dương 
𝑎1, 𝑎2, . . . , 𝑎𝑛, trong đó 𝑎𝑖 là số điểm bình chọn của tác phẩm thứ 𝑖. 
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

## [0.293] HSG_005.pdf - trang 1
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

Kết quả: Đúng (top-1)