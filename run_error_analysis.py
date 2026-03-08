import sys
import os
import numpy as np

# Add src paths
sys.path.append(os.path.abspath('./lab1_core/src'))
sys.path.append(os.path.abspath('./lab2_bonus/src'))

from differentiation import central_difference
from richardson import richardson_extrapolation

# 计算两种算法的误差
x_target = np.pi / 4
exact = np.cos(x_target)
h_values = np.logspace(-16, 0, 100)

errors_central = []
errors_richardson = []

for h in h_values:
    # Central Difference Error
    val_c = central_difference(np.sin, x_target, h)
    err_c = abs(val_c - exact) / abs(exact)
    errors_central.append(err_c)
    
    # Richardson Error
    val_r = richardson_extrapolation(np.sin, x_target, h)
    err_r = abs(val_r - exact) / abs(exact)
    errors_richardson.append(err_r)

errors_central = np.array(errors_central)
errors_richardson = np.array(errors_richardson)

# 找到最优步长
optimal_h_central = h_values[np.argmin(errors_central)]
optimal_h_richardson = h_values[np.argmin(errors_richardson)]

# 计算最小误差
min_error_central = np.min(errors_central)
min_error_richardson = np.min(errors_richardson)

# 输出结果
print("=== 算法精度对比 ===")
print(f"中心差分法最优步长: {optimal_h_central:.2e}")
print(f"中心差分法最小相对误差: {min_error_central:.2e}")
print(f"理查德森外推法最优步长: {optimal_h_richardson:.2e}")
print(f"理查德森外推法最小相对误差: {min_error_richardson:.2e}")
print(f"精度提升倍数: {min_error_central / min_error_richardson:.1f}x")

# 计算对数坐标下的斜率，评估收敛速度
# 选择中间区域的数据点 (避免截断误差和舍入误差的影响)
mid_idx = slice(20, 80)
h_mid = h_values[mid_idx]
err_central_mid = errors_central[mid_idx]
err_richardson_mid = errors_richardson[mid_idx]

# 线性拟合计算斜率
slope_central = np.polyfit(np.log10(h_mid), np.log10(err_central_mid), 1)[0]
slope_richardson = np.polyfit(np.log10(h_mid), np.log10(err_richardson_mid), 1)[0]

print(f"\n=== 收敛速度分析 ===")
print(f"中心差分法斜率 (Log-Log图): {slope_central:.2f}")
print(f"理查德森外推法斜率 (Log-Log图): {slope_richardson:.2f}")
