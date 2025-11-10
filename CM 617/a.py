# We'll generate the bifurcation-style plot of equilibria T* (x) vs rainfall R
# Model: x' = x ( r R (1 - x) - m - h a (1 - x)^n )
# Parameters:
r, m, a, n, h = 2.0, 1.0, 2.0, 2.0, 3.0

import numpy as np
import matplotlib.pyplot as plt

R = np.linspace(0, 6, 600)

# Always-present equilibrium x=0 (tree-free)
x0 = np.zeros_like(R)
# Stability for x=0: f'(0) = rR - m - ha
# Stable if f'(0) < 0  => R < (m + ha)/r
Rcrit = (m + h*a)/r  # 3.5

# Interior equilibria exist when the quadratic in u = 1-x has real roots:
#  ha u^n - rR u + m = 0  with n=2:  (h*a) u^2 - (rR) u + m = 0
# Solutions for u, then x = 1-u
ha = h*a
u_discriminant = (r*R)**2 - 4*ha*m

x_stable = np.full_like(R, np.nan)
x_unstable = np.full_like(R, np.nan)

mask = u_discriminant >= 0
sqrtD = np.zeros_like(R)
sqrtD[mask] = np.sqrt(u_discriminant[mask])

u1 = ((r*R) - sqrtD) / (2*ha)  # smaller root
u2 = ((r*R) + sqrtD) / (2*ha)  # larger root

x1 = 1 - u1  # corresponds to stable branch for n=2
x2 = 1 - u2  # corresponds to unstable branch for n=2

x_stable[mask] = x1[mask]
x_unstable[mask] = x2[mask]

# Plot
plt.figure(figsize=(8,5), dpi=150)
# x=0 branch: split by stability
plt.plot(R[R<=Rcrit], x0[R<=Rcrit], linestyle='solid', label='Stable')
plt.plot(R[R>Rcrit], x0[R>Rcrit], linestyle='dashed', label='Unstable')

# Interior branches
plt.plot(R[mask], x_stable[mask], linestyle='solid')
plt.plot(R[mask], x_unstable[mask], linestyle='dashed')

plt.ylim(-0.02,1.02)
plt.xlim(0,6)
plt.xlabel("Rainfall (R)")
plt.ylabel("Equilibrium tree cover T*")
plt.title("Stable (solid) vs. Unstable (dashed) equilibria")
# Build a custom legend entries for line styles
import matplotlib.lines as mlines
solid = mlines.Line2D([], [], linestyle='solid', label='Stable')
dashed = mlines.Line2D([], [], linestyle='dashed', label='Unstable')
plt.legend(handles=[solid, dashed], loc='upper left')
plt.grid(True, alpha=0.3)
plt.show()
