
#!/usr/bin/env python3
"""
Battery Electrode Structure Preparation
Example: Lithium Iron Phosphate (LiFePO4)

Input:
    input/LiFePO4.cif

Output:
    output/LiFePO4_supercell.cif
    output/LiFePO4_supercell.xyz
"""

from pathlib import Path
from ase.io import read, write

INPUT = Path("input/LiFePO4.cif")
OUTPUT = Path("output")

OUTPUT.mkdir(exist_ok=True)

SUPERCELL = (2, 2, 2)


def prepare_electrode():

    if not INPUT.exists():
        raise FileNotFoundError(
            "Please provide a LiFePO4 CIF structure."
        )

    atoms = read(INPUT)

    print("Original structure")
    print("Atoms:", len(atoms))
    print("Chemical formula:", atoms.get_chemical_formula())

    atoms = atoms.repeat(SUPERCELL)

    print("\nSupercell structure")
    print("Atoms:", len(atoms))
    print("Formula:", atoms.get_chemical_formula())
    print("Cell:", atoms.cell)

    write(
        OUTPUT / "LiFePO4_supercell.cif",
        atoms
    )

    write(
        OUTPUT / "LiFePO4_supercell.xyz",
        atoms
    )

    print("\nElectrode structures generated.")


if __name__ == "__main__":
    prepare_electrode()
