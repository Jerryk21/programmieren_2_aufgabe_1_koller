import os
from pdb import main
from numpy.f2py import main

import numpy as np
from sort import bubble_sort
import matplotlib.pyplot as plt

def load_data(file_path):

    # Specify the file path
    #file_path = 'activity.csv'

    # Use numpy.genfromtxt to read the CSV data from the file into a NumPy array
    data_array = np.genfromtxt(file_path, delimiter=',', dtype=None, names=True)

    # Transpose the array to have each column in a separate NumPy array
    column_names = data_array.dtype.names
    column_arrays = {column: data_array[column] for column in column_names}

    # Print each column
    #for column, array in column_arrays.items():
    #    print(f"{column}: {array}")

    return column_arrays

def time(power_W, sampling_rate=1):
   
    sec = len(power_W) / sampling_rate
    return [i / 60 for i in range(len(power_W))]


def plot(power_W):
    x = time(power_W)

    plt.figure()
    plt.plot(x, power_W)

    plt.xlabel("Zeit (Minuten)")
    plt.ylabel("Leistung (W)")
    plt.title("Power Curve (Bubble Sort)")

    os.makedirs("figures", exist_ok=True)
    plt.savefig("figures/power_curve.png", dpi=300)

    plt.show()
    plt.close()

if __name__ == "__main__":
    data = load_data('activity.csv')
    power_W = data['PowerOriginal']
    print(power_W)
    sorted_power_W = bubble_sort(power_W)
    print(sorted_power_W[::-1])
    plot(sorted_power_W)
