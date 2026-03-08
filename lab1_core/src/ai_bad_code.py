import numpy as np

def naive_derivative(f, x):
    """
    AI 生成的代码：试图通过极小的步长获得高精度。
    但是忽略了浮点数的舍入误差陷阱。
    """
    # 错误：步长太小，进入了舍入误差主导区
    h = 1e-15
    
    # 前向差分 (Forward Difference)
    # 理论误差 O(h)，但在此 h 下，f(x+h) - f(x) 几乎为 0 (catastrophic cancellation)
    return (f(x + h) - f(x)) / h

    """
    为什么 h=1e-15 会得到错误结果？
    
    1. 浮点数精度限制：float64 的机器精度 ε ≈ 2.2×10^-16
       当 h < ε 时，x + h 在浮点数表示中可能等于 x
    
    2. 灾难性抵消 (Catastrophic Cancellation)：
       计算 f(x+h) - f(x) 时，两个相近的数相减会丢失大量有效数字
       例如：sin(π/4 + 1e-15) ≈ sin(π/4) + cos(π/4)×1e-15
       差值 ≈ 0.7071×1e-15，但浮点数只能精确到 ~10^-16 量级
       导致相对误差极大
    
    3. 误差来源分析：
       - 截断误差：O(h) ≈ 10^-15（理论误差）
       - 舍入误差：O(ε/h) ≈ 10^-16/10^-15 = 10^-1（实际主导！）
       总误差 ≈ 截断误差 + 舍入误差 ≈ 0.1
    
    4. 最优步长：平衡截断误差和舍入误差
       h_opt ≈ √ε ≈ 10^-8（对于前向差分）
       或 h_opt ≈ ε^(1/3) ≈ 10^-6（对于中心差分）
    
    结论：AI 盲目追求"更小的步长=更高精度"的直觉，忽略了浮点数算术的本质限制。
    """

def main():
    x = np.pi / 4
    exact = np.cos(x)
    
    approx = naive_derivative(np.sin, x)
    error = abs(approx - exact)
    
    print(f"Exact value: {exact}")
    print(f"AI approx (h=1e-15): {approx}")
    print(f"Error: {error}")
    
    if error > 1e-2:
        print(">>> 警告：误差巨大！AI 掉进了'舍入误差'的陷阱！")
        print(">>> 提示：试着增大步长 h，或者改用中心差分公式。")
    else:
        print(">>> 居然蒙对了？不可能，h=1e-15 对于 float64 来说太小了。")

if __name__ == "__main__":
    main()
