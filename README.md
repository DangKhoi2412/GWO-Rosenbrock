# Grey Wolf Optimizer (GWO) giải bài toán tối ưu hàm Rosenbrock (2D)

## 1. Hàm Rosenbrock là gì?

**Rosenbrock function** (còn gọi là “Banana function” hoặc “Valley function”) là một trong những **hàm benchmark kinh điển** để kiểm tra hiệu năng của các thuật toán tối ưu không dùng đạo hàm (gradient-free).

### Công thức 2 chiều (phổ biến nhất)

### Tính chất quan trọng
- **Global minimum** duy nhất tại **(x, y) = (1, 1)** → **f(1, 1) = 0**
- Có một **thung lũng parabol hẹp và cong hình chữ U (banana-shaped valley)** kéo dài từ vùng giá trị lớn về điểm cực tiểu.
- Độ dốc rất nhỏ dọc theo thung lũng → các thuật toán dễ **tiến rất chậm** hoặc **bị mắc kẹt** nếu không có cơ chế khám phá tốt.
- Không convex, không có nhiều cực tiểu cục bộ, nhưng cực kỳ khó hội tụ nhanh → lý tưởng để đánh giá khả năng **cân bằng exploration/exploitation**.

### Tổng quát n chiều

## 2. “Tối ưu hàm Rosenbrock” nghĩa là gì?

**Mục tiêu**: Tìm vector **x** sao cho **f(x) → 0** (càng gần 0 càng tốt).  
Với trường hợp 2D: tìm **(x, y) ≈ (1.0, 1.0)**.

Vì hàm không có công thức giải tích và thung lũng rất hẹp → các phương pháp cổ điển (gradient descent) thường chậm hoặc cần bước nhảy tinh tế.  
**Meta-heuristic** như GWO, PSO, DE… được dùng để:
- Khám phá rộng không gian tìm kiếm (exploration) ở giai đoạn đầu.
- Khai thác sâu (exploitation) quanh vùng tiềm năng ở giai đoạn sau → nhanh chóng hội tụ về (1, 1).

## 3. Grey Wolf Optimizer (GWO) – Ý tưởng cốt lõi

GWO (Mirjalili et al., 2014) mô phỏng **hành vi săn mồi có thứ bậc** của bầy sói xám.

### Các thành phần chính
| Thành phần       | Ý nghĩa trong thuật toán tối ưu                                      |
|------------------|-----------------------------------------------------------------------|
| **Mỗi con sói**  | Một nghiệm khả thi (vector x) trong không gian tìm kiếm               |
| **Alpha (α)**    | Nghiệm tốt nhất hiện tại                                             |
| **Beta (β)**     | Nghiệm tốt thứ nhì                                                    |
| **Delta (δ)**    | Nghiệm tốt thứ ba                                                     |
| **Omega (ω)**    | Các con sói còn lại                                                   |

### Cơ chế cập nhật vị trí (rất trực quan)
Mỗi con sói **đồng thời** tính 3 hướng di chuyển:
- **A** và **C** là vector ngẫu nhiên → tạo tính ngẫu nhiên và đa dạng.
- **|A| > 1** → sói chạy xa khỏi leader → **exploration**.
- **|A| ≤ 1** → sói tiến gần leader → **exploitation**.

### Tham số a→ Giai đoạn đầu: tìm kiếm rộng.  
→ Giai đoạn sau: tập trung khai thác quanh α, β, δ.

### Quy trình lặp
1. Đánh giá tất cả các con sói.
2. Cập nhật **alpha, beta, delta** (3 nghiệm tốt nhất).
3. Mọi con sói cập nhật vị trí theo công thức trên.
4. Lặp lại đến khi đạt số vòng tối đa hoặc đạt sai số mong muốn.

### Ưu điểm nổi bật của GWO trên Rosenbrock
- 3 leader (α, β, δ) giúp tránh bị kẹt ở vùng phẳng của thung lũng.
- Cơ chế giảm dần a tự động chuyển từ exploration → exploitation → rất phù hợp với thung lũng hẹp và dài.
- Không cần đạo hàm, ít tham số → dễ triển khai và ổn định.

## Kết quả thực nghiệm (trong dự án này)
- Không gian tìm kiếm: x, y ∈ [-5, 5]
- Số sói: 30, số vòng: 400
- Kết quả điển hình:  
  `x* ≈ [0.99999999, 0.99999998]`  
  `f(x*) ≈ 1e-8 đến 1e-10`  
  → gần như chính xác tuyệt đối!
