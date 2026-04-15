import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# ODE system: dx/dt = αx - βxy, dy/dt = δxy - γy
# x = prey, y = predator
def predator_prey(y, t, alpha, beta, delta, gamma):
    x, y_pop = y  # Unpack current populations
    dxdt = alpha * x - beta * x * y_pop
    dydt = delta * x * y_pop - gamma * y_pop
    return [dxdt, dydt]

# Parameters (growth/death rates)
alpha, beta, delta, gamma = 1.1, 0.4, 0.1, 1.5

# Initial conditions: [prey, predator]
y0 = [40, 9]

# Time points (0 to 15 days)
t = np.linspace(0, 15, 300)

# Solve ODE
solution = odeint(predator_prey, y0, t, args=(alpha, beta, delta, gamma))

# Plot results
plt.plot(t, solution[:, 0], 'b-', label='Prey')
plt.plot(t, solution[:, 1], 'r-', label='Predator')
plt.xlabel('Time (days)')
plt.ylabel('Population')
plt.legend()
plt.grid(True)
plt.title('Predator-Prey Model')
plt.show()