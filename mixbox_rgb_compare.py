"""
Practical Pigment Mixing for Digital Painting – Mixbox vs RGB 비교 코드
Author : 임규영
Description:
- Mixbox(안료 기반 혼색)와 RGB 선형 혼색(lERP)의 차이를 수치와 그래프로 비교합니다.
- 상단: 두 방식의 혼색 결과를 색 패치로 시각화
- 하단: R/G/B 채널 변화 곡선을 비교
"""

import mixbox
import matplotlib.pyplot as plt
import numpy as np

# ----------------------------------------------------
# 1. 입력 색상 및 혼합 비율 설정
# ----------------------------------------------------
rgb1 = (0, 33, 133)      # Blue
rgb2 = (252, 211, 0)     # Yellow

mix_ratios = [0.0, 0.25, 0.5, 0.75, 1.0]


# ----------------------------------------------------
# 2. 두 가지 혼색 방식 계산
# ----------------------------------------------------
def rgb_lerp(c1, c2, t):
    """일반 RGB 선형 보간"""
    return (
        (1 - t) * c1[0] + t * c2[0],
        (1 - t) * c1[1] + t * c2[1],
        (1 - t) * c1[2] + t * c2[2],
    )

rgb_lerp_results = []
mixbox_results = []

for t in mix_ratios:
    rgb_mix = rgb_lerp(rgb1, rgb2, t)
    mix_mix = mixbox.lerp(rgb1, rgb2, t)

    rgb_lerp_results.append(rgb_mix)
    mixbox_results.append(mix_mix)


# ----------------------------------------------------
# 3. 콘솔 출력
# ----------------------------------------------------
print("=== Input Colors ===")
print(f"rgb1 (Blue)  : {rgb1}")
print(f"rgb2 (Yellow): {rgb2}\n")

print("=== RGB Linear Mixing ===")
for t, c in zip(mix_ratios, rgb_lerp_results):
    print(f"t={t:4.2f}  ->  {tuple(round(v) for v in c)}")

print("\n=== Mixbox Pigment Mixing ===")
for t, c in zip(mix_ratios, mixbox_results):
    print(f"t={t:4.2f}  ->  {tuple(round(v) for v in c)}")


# ----------------------------------------------------
# 4. 시각화를 위해 RGB를 0~1로 정규화
# ----------------------------------------------------
def normalize_rgb_list(rgb_list):
    return [[v / 255.0 for v in rgb] for rgb in rgb_list]

rgb_lerp_norm = normalize_rgb_list(rgb_lerp_results)
mixbox_norm = normalize_rgb_list(mixbox_results)

rgb_lerp_img = np.array([rgb_lerp_norm])     # shape: (1, N, 3)
mixbox_img  = np.array([mixbox_norm])        # shape: (1, N, 3)


# ----------------------------------------------------
# 5. 채널 분리 (그래프용)
# ----------------------------------------------------
def split_channels(rgb_list):
    r = [c[0] for c in rgb_list]
    g = [c[1] for c in rgb_list]
    b = [c[2] for c in rgb_list]
    return r, g, b

rgb_r, rgb_g, rgb_b = split_channels(rgb_lerp_results)
mix_r, mix_g, mix_b = split_channels(mixbox_results)


# ----------------------------------------------------
# 6. 그래프 + 색 패치 시각화
# ----------------------------------------------------
fig = plt.figure(figsize=(10, 6))

# (1) 색 패치 비교
ax1 = plt.subplot(2, 1, 1)
combined_img = np.vstack([rgb_lerp_img, mixbox_img])
ax1.imshow(combined_img, aspect="auto")

ax1.set_xticks(range(len(mix_ratios)))
ax1.set_xticklabels([f"t={t}" for t in mix_ratios], fontsize=9)

ax1.set_yticks([0.25, 1.25])
ax1.set_yticklabels(["RGB lerp", "Mixbox"], fontsize=10)

ax1.set_title("Color Patches: RGB Linear Mixing vs Mixbox Pigment Mixing", fontsize=12)
ax1.set_xlabel("Mixing ratio t")
ax1.set_ylabel("Method")


# (2) R/G/B 채널 비교 그래프
ax2 = plt.subplot(2, 1, 2)

# RGB lerp
ax2.plot(mix_ratios, rgb_r, marker="o", label="R (RGB lerp)")
ax2.plot(mix_ratios, rgb_g, marker="o", label="G (RGB lerp)")
ax2.plot(mix_ratios, rgb_b, marker="o", label="B (RGB lerp)")

# Mixbox
ax2.plot(mix_ratios, mix_r, linestyle="--", marker="s", label="R (Mixbox)")
ax2.plot(mix_ratios, mix_g, linestyle="--", marker="s", label="G (Mixbox)")
ax2.plot(mix_ratios, mix_b, linestyle="--", marker="s", label="B (Mixbox)")

ax2.set_title("Channel Values: RGB Mixing vs Mixbox Mixing", fontsize=12)
ax2.set_xlabel("Mixing ratio t")
ax2.set_ylabel("Channel value (0–255)")
ax2.set_ylim(0, 255)
ax2.grid(True, alpha=0.3)
ax2.legend(loc="best", fontsize=9)

plt.tight_layout()
plt.show()