# ćwiczenie 29

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

plt.rcParams["figure.figsize"] = (16,9)

def curve_1(x,a,b): 
    return a*x + b

def curve_2(x,a,b): 
    return a*x**(1.08) + b

def zakryte():
    t_0 = 23.5
    L_0 = 0.875
    uL_0 = 0.002

    U = [0.4, 0.9, 1.3, 1.7, 2.2, 2.6, 3.0, 3.4, 3.9, 4.3, 4.7, 5.1, 5.5, 5.9]
    uU = [(U[i]*0.01 + 0.1)/np.sqrt(3) for i in range(len(U))]

    I = [0.1*(i+1) for i in range(14)]
    uI = [(I[i]*0.01 + 0.01)/np.sqrt(3) for i in range(len(I))]

    P = [U[i]*I[i] for i in range(len(U))]
    uP = [np.sqrt((I[i]*uU[i])**2 + (U[i]*uI[i])**2) for i in range(len(U))]

    t = [24.1, 25.8, 27.7, 30.5, 33.3, 37.2, 41.6, 46.5, 51.1, 56.5, 63.2, 70.2, 77.6, 84.2]
    ut = 0.5

    dT = [t[i] - t_0 for i in range(len(t))]
    udT = np.sqrt(0.5**2 + 0.5**2)

    dL = [0, 0.01, 0.03, 0.06, 0.09, 0.13, 0.19, 0.25, 0.32, 0.39, 0.44, 0.53, 0.60, 0.70]
    udL = 0.01/np.sqrt(3)

    frac_L = [dL[i]/(L_0*1000) for i in range(len(dL))]
    ufrac_L = [np.sqrt((udL/(L_0*1000))**2 + (dL[i]*uL_0/(L_0**2*1000))**2) for i in range(len(dL))]


    plt.title('Wykres zależności względnego wydłużenia drutu od przyrostu temperatury dla zamkniętej komory')
    plt.xlabel('ΔT [◦C]')
    plt.ylabel('ΔL/Lo')

    plt.plot(dT, frac_L, 'ro')
    for i in range(len(dT)):
        plt.errorbar(dT[i], frac_L[i], xerr=udT, color='red', capsize=4)

    popt, pcov = curve_fit(curve_1, dT, frac_L)
    line = np.linspace(dT[0], dT[-1])
    plt.plot(line, curve_1(line, *popt))

    alfa = popt[0]

    plt.show()

    plt.title('Wykres zależności mocy od różnicy temperatur dla zamkniętej komory')
    plt.xlabel('ΔT [◦C]')
    plt.ylabel('P [W]')

    plt.plot(dT, P, 'ro')
    for i in range(len(dT)):
        plt.errorbar(dT[i], P[i], xerr=udT, color='red', capsize=4)
    for i in range(8,len(dT)):
        plt.errorbar(dT[i], P[i], yerr=uP[i], color='red', capsize=4)

    popt, pcov = curve_fit(curve_2, dT, P)
    line = np.linspace(dT[0], dT[-1])
    plt.plot(line, curve_2(line, *popt))

    plt.show()

def otwarte():
    t_0 = 25.4

    U = [0.4, 0.9, 1.3, 1.7, 2.1, 2.6, 3.0, 3.4]
    uU = [(U[i]*0.01 + 0.1)/np.sqrt(3) for i in range(len(U))]

    I = [0.1*(i+1) for i in range(8)]
    uI = [(I[i]*0.01 + 0.01)/np.sqrt(3) for i in range(len(I))]

    P = [U[i]*I[i] for i in range(len(U))]
    uP = [np.sqrt((I[i]*uU[i])**2 + (U[i]*uI[i])**2) for i in range(len(U))]

    t = [25.6, 26.5, 27.6, 29.6, 32.1, 34.3, 37.6, 40.9]
    ut = 0.5

    dT = [t[i] - t_0 for i in range(len(t))]
    udT = np.sqrt(0.5**2 + 0.5**2)


    plt.title('Wykres zależności mocy od różnicy temperatur dla otwartej komory')
    plt.xlabel('ΔT [◦C]')
    plt.ylabel('P [W]')

    plt.plot(dT, P, 'ro')
    for i in range(len(dT)):
        plt.errorbar(dT[i], P[i], xerr=udT, color='red', capsize=4)
    for i in range(3,len(dT)):
        plt.errorbar(dT[i], P[i], yerr=uP[i], color='red', capsize=4)

    popt, pcov = curve_fit(curve_2, dT, P)
    line = np.linspace(dT[0], dT[-1])
    plt.plot(line, curve_2(line, *popt))

    plt.show()

zakryte()
otwarte()