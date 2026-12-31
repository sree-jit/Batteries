
#!/usr/bin/env python3
"""
Battery Voltage and Theoretical Capacity Calculator

Uses DFT total energies to estimate average
intercalation voltage.

Energy inputs must be in eV per formula unit.
"""

import numpy as np
import matplotlib.pyplot as plt


def calculate_voltage(
    energy_initial,
    energy_final,
    lithium_energy,
    delta_x
):

    if delta_x <= 0:
        raise ValueError("delta_x must be positive.")

    voltage = -(
        energy_final
        - energy_initial
        - delta_x * lithium_energy
    ) / delta_x

    return voltage


def theoretical_capacity(
    electrons_per_formula,
    molar_mass
):

    FARADAY = 96485.33212

    capacity = (
        electrons_per_formula * FARADAY
        / (3.6 * molar_mass)
    )

    return capacity


def plot_voltage(compositions, voltages):

    plt.figure(figsize=(8, 5))

    plt.plot(
        compositions,
        voltages,
        marker="o"
    )

    plt.xlabel("Lithium Content (x)")
    plt.ylabel("Average Voltage (V)")

    plt.title("Battery Voltage Profile")

    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        "output/voltage_profile.png",
        dpi=300
    )

    plt.show()


if __name__ == "__main__":

    # Illustrative values only.
    # Replace with converged DFT energies.

    E_initial = -100.0
    E_final = -104.0
    E_lithium = -1.8

    delta_x = 1.0

    voltage = calculate_voltage(
        E_initial,
        E_final,
        E_lithium,
        delta_x
    )

    capacity = theoretical_capacity(
        electrons_per_formula=1,
        molar_mass=157.76
    )

    print("Battery Performance Descriptors")
    print("--------------------------------")

    print(f"Average voltage: {voltage:.3f} V")
    print(f"Theoretical capacity: {capacity:.2f} mAh/g")
