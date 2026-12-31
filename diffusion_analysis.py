
#!/usr/bin/env python3
"""
Lithium Diffusion Analysis

Input:
    output/md_trajectory.traj

Uses ASE trajectory coordinates.

Assumptions:
- Constant number of atoms.
- Consistent atom ordering.
- Periodic boundary conditions.
- Unwrapped trajectories are preferred.
"""

import numpy as np
import matplotlib.pyplot as plt

from ase.io import Trajectory


def calculate_msd(
    trajectory_file,
    element="Li",
    timestep_fs=1.0
):

    trajectory = Trajectory(trajectory_file)

    if len(trajectory) < 3:
        raise ValueError("Trajectory is too short.")

    initial = trajectory[0]

    indices = [
        atom.index
        for atom in initial
        if atom.symbol == element
    ]

    if not indices:
        raise ValueError(f"No {element} atoms found.")

    positions = []

    for atoms in trajectory:

        positions.append(
            atoms.get_positions()[indices]
        )

    positions = np.asarray(positions)

    # Calculate displacements from initial positions.
    # Trajectory should contain unwrapped coordinates.
    displacement = (
        positions - positions[0][None, :, :]
    )

    squared_displacement = np.sum(
        displacement**2,
        axis=2
    )

    msd = np.mean(
        squared_displacement,
        axis=1
    )

    time_ps = (
        np.arange(len(msd))
        * timestep_fs
        * 1e-3
    )

    return time_ps, msd


def calculate_diffusion(time_ps, msd):

    fit = np.polyfit(time_ps, msd, 1)

    slope = fit[0]

    # Angstrom^2/ps -> cm^2/s
    diffusion = slope / 6.0 * 1e-4

    return diffusion


if __name__ == "__main__":

    time, msd = calculate_msd(
        "output/md_trajectory.traj",
        element="Li",
        timestep_fs=1.0
    )

    diffusion = calculate_diffusion(
        time,
        msd
    )

    print("Lithium Diffusion Analysis")
    print("--------------------------")

    print(
        f"Diffusion coefficient: "
        f"{diffusion:.5e} cm^2/s"
    )

    plt.figure(figsize=(8, 5))

    plt.plot(time, msd)

    plt.xlabel("Time (ps)")
    plt.ylabel("MSD (Angstrom^2)")

    plt.title("Lithium Mean Squared Displacement")

    plt.tight_layout()

    plt.savefig(
        "output/lithium_msd.png",
        dpi=300
    )

    plt.show()
