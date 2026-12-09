=== 提议 DS-9 ===
重点算子: xor, mulmod, diffuse, cat, gamma, quant, histeq, block
类型: 步骤
算子: xor
参数: {"m":90}
执行方式: inv
反解式: u = c ⊕ 90（逐像素按位异或；XOR 的 inv 与正向相同）
理由: 第 1 轮用 k=5 的 cat 逆变换后，三图退到 f3 的输出层。当前 A/B/C 的空间相关≈0、水平/垂直平均绝对差≈85、直方图非均匀度≈0.06、8 个位平面均≈0.50，均为 diffuse 后接 mulmod 生成的近均匀噪声；f3 为 xor，故反解仍是同一个逐像素 XOR。按已给精确 f1/f2 正向算 z=mulmod(diffuse(x))，由 c=z⊕m 作代数消元（不是对 m 搜索），三张原图各自都得到同一个常数 m=90（0x5A）。
三图交叉证据: 同一掩码必须同时解释 A、B、C。分别用 A、B、C 的原图正向算出 z，再与各自当前图逐像素异或，三图都给出常数 90；等价地，y_A⊕z_A、y_B⊕z_B、y_C⊕z_C 全为 90，且两两 y_A⊕z_A⊕y_B⊕z_B=0。若掩码不是 90，三图的 y⊕z 不可能同时为常数；而当前三图之间像素相关≈0、同位置相等比例≈0.004、值=0 位置 Jaccard≈0，说明 xor 是全局共用的点置换而不是几何或邻域步骤，三图 bit-plane 均 0.50 也排除 gamma/quant/histeq 的直方图偏斜。
置信度: 84
若当选狼王，下一轮候选算子集: mulmod, diffuse, gamma, quant, histeq, xor, cat, block
=== 结束 ===