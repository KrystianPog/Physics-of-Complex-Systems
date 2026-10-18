# ćwiczenie 100b

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def curve_1(x,a,b): 
    return a*x + b

def curve_2(x,a,b): 
    return a*x**2 + b

def opornik():
    I = [24.1, 35.9, 47.6, 58.8, 71.8, 92.8]
    I_err = [(I[i]*0.012 + 0.1)/np.sqrt(3) for i in range(len(I))]
    U = [2.9, 4.23, 5.74, 7.09, 8.67, 11.19]

    plt.rcParams["figure.figsize"] = (16,9)

    plt.title('Wykres zależności napięcia od natężenia dla opornika')
    plt.xlabel('I [mA]')
    plt.ylabel('U [A]')

    plt.plot(I, U, 'ro', label='pomiary')
    for i in range(len(I)):
        plt.errorbar(I[i], U[i], xerr=I_err[i], color='red', capsize=4)

    popt, pcov = curve_fit(curve_1, I, U)
    line = np.linspace(24.1, 92.8)
    plt.plot(line, curve_1(line, *popt))

    plt.legend()
    plt.show()

def żarówka():
    U = [2.84, 4.19, 5.64, 8.62, 11.24]
    I = [41.6, 52, 61.9, 79.5, 92.9]
    I_err = [(I[i]*0.012 + 0.1)/np.sqrt(3) for i in range(len(I))]
    P = [U[i]*I[i] for i in range(len(U))]

    plt.rcParams["figure.figsize"] = (16,9)

    plt.title('Wykres zależności mocy od natężenia dla żaówki')
    plt.xlabel('I [mA]')
    plt.ylabel('P [mW]')

    plt.plot(I, P, 'ro', label='pomiary')
    for i in range(len(I)):
        plt.errorbar(I[i], P[i], xerr=I_err[i], color='red', capsize=4)

    popt, pcov = curve_fit(curve_2, I, P)
    line = np.linspace(41.6, 92.9)
    plt.plot(line, curve_2(line, *popt))

    plt.legend()
    plt.show()

opornik()
żarówka()