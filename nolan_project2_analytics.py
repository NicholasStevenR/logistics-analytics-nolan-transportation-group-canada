"""Nolan Transportation Group Canada -- Project 2: Shipment Volume & OTD | Chart A | Seed 1151"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np, os
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng = np.random.default_rng(1151)
months_24 = ["Jan Y1","Feb Y1","Mar Y1","Apr Y1","May Y1","Jun Y1","Jul Y1","Aug Y1","Sep Y1","Oct Y1","Nov Y1","Dec Y1",
             "Jan Y2","Feb Y2","Mar Y2","Apr Y2","May Y2","Jun Y2","Jul Y2","Aug Y2","Sep Y2","Oct Y2","Nov Y2","Dec Y2"]
x24 = np.arange(24)
slope = 3.5; base_vol = 510; noise_v = rng.normal(0, 13, 24)
volumes = np.array([int(base_vol + slope*i + noise_v[i]) for i in range(24)])
base_otd = 92.0; noise_otd = rng.normal(0, 0.4, 24)
otd = np.array([min(99, base_otd - 4.0*np.exp(-i/6) + noise_otd[i]) for i in range(24)])
otd[2] = 88.2; otd[14] = 88.9
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4)); fig.patch.set_facecolor(LGREY)
for ax in [ax1, ax2]: ax.set_facecolor(LGREY)
bar_colors = [TEAL if i < 12 else NAVY for i in range(24)]
ax1.bar(x24, volumes, color=bar_colors, alpha=0.85, edgecolor='white', linewidth=0.5)
ax1.set_title("Monthly Shipment Volume -- Nolan Transportation", color=NAVY, fontweight='bold', fontsize=10)
ax1.set_xlabel("Month", color=SLATE); ax1.set_ylabel("Shipments", color=SLATE)
ax1.set_xticks(x24[::3]); ax1.set_xticklabels([months_24[i] for i in range(0,24,3)], rotation=30, ha='right', fontsize=7)
ax1.tick_params(colors=SLATE)
ax1.legend(handles=[mpatches.Patch(color=TEAL, label='Year 1'), mpatches.Patch(color=NAVY, label='Year 2')], fontsize=8)
for spine in ax1.spines.values(): spine.set_color('#CCCCCC')
ax2.plot(x24, otd, color=AMBER, marker='o', markersize=3, linewidth=1.8, label='OTD Rate')
ax2.axhline(90, color=RED, linestyle='--', linewidth=1.2, label='90% Target')
ax2.fill_between(x24, otd, 90, where=(otd<90), alpha=0.15, color=RED)
ax2.set_title("On-Time Delivery Rate (%)", color=NAVY, fontweight='bold', fontsize=10)
ax2.set_xlabel("Month", color=SLATE); ax2.set_ylabel("OTD (%)", color=SLATE)
ax2.set_xticks(x24[::3]); ax2.set_xticklabels([months_24[i] for i in range(0,24,3)], rotation=30, ha='right', fontsize=7)
ax2.annotate("Mar Y1\n88.2%", xy=(2, otd[2]), xytext=(0.5, 87.0), fontsize=7, color=RED, arrowprops=dict(arrowstyle='->', color=RED, lw=0.8))
ax2.annotate("Mar Y2\n88.9%", xy=(14, otd[14]), xytext=(15.5, 87.8), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle='->', color=TEAL, lw=0.8))
ax2.legend(fontsize=8); ax2.tick_params(colors=SLATE)
for spine in ax2.spines.values(): spine.set_color('#CCCCCC')
plt.tight_layout(pad=1.5)
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY); plt.close(); print(f"Saved: {out}")
