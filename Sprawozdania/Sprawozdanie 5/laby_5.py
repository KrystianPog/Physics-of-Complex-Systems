# ćwiczenie 48

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

plt.rcParams["figure.figsize"] = (16,9)
prop_cycle = plt.rcParams['axes.prop_cycle']
colors = prop_cycle.by_key()['color']
niebieski = colors[0]

def curve_1(x, a, b): 
    return a*x+b

def niebieska():
    U = [1.64, 1.74, 1.84, 1.94, 2.04, 2.14, 2.24, 2.34, 2.44, 2.54, 2.64, 2.74, 2.84, 2.90, 2.95, 2.99, 3.02, 3.05, 3.08, 3.10, 3.13, 3.15, 3.17, 3.19, 3.21, 3.22, 3.24, 3.26, 3.27]
    uU = [(0.005*U[i] + 0.01)/np.sqrt(3) for i in range(len(U))]

    I = [0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0008, 0.0040, 0.0171, 0.0752, 0.3384, 1.149, 2.138, 3.146, 4.18, 5.16, 6.16, 7.18, 8.16, 9.18, 10.15, 11.16, 12.19, 13.13, 14.11, 15.11, 16.14, 16.59]
    uI = [(0.014*I[i] + 0.0003)/np.sqrt(3) for i in range(12)] + [(0.014*I[i] + 0.003)/np.sqrt(3) for i in range(12,15)] + [(0.014*I[i] + 0.03)/np.sqrt(3) for i in range(15,len(I))]

    lamb = 455
    ulamb = 10/np.sqrt(3)

    popt, pcov = curve_fit(curve_1, U[13:], I[13:])
    a = popt[0]
    ua = np.sqrt(np.diag(pcov)[0])
    b = popt[1]
    ub = np.sqrt(np.diag(pcov)[1])

    Ub = -b/a
    uUb = np.sqrt((ub/a)**2 + ((b*ua)/(a**2))**2)

    h = (1.602176634*10**(-19)*lamb*10**(-9)*Ub)/(299792458)
    uh = np.sqrt(((1.602176634*10**(-19)*ulamb*10**(-9)*Ub)/(299792458))**2 + ((1.602176634*10**(-19)*lamb*10**(-9)*uUb)/(299792458))**2)

    print(h, uh)

    line = np.linspace(Ub, U[-1] + 0.018)
    plt.plot(line, curve_1(line, *popt), color='red', label=f'dopasowanie SciPy: y = {a:.2f}x - {abs(b):.2f}')

    plt.scatter(U,I, label='pomiary')
    plt.errorbar(U, I, xerr=uU, capsize=4, fmt='.')
    plt.errorbar(U[25:], I[25:], yerr=uI[25:], capsize=4, fmt='.', color=niebieski)

    plt.xlabel('U[V]')
    plt.ylabel('I[A]')
    plt.title('Wykres charakterystyki prądowo-napięciowej dla niebieskiej diody elektroluminescencyjnej')
    plt.grid()
    plt.legend()
    plt.show()

    for i in range(len(U)):
        print('\cline{1-5}')
        print(f'{chr(92)}textbf{chr(123)}{i+1}{chr(125)} & {U[i]}0 & {str(uU[i]+0.001)[0:5]} & {I[i]} & {uI[i]} &&&&&& {chr(92)}{chr(92)} ')

def czerwona():
    U = [1.39, 1.49, 1.59, 1.69, 1.79, 1.83, 1.85, 1.87, 1.89, 1.90, 1.91, 1.93, 1.94, 1.95, 1.95, 1.96, 1.97, 1.98, 1.98, 1.99, 1.99, 2.00, 2.01, 2.01, 2.01, 2.02, 2.02, 2.03, 2.03, 2.04, 2.04, 2.04, 2.04]
    uU = [(0.005*U[i] + 0.03)/np.sqrt(3) for i in range(len(U))]

    I = [0.0001, 0.0009, 0.0086, 0.0805, 0.914, 1.917, 2.916, 3.911, 4.92, 5.93, 6.90, 7.94, 8.91, 9.96, 10.98, 12.00, 13.03, 14.06, 15.11, 16.20, 17.18, 18.18, 19.22, 20.16, 21.16, 22.22, 23.28, 24.42, 25.33, 26.22, 27.29, 28.36, 28.69]
    uI = [(0.014*I[i] + 0.0003)/np.sqrt(3) for i in range(4)] + [(0.014*I[i] + 0.003)/np.sqrt(3) for i in range(4,7)] + [(0.014*I[i] + 0.03)/np.sqrt(3) for i in range(7,len(I))]

    lamb = 619
    ulamb = 10/np.sqrt(3)

    popt, pcov = curve_fit(curve_1, U[19:], I[19:])
    a = popt[0]
    ua = np.sqrt(np.diag(pcov)[0])
    b = popt[1]
    ub = np.sqrt(np.diag(pcov)[1])

    Ub = -b/a
    uUb = np.sqrt((ub/a)**2 + ((b*ua)/(a**2))**2)

    h = (1.602176634*10**(-19)*lamb*10**(-9)*Ub)/(299792458)
    uh = np.sqrt(((1.602176634*10**(-19)*ulamb*10**(-9)*Ub)/(299792458))**2 + ((1.602176634*10**(-19)*lamb*10**(-9)*uUb)/(299792458))**2)

    print(h, uh)

    line = np.linspace(Ub, U[-1] + 0.006)
    plt.plot(line, curve_1(line, *popt), color='red', label=f'dopasowanie SciPy: y = {a:.2f}x - {abs(b):.2f}')

    plt.scatter(U, I, label='pomiary')
    plt.errorbar(U, I, xerr=uU, capsize=4, fmt='.')
    plt.errorbar(U[28:], I[28:], yerr=uI[28:], capsize=4, fmt='.', color=niebieski)

    plt.xlabel('U[V]')
    plt.ylabel('I[A]')
    plt.title('Wykres charakterystyki prądowo-napięciowej dla czerwonej diody elektroluminescencyjnej')
    plt.grid()
    plt.legend()
    plt.show()

    for i in range(len(U)):
        print('\cline{1-5}')
        print(f'{chr(92)}textbf{chr(123)}{i+1}{chr(125)} & {U[i]}0 & {str(uU[i]+0.001)[0:5]} & {I[i]} & {uI[i]} &&&&&& {chr(92)}{chr(92)} ')

niebieska()
czerwona()