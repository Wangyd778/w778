import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'lib'))
import numpy as np
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt

def central_difference(f, x, h):
    """
    计算函数 f 在 x 处的中心差分导数。
    
    参数:
    f: 目标函数 (e.g., np.sin)
    x: 求导点 (float)
    h: 步长 (float)
    
    返回:
    近似导数值 (float)
    """
    # 实现中心差分公式 (f(x+h) - f(x-h)) / (2h)
    return (f(x + h) - f(x - h)) / (2 * h)

def analyze_error():
    """
    分析数值微分误差随步长 h 的变化。
    """
    x_target = np.pi / 4
    exact_derivative = np.cos(x_target)
    
    # 生成对数均匀分布的步长 h，从 10^-16 到 10^0
    h_values = np.logspace(-16, 0, 100)
    
    errors = []
    for h in h_values:
        # 1. 调用 central_difference 计算近似值
        approx = central_difference(np.sin, x_target, h)
        # 2. 计算相对误差: |approx - exact| / |exact|
        relative_error = abs(approx - exact_derivative) / abs(exact_derivative)
        # 3. 将误差存入 errors 列表
        errors.append(relative_error)
        
    errors = np.array(errors)
    
    # 找到最小误差对应的步长 (最优步长)
    min_error_idx = np.argmin(errors)
    optimal_h = h_values[min_error_idx]
    min_error = errors[min_error_idx]
    
    print(f"理论最优步长 (双精度): ~1e-5")
    print(f"实测最优步长: {optimal_h:.2e}")
    print(f"最小相对误差: {min_error:.2e}")
    
    # 绘图
    plt.figure(figsize=(10, 6))
    # 绘制双对数坐标图 (log-log plot)
    plt.loglog(h_values, errors, 'b.-', label='Total Error', markersize=4)
    
    # 添加理论截断误差 (Slope 2) 和舍入误差 (Slope -1) 的辅助线
    # 截断误差 ~ h^2 (中心差分的截断误差为 O(h^2))
    h_ref = np.logspace(-10, -4, 10)
    truncation_error = h_ref**2 / 1e-10  # 缩放以匹配曲线
    plt.loglog(h_ref, truncation_error, 'r--', label='Truncation Error (O(h²))', alpha=0.7)
    
    # 舍入误差 ~ ε/h
    epsilon = np.finfo(float).eps  # 机器精度 ~2.2e-16
    roundoff_error = epsilon / h_ref / 1e-6  # 缩放以匹配曲线
    plt.loglog(h_ref, roundoff_error, 'g--', label='Round-off Error (O(ε/h))', alpha=0.7)
    
    # 标记最优步长点
    plt.loglog(optimal_h, min_error, 'ro', markersize=10, label=f'Optimal h={optimal_h:.2e}')
    
    plt.xlabel('Step Size $h$')
    plt.ylabel('Relative Error')
    plt.title('Numerical Differentiation Error Analysis: Truncation vs. Round-off')
    plt.legend()
    plt.grid(True, which="both", ls="-", alpha=0.5)
    plt.savefig('error_analysis.png')
    print("图片已保存到 error_analysis.png")

if __name__ == "__main__":
    analyze_error()
