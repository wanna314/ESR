import numpy as np

def gaussmeter(V, fullrange = 1): # V in mV
    return fullrange * V * 0.00105946 # in G

def gaussmeter_uncertainty(V, fullrange = 1): # V in mV
    field = V * fullrange * 0.00105946
    return fullrange * 6.84047979e-06

