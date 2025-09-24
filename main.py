import math
import csv
from multiprocessing import Pool

# Parametri sistema
g = 9.81
L1 = 1.0
L2 = 1.0
m1 = 1.0
m2 = 1.0

dt = 0.01
T = 10.0

# Racunanje izvoda,ugaonih brzina i uglova
def izracunaj_akceleracije(theta1, theta2, omega1, omega2):
    delta = theta2 - theta1
    den1 = (m1 + m2) * L1 - m2 * L1 * math.cos(delta) ** 2
    den2 = (L2 / L1) * den1

    a1 = (m2 * L1 * omega1**2 * math.sin(delta) * math.cos(delta) +
          m2 * g * math.sin(theta2) * math.cos(delta) +
          m2 * L2 * omega2**2 * math.sin(delta) -
          (m1 + m2) * g * math.sin(theta1)) / den1

    a2 = (-m2 * L2 * omega2**2 * math.sin(delta) * math.cos(delta) +
          (m1 + m2) * (g * math.sin(theta1) * math.cos(delta) -
          L1 * omega1**2 * math.sin(delta) -
          g * math.sin(theta2))) / den2

    return a1, a2

# Ojlerov korak
def ojlerov_korak(theta1, theta2, omega1, omega2, dt):
    a1, a2 = izracunaj_akceleracije(theta1, theta2, omega1, omega2)
    theta1_novo = theta1 + omega1 * dt
    theta2_novo = theta2 + omega2 * dt
    omega1_novo = omega1 + a1 * dt
    omega2_novo = omega2 + a2 * dt
    return theta1_novo, theta2_novo, omega1_novo, omega2_novo

def simulacija(args):
    theta1, theta2, omega1, omega2, dt, T, fajl = args
    n = int(T / dt)

    with open(fajl, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['t', 'theta1', 'theta2', 'omega1', 'omega2'])

        for i in range(n):
            t = i * dt
            if abs(t - round(t)) < 1e-9:  
                writer.writerow([round(t), theta1, theta2, omega1, omega2])

            theta1, theta2, omega1, omega2 = ojlerov_korak(theta1, theta2, omega1, omega2, dt)

    print(f"Simulacija završena! Rezultati su u {fajl}")

if __name__ == "__main__":

    pocetni_uslovi = [
        (math.pi/2, math.pi/2, 0.0, 0.0, dt, T, "sim1.csv"),
        (math.pi/3, math.pi/2, 0.0, 0.0, dt, T, "sim2.csv"),
        (math.pi/4, math.pi/3, 0.0, 0.0, dt, T, "sim3.csv")
    ]

    with Pool(processes=3) as pool:
        pool.map(simulacija, pocetni_uslovi)
