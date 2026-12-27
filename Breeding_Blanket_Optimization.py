"""
Simplified breeding-blanket optimization
Surrogate models for TBR, peak structure temperature, and magnet heating.
Maximizes TBR subject to T_struct < 550 C and Q_magnet < limit.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import differential_evolution, NonlinearConstraint

# ------------------------------------------------------------------
# Surrogate models (illustrative – replace with real neutronics/thermal later)
# ------------------------------------------------------------------
def TBR(blanket_thick, Li6_enrich):
    """Tritium breeding ratio – rises with thickness and enrichment, then saturates."""
    return 1.25 * (1 - np.exp(-blanket_thick / 0.35)) * (0.6 + 0.4 * Li6_enrich)

def T_struct(blanket_thick, channel_spacing):
    """Peak structural temperature [C] – worse with thicker blanket or wider channels."""
    return 320 + 180 * blanket_thick + 40 * channel_spacing

def Q_magnet(blanket_thick, shield_thick):
    """Magnet nuclear heating [kW/m3] – falls exponentially with total shielding."""
    return 50 * np.exp(-(blanket_thick + shield_thick) / 0.25)

# ------------------------------------------------------------------
# Optimization
# ------------------------------------------------------------------
def objective(x):
    bt, st, en, cs = x
    return -TBR(bt, en)

def cons_fun(x):
    bt, st, en, cs = x
    return [550 - T_struct(bt, cs),
            5.0 - Q_magnet(bt, st)]

nlc = NonlinearConstraint(cons_fun, 0, np.inf)

bounds = [(0.3, 0.8),
          (0.2, 0.6),
          (0.3, 0.9),
          (0.01, 0.05)]

result = differential_evolution(objective, bounds,
                                constraints=nlc,
                                seed=42, popsize=15)

bt, st, en, cs = result.x
print(f"Optimal blanket thickness : {bt:.3f} m")
print(f"Optimal shield thickness  : {st:.3f} m")
print(f"Optimal Li-6 enrichment   : {en:.2f}")
print(f"Optimal channel spacing   : {cs:.3f} m")
print(f"Achieved TBR              : {-result.fun:.3f}")
print(f"Peak structure T          : {T_struct(bt, cs):.1f} C")
print(f"Magnet heating            : {Q_magnet(bt, st):.2f} kW/m3")

# ------------------------------------------------------------------
# Simple visualization of the trade-off (blanket thickness vs enrichment)
# ------------------------------------------------------------------
bt_range = np.linspace(0.3, 0.8, 40)
en_range = np.linspace(0.3, 0.9, 40)
BT, EN = np.meshgrid(bt_range, en_range)
TBR_grid = TBR(BT, EN)
# Mask infeasible points (using mid-range shield & spacing)
T_grid = T_struct(BT, 0.03)
feasible = T_grid < 550

plt.figure(figsize=(7, 5))
cs = plt.contourf(BT, EN, TBR_grid, levels=20, cmap='viridis')
plt.colorbar(cs, label='TBR')
plt.contour(BT, EN, feasible, levels=[0.5], colors='r', linewidths=2)
plt.plot(bt, en, 'w*', markersize=15, label='Optimum')
plt.xlabel('Blanket thickness [m]')
plt.ylabel('Li-6 enrichment')
# plt.title('TBR trade-off surface\n(red line = approximate thermal feasibility boundary)')
plt.title('TBR trade-off surface')
plt.legend()
plt.tight_layout()
plt.show()