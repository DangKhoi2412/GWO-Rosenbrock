import numpy as np
import matplotlib.pyplot as plt
import random

# random.seed(99)
# np.random.seed(99)

def rosenbrock(x: np.ndarray) -> float:
    x = np.asarray(x)
    return np.sum(100.0 * (x[1:] - x[:-1]**2)**2 + (1 - x[:-1])**2)

class GWO:
    def __init__(self, dim=2, lb=-5.0, ub=5.0, n_wolves=30, max_iter=300):
        self.dim = dim
        self.lb = lb
        self.ub = ub
        self.n_wolves = n_wolves
        self.max_iter = max_iter

        self.positions = np.random.uniform(lb, ub, (n_wolves, dim))
        self.fitness = np.full(n_wolves, np.inf)

        self.alpha_pos = np.zeros(dim); self.alpha_score = np.inf
        self.beta_pos  = np.zeros(dim); self.beta_score  = np.inf
        self.delta_pos = np.zeros(dim); self.delta_score = np.inf

        self.convergence_curve = []
        self.alpha_history = []  # để vẽ đường đi của Alpha

    def evaluate(self):
        for i in range(self.n_wolves):
            score = rosenbrock(self.positions[i])
            self.fitness[i] = score
            if score < self.alpha_score:
                self.delta_score, self.delta_pos = self.beta_score, self.beta_pos.copy()
                self.beta_score, self.beta_pos = self.alpha_score, self.alpha_pos.copy()
                self.alpha_score, self.alpha_pos = score, self.positions[i].copy()
            elif score < self.beta_score:
                self.delta_score, self.delta_pos = self.beta_score, self.beta_pos.copy()
                self.beta_score, self.beta_pos = score, self.positions[i].copy()
            elif score < self.delta_score:
                self.delta_score, self.delta_pos = score, self.positions[i].copy()

    def update_positions(self, t):
        a = 2.0 * (1 - t / self.max_iter)
        for i in range(self.n_wolves):
            for d in range(self.dim):
                # Alpha
                r1, r2 = random.random(), random.random()
                A1 = 2 * a * r1 - a
                C1 = 2 * r2
                D_alpha = abs(C1 * self.alpha_pos[d] - self.positions[i, d])
                X1 = self.alpha_pos[d] - A1 * D_alpha

                # Beta
                r1, r2 = random.random(), random.random()
                A2 = 2 * a * r1 - a
                C2 = 2 * r2
                D_beta = abs(C2 * self.beta_pos[d] - self.positions[i, d])
                X2 = self.beta_pos[d] - A2 * D_beta

                # Delta
                r1, r2 = random.random(), random.random()
                A3 = 2 * a * r1 - a
                C3 = 2 * r2
                D_delta = abs(C3 * self.delta_pos[d] - self.positions[i, d])
                X3 = self.delta_pos[d] - A3 * D_delta

                self.positions[i, d] = (X1 + X2 + X3) / 3.0
        np.clip(self.positions, self.lb, self.ub, out=self.positions)

    def optimize(self):
        # === TẠO 2 HÌNH ===
        plt.ion()
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle("Grey Wolf Optimizer (GWO) - Rosenbrock Function", fontsize=16, fontweight='bold')

        # Hình 1: Không gian tìm kiếm + contour nền
        x = np.linspace(self.lb, self.ub, 400)
        X, Y = np.meshgrid(x, x)
        Z = 100*(Y - X**2)**2 + (1 - X)**2
        ax1.contourf(X, Y, Z, levels=50, cmap='viridis', alpha=0.7)
        ax1.set_xlabel('x₁'); ax1.set_ylabel('x₂')
        ax1.set_title('Đàn sói di chuyển trong không gian tìm kiếm')

        wolves_scatter = ax1.scatter([], [], c='lightgray', s=50, label='Đàn sói', zorder=5)
        alpha_scatter  = ax1.scatter([], [], c='gold', s=300, marker='*', edgecolor='black', label='Alpha', zorder=10)
        beta_scatter   = ax1.scatter([], [], c='orange', s=150, marker='D', label='Beta', zorder=9)
        delta_scatter  = ax1.scatter([], [], c='red', s=100, marker='s', label='Delta', zorder=8)
        alpha_trail, = ax1.plot([], [], c='gold', linewidth=2, alpha=0.8, label='Đường đi Alpha')
        ax1.legend(loc='upper right')

        # Hình 2: Convergence curve
        conv_line, = ax2.plot([], [], 'purple', linewidth=3)
        ax2.set_title('Convergence Curve')
        ax2.set_xlabel('Iteration')
        ax2.set_ylabel('Best Score (log scale)')
        ax2.set_yscale('log')
        ax2.grid(True, alpha=0.4)

        #=== Chạy GWO ===
        self.evaluate()
        self.alpha_history.append(self.alpha_pos.copy())
        self.convergence_curve.append(self.alpha_score)

        for t in range(self.max_iter):
            self.update_positions(t)
            self.evaluate()
            self.alpha_history.append(self.alpha_pos.copy())
            self.convergence_curve.append(self.alpha_score)

            # Cập nhật hình mỗi 5 vòng
            if t % 5 == 0 or t == self.max_iter - 1:
                # Cập nhật đàn sói
                wolves_scatter.set_offsets(self.positions)
                alpha_scatter.set_offsets([self.alpha_pos])
                beta_scatter.set_offsets([self.beta_pos])
                delta_scatter.set_offsets([self.delta_pos])
                alpha_trail.set_data([p[0] for p in self.alpha_history], [p[1] for p in self.alpha_history])

                # Cập nhật convergence
                conv_line.set_data(range(len(self.convergence_curve)), self.convergence_curve)
                ax2.relim()
                ax2.autoscale_view()

                fig.suptitle(f"GWO - Rosenbrock | Vòng {t+1}/{self.max_iter} | Best = {self.alpha_score:.6e}",
                            fontsize=14, fontweight='bold')
                plt.pause(0.01)

        plt.ioff()
        plt.show()
        return self.alpha_pos, self.alpha_score


# ============================= CHẠY =============================
print("Đang chạy GWO chuẩn trên hàm Rosenbrock 2D...\n")

gwo = GWO(dim=2, lb=-5.0, ub=5.0, n_wolves=30, max_iter=400)
best_pos, best_score = gwo.optimize()

print("\n" + "="*60)
print("HOÀN TẤT! KẾT QUẢ TỐI ƯU")
print(f"Vị trí tốt nhất: x* = [{best_pos[0]:.8f}, {best_pos[1]:.8f}]")
print(f"Giá trị hàm:     f(x*) = {best_score:.12e}")
if best_score < 1e-6:
    print("HOÀN HẢO! Đã hội tụ về cực tiểu toàn cục [1.0, 1.0]")
print("="*60)