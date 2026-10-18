# Model Isinga

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
from numba import jit


@jit
def neighbors(matrix: np.matrix, x: int, y: int) -> np.ndarray:
    L = len(matrix)
    top = (x-1, y)
    bottom = ((x+1)%L, y)
    right = (x, (y+1)%L)
    left = (x, y-1)

    return np.array([matrix[top], matrix[bottom], matrix[right], matrix[left]])


@jit
def energy(matrix: np.matrix, x: int, y: int, h: float = 0) -> int:
    return 2*matrix[x,y]*np.sum(neighbors(matrix,x,y)) + 2*h*matrix[x,y]


@jit
def update_matrix(matrix, t, repeats=1, h=0):
    rng = np.random.default_rng()

    L = len(matrix)

    for _ in range(repeats):
        for _ in range(L**2):
            x,y = rng.integers(0,L,size=2)
            E = energy(matrix,x,y,h)

            if E <= 0 or rng.uniform() < np.exp(-E/t):
                matrix[x,y] *= -1


@jit
def spins(L, temp, stops):
    rng = np.random.default_rng()
    tab = np.array([-1,1], dtype=int)
    matrix = rng.choice(tab, size=(L,L))

    vals = np.empty(len(stops)+1, dtype=np.ndarray)
    for i,step in enumerate(stops):
        vals[i] = np.copy(matrix)

        update_matrix(matrix,temp,step)  

    vals[-1] = np.copy(matrix)

    file_name = f'spins_L{L}_T{temp}'
    np.savez(file_name + '.npz', list(vals))

def show_spins(L, temp):
    file_name = f'C:/Users/kryst/Desktop/Semestr 4/Fizyka/Projekt/spins_L{L}_T{temp}'
    data = np.load(file_name + '.npz')

    vals = data['arr_0']

    def my_func(i):
        ax.cla()
        plt.imshow(vals[i], cmap='seismic')
        plt.xlabel(f'Krok: {i}')
        plt.title(rf'Konfiguracja spinów dla sieci ${L}x{L}$ i $T = {temp}^\circ C$')

    fig, ax = plt.subplots(1,1)
    anim = FuncAnimation(fig = fig, func = my_func, frames = len(vals), interval = 200, blit = False)
    anim.save(file_name + '.gif')

    plt.show()

#spins(80,1,range(100))
#show_spins(80,1.5,range(100))


@jit
def trajectories(L, temp, steps, size):
    rng = np.random.default_rng()
    tab = np.array([-1,1])

    vals = np.empty(size, dtype=np.ndarray)
    m = np.empty(steps, dtype=float)
    for i in range(size):
        matrix = rng.choice(tab, size=(L,L))

        for step in range(steps):
            m[step] = (np.sum(matrix)/L**2)
            update_matrix(matrix,temp)

        vals[i] = np.copy(m)
        plt.plot(range(steps), m)

    file_name = f'trajectories_L{L}_T{temp}'
    np.savez(file_name + '.npz', list(vals))

    plt.title(rf'{size} trajektorii dla sieci ${L}x{L}$ i $T = {temp}^\circ C$')
    plt.xlabel('t [MCS]')
    plt.ylabel('m')
    plt.savefig(file_name + '.png')
    plt.show()

#trajectories(80, 1, 2401, 10)


@jit
def time_magnetization(L):
    temp = np.arange(0.5, 3.6, 0.1)
    vals = np.empty(len(L), dtype=np.ndarray)

    for i,l in enumerate(L):
        m = np.empty(len(temp), float)

        for j,t in enumerate(temp):
            matrix = np.ones(shape=(l,l))
            update_matrix(matrix, t, 40000)

            repeats = np.empty(10000, dtype=float)

            for k in range(10000):
                update_matrix(matrix, t)
                repeats[k] = np.abs(np.sum(matrix)/l**2)

            m[j] = np.mean(repeats)

        vals[i] = m

    file_name = f'time_magnetization'
    np.savez(file_name + '.npz', list(vals))

def show_time_magnetization(L):
    file_name = f'C:/Users/kryst/Desktop/Semestr 4/Fizyka/Projekt/time_magnetization'
    data = np.load(file_name + '.npz')

    vals = data['arr_0']
    temp = np.arange(0.5, 3.6, 0.1)

    markers = ['o-', '^-', 's-', 'D-']

    for i,val in enumerate(vals):
        plt.plot(temp, val, markers[i], label=f'L={L[i]}')

    plt.title(r'Średnia po czasie dla $K_0 = 40 \, 000 \ MCS$, $K = 50 \, 000 \ MCS$')
    plt.xlabel(r'$T^*$')
    plt.ylabel(r'$\left< m \right>$')
    plt.legend()

    name = 'time_magnetization'
    plt.savefig(name + '.png')
    plt.show()

#time_magnetization([10,20,40,80])
#show_time_magnetization([10,20,40,80])


@jit
def ensemble_magnetization(L):
    temp = np.arange(0.5, 3.6, 0.1)
    vals = np.empty(len(L), dtype=np.ndarray)

    for i,l in enumerate(L):
        m = np.empty(len(temp), float)

        for j,t in enumerate(temp):
            repeats = np.empty(100, dtype=float)

            for k in range(100):
                matrix = np.ones(shape=(l,l))
                update_matrix(matrix, t, 10000)

                repeats[k] = np.abs(np.sum(matrix)/l**2)

            m[j] = np.mean(repeats)

        vals[i] = m

    file_name = f'ensemble_magnetization'
    np.savez(file_name + '.npz', list(vals))

def show_ensemble_magnetization(L):
    file_name = f'C:/Users/kryst/Desktop/Semestr 4/Fizyka/Projekt/ensemble_magnetization'
    data = np.load(file_name + '.npz')

    vals = data['arr_0']
    temp = np.arange(0.5, 3.6, 0.1)

    markers = ['o-', '^-', 's-', 'D-']

    for i,val in enumerate(vals):
        plt.plot(temp, val, markers[i], label=f'L={L[i]}')

    plt.title(r'Średnia po zespole dla $100$ trajektorii i $K = 10 \, 000 \ MCS$')
    plt.xlabel(r'$T^*$')
    plt.ylabel(r'$\left< m \right>$')
    plt.legend()

    name = f'ensemble_magnetization'
    plt.savefig(name + '.png')
    plt.show()

#ensemble_magnetization([10,20,40,80])
#show_ensemble_magnetization([10,20,40,80])


@jit
def histeresis(L, temp, steps, d):
    for l in L:
        for t in temp:
            matrix_plus = np.ones(shape=(l,l))
            m_plus = np.empty(steps)
            h_plus = 0.6
            h_plus_vals = np.empty(steps)

            for step in range(steps):
                update_matrix(matrix_plus, t, h=h_plus)
                m_plus[step] = np.mean(matrix_plus)
                h_plus_vals[step] = h_plus

                if step%d == 0:
                    h_plus -= 1.2/(steps/d)

            matrix_minus = -np.ones(shape=(l,l))
            m_minus = np.empty(steps)
            h_minus = -0.6
            h_minus_vals = np.empty(steps)

            for step in range(steps):
                update_matrix(matrix_minus, t, h=h_minus)
                m_minus[step] = np.mean(matrix_minus)
                h_minus_vals[step] = h_minus

                if step%d == 0:
                    h_minus += 1.2/(steps/d)

            m = np.append(m_plus,m_minus)
            h_vals = np.append(h_plus_vals,h_minus_vals)

            file_name = f'histeresis_L{l}_T{t}'
            np.savez(file_name + '.npz', [h_vals, m])

def show_histeresis(L, temp):
    for l in L:
        for t in temp:
            file_name = f'C:/Users/kryst/Desktop/Semestr 4/Fizyka/Projekt/histeresis_L{l}_T{t}'
            data = np.load(file_name + '.npz')

            h, m = data['arr_0']

            plt.scatter(h[::10], m[::10], s=3, label=rf'$T = {t}^\circ C$')

        plt.legend(loc='center right')
        plt.xlabel(r'$h$')
        plt.ylabel(r'$m$')
        plt.title(rf'Histereza dla sieci ${l}x{l}$')

        name = f'histeresis_L{l}'
        plt.savefig(name + '.png')
        plt.show()

histeresis([10,20,40,80],[1.5,1.8,2,2.27],10**4,200)
#show_histeresis([10,20,40,80],[1.5,1.8,2,2.27])