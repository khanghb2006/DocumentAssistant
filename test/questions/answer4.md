# Bài toán kiểm tra một số A có phải là diện tích của tam giác vuông có cạnh nguyên hay không

## [0.198] HaiPhong2025.pdf - trang 1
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

## [0.285] Array.pdf - trang 3
Vòng Lặp – Mảng – Sắp Xếp
Training Contest
D. Vị Trí Cân Bằng
Time limit: 1 second Memory limit: 256MB
Cho dãy số nguyên a1, a2, . . . , an. Vị trí i được gọi là cân bằng nếu tổng các phần tử đứng
trước ai bằng tổng các phần tử đứng sau ai (tổng của dãy rỗng bằng 0).
Yêu cầu: Đếm số vị trí cân bằng.
Input
• Dòng đầu tiên chứa số nguyên n (1 ≤ n ≤ 2 · 105).
• Dòng thứ hai chứa n số nguyên a1, a2, . . . , an (|ai| ≤ 109).
Output
• In ra số vị trí cân bằng.
Subtasks
• 60% số điểm: n ≤ 5000.
• 40% số điểm: không có ràng buộc gì thêm.
Sample Input 1 Sample Output 1
5
1 2 3 2 1
1
Notes
Chỉ có vị trí 3 cân bằng vì 1 + 2 = 2 + 1.
AlgoCore 2026 D. Vị Trí Cân Bằng 4

## [0.296] Array.pdf - trang 7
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

Kết quả: Đúng (top-1)