"""Toy simulation of the complex-phase Janus lacuna.

Baryons: Hernquist profile, Mb = 5e10 Msun, scale 3 kpc.
Phase: R_theta = 8 kpc, v_inf = 170 km/s.
Regenerates manuscript/figures/janus_complexe_rotation.png.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
G = 4.30091727e-6  # kpc (km/s)^2 / Msun
r = np.linspace(0.05, 50, 800)
Mb, a = 5e10, 3.0
v_baryon = np.sqrt(G * Mb * r) / (r + a)
R_theta, v_inf = 8.0, 170.0
x = r / R_theta
theta = 2 * np.arctan(x)
v_phase = v_inf * np.sqrt(1 - np.arctan(x) / x)
v_total = np.sqrt(v_baryon**2 + v_phase**2)
rho_c = v_inf**2 / (4 * np.pi * G * R_theta**2) / 1e9
print(f"rho_c = {rho_c:.5f} Msun/pc^3")
for radius in (5, 10, 20, 30):
    i = np.argmin(np.abs(r - radius))
    print(radius, "kpc: theta", round(np.degrees(theta[i])), "deg, baryons",
          round(v_baryon[i]), "km/s, total", round(v_total[i]), "km/s")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].plot(r, v_baryon, color="#888888", lw=2, label="Baryons alone")
axes[0].plot(r, v_phase, color="#7d5ba6", ls=":", lw=2, label="Phase component alone")
axes[0].plot(r, v_total, color="#1f6f8b", lw=2.6, label="Baryons + phase lacuna")
axes[0].axvline(R_theta, color="#b8a6d9", lw=1.2)
axes[0].set_xlabel("Radius r (kpc)"); axes[0].set_ylabel("Circular velocity (km/s)")
axes[0].set_title("Toy rotation curve"); axes[0].grid(alpha=0.2); axes[0].legend(frameon=False)
ax2 = axes[1]
ax2.plot(r, np.degrees(theta), color="#7d5ba6", lw=2.4, label="Phase theta(r)")
ax2.axhline(90, color="#b8a6d9", ls="--", lw=1.2)
ax2.axvline(R_theta, color="#b8a6d9", lw=1.2)
ax2.set_xlabel("Radius r (kpc)"); ax2.set_ylabel("theta (degrees)", color="#7d5ba6")
ax3 = ax2.twinx()
ax3.plot(r, 1 / (1 + x**2), color="#e08a2e", lw=2.4, label="rho_theta/rho_c")
ax3.set_ylabel("rho_theta/rho_c", color="#e08a2e")
ax2.set_title("Phase boundary: theta = 2 arctan(r/R_theta)")
ax2.grid(alpha=0.2)
fig.tight_layout()
fig.savefig(ROOT / "manuscript/figures/janus_complexe_rotation.png", dpi=200, bbox_inches="tight")
print("Figure written.")
