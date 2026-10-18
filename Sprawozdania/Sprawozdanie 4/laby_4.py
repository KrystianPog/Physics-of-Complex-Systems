# ćwiczenie 54

import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import Rbf

plt.rcParams["figure.figsize"] = (16,9)

def R1_L3_C3():
    f = [250, 500, 750, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1750, 1760, 1770, 1800, 1850, 1900, 1950, 2000, 2100, 2200, 2300, 2400, 2500, 2750, 2900, 3000, 3500, 4000, 5000, 6000, 7000]
    uf = [(f[i]*0.01 + 1)/np.sqrt(3) for i in range(len(f))]
    I = [0.36, 0.63, 1.3, 1.82, 2.46, 3.02, 3.72, 4.66, 5.15, 6.75, 8.32, 8.79, 8.80, 8.79, 8.61, 8.33, 7.84, 7.42, 6.97, 6.03, 5.24, 4.56, 4.07, 3.65, 2.88, 2.54, 2.36, 1.71, 1.32, 0.80, 0.45, 0.26]
    uI = [(I[i]*0.025 + 0.03)/np.sqrt(3) for i in range(len(I))]

    Uc = 3.244
    uUc = (Uc*0.008 + 0.003)/np.sqrt(3)

    L = 0.033
    uL = 0.033*0.1

    C = 1/(L*(2*np.pi*1760)**2)
    uC = 1/((2*np.pi)**2)*np.sqrt((uL/(2*(1760**2)*(L**2)))**2 + (18.6/((1760**3)*(L)))**2)

    x = np.linspace(f[0], f[-1], 1000)
    rbf = Rbf(f, I, function = 'thin_plate', smooth = 0.001)

    plt.plot(x,rbf(x))
    plt.plot(f,I, 'bo', label='pomiary dla R1_L3_C3')
    for i in range(8,22):
        plt.errorbar(f[i], I[i], yerr=uI[i], color='blue', capsize=4)
    for j in range(28,len(f)):
        plt.errorbar(f[j], I[j], xerr=uf[j], color='blue', capsize=4)

def R1_L3_C1():
    f = [500, 1000, 2000, 3000, 3500, 3600, 3700, 3800, 3850, 3870, 3880, 3890, 3900, 4000, 4100, 4200, 4300, 4400, 4500, 5000, 6000, 7000, 8000]
    uf = [(f[i]*0.01 + 1)/np.sqrt(3) for i in range(len(f))]
    I = [0.12, 0.17, 0.66, 1.92, 4.32, 5.33, 5.71, 6.22, 6.26, 6.21, 6.16, 6.06, 6.00, 5.76, 5.45, 5.05, 4.51, 4.02, 3.58, 2.25, 1.06, 0.46, 0.21]
    uI = [(I[i]*0.025 + 0.03)/np.sqrt(3) for i in range(len(I))]

    Uc = 4.99
    uUc = (Uc*0.008 + 0.03)/np.sqrt(3)

    L = 0.033
    uL = 0.033*0.1

    C = 1/(L*(2*np.pi*3850)**2)
    uC = 1/(2*np.pi)**2*np.sqrt((uL/(2*(3850**2)*(L**2)))**2 + (39.5/((3850**3)*(L)))**2)

    x = np.linspace(f[0], f[-1], 1000)
    rbf = Rbf(f, I, function = 'thin_plate', smooth = 0.001)

    plt.plot(x,rbf(x))
    plt.plot(f,I, 'ro', label='pomiary dla R1_L3_C1')
    for i in range(4,len(f)):
        plt.errorbar(f[i], I[i], yerr=uI[i], color='red', capsize=4)
    for j in range(19,len(f)):
        plt.errorbar(f[j], I[j], xerr=uf[j], color='red', capsize=4)

def R2_L3_C1():
    f = [1000, 2000, 3000, 3500, 3600, 3700, 3800, 3830, 3840, 3850, 3860, 3870, 3880, 3900, 4000, 4100, 4200, 4300, 4400, 4500, 5000, 6000, 7000]
    uf = [(f[i]*0.01 + 1)/np.sqrt(3) for i in range(len(f))]
    I = [0.35, 0.64, 1.9, 3.98, 4.46, 5.17, 5.46, 5.51, 5.52, 5.52, 5.52, 5.52, 5.51, 5.47, 5.26, 4.95, 4.56, 4.17, 3.81, 3.46, 2.24, 1.08, 0.56]
    uI = [(I[i]*0.025 + 0.03)/np.sqrt(3) for i in range(len(I))]

    Uc = 4.48
    uUc = (Uc*0.008 + 0.03)/np.sqrt(3)

    L = 0.033
    uL = 0.033*0.1

    C = 1/(L*(2*np.pi*3860)**2)
    uC = 1/(2*np.pi)**2*np.sqrt((uL/(2*(3860**2)*(L**2)))**2 + (39.6/((3860**3)*(L)))**2)

    x = np.linspace(f[0], f[-1], 1000)
    rbf = Rbf(f, I, function = 'thin_plate', smooth = 0.001)

    plt.plot(x,rbf(x))
    plt.plot(f,I, 'go', label='pomiary dla R2_L3_C1')
    for i in range(4,18):
        plt.errorbar(f[i], I[i], yerr=uI[i], color='green', capsize=4)
    for j in range(21,len(f)):
        plt.errorbar(f[j], I[j], xerr=uf[j], color='green', capsize=4)

    plt.title('Wykres zależności Natężenia od częstotliwości')
    plt.xlabel('f [Hz]')
    plt.ylabel('I [mA]')
    plt.legend()
    plt.show()

R1_L3_C3()
R1_L3_C1()
R2_L3_C1()