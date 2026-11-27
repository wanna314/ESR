import numpy as np

def gaussmeter(V, fullrange = 1): # V in mV
    return fullrange * V * 0.00105946 # in G

def gaussmeter_uncertainty(V, fullrange = 1): # V in mV
    field = V * fullrange * 0.00105946
    return fullrange * 6.84047979e-06


def coil(I):
    return 1909.6 * I # in G

def coil_uncertainty(I, sigma_I):
    return np.sqrt((1909.6 * sigma_I) ** 2 + (I * 24.9) ** 2)

def new_coil(I, ignore_offset = False):
    if ignore_offset:
        return 1715 * I
    else:
        return 1715 * I - 37.8

def new_coil_uncertainty(I, sigma_I):
    return np.sqrt((1715 * sigma_I) ** 2 + (I * 21) ** 2)
    