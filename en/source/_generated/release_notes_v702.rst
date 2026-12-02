**Ver.7.0.2**

|

-   Home screen

    -   Fixed an issue where saving an edited Material name or description did not update the Material list, and saving a second time gave an error.
    -   Fixed an issue where you could delete a Project containing a Job with the status "Submitted" or "Prepared". Deletion is now blocked for those statuses as well as "Running".

    |

-   Registering a Material

    -   Fixed an issue where registering a Material from an empty or invalid CIF or XYZ file showed a success message. Quloud now explains why registration failed.

    |

-   Modeling screen

    -   Changed "Add Cell" to let you set the padding around the molecule. The default is 35 Å. Previously the padding was fixed at 10 Å.
    -   Fixed an issue where choosing "Overwrite" when saving a model could appear to succeed after structure file conversion failed. Previously, only the name and description changed. Quloud now shows an error and leaves the Material intact.

    |

-   Creating calculation Jobs

    -   Changed workflow selection to exclude Quantum ESPRESSO for molecular Materials. Previously, the form showed an error only after you clicked "Create".

    |

-   Running calculation Jobs

    -   Changed "Copy Job" so that when you choose "Output files" as the source, you can run the new Job only after its input files finish copying. The Job details screen shows when the copy is in progress.
    -   Fixed an issue where running several Jobs at nearly the same time could exceed the point balance or submit the same Job twice.

    |

-   Visualizing calculation results

    -   Fixed an issue where the final structure card or viewer could show the source Job's structure after you ran a Job created with "Copy Job" and "Output files".

    |

-   Files

    -   Fixed an issue where "Show" or "Download" could display [object Object] as the contents of a large file if retrieval failed. A message now explains that the file could not be retrieved.

    |

-   General

    -   Fixed an issue where opening the Job details screen could give an error for some Jobs migrated from Ver.5.

    |

-   Quantum ESPRESSO

    -   Changed Electronic Band Structure to apply "Using Symmetry" to the band calculation (NSCF) step. Previously, this step ran without symmetry regardless of the setting.
    -   Fixed an issue where spin-polarized SCF results could give incorrect values for the valence band maximum, conduction band minimum and band gap.
    -   Fixed an issue where the calculation results omitted the electron count and Fermi energy when the input file specified tot\_magnetization.
    -   Fixed an issue where a DOS plot labeled the horizontal axis "Energy - E\_F (eV)" even though the plot showed energy without subtracting the Fermi energy. The axis now reads "Energy (eV)", and the tooltip shows the energy and density of states with their units.
    -   Fixed an issue where unconverged bands in the NSCF step could cause calculations on complex structures to fail, including Electronic Band Structure, Density of States and Projected Density of States.
    -   Fixed an issue where enabling "Using Symmetry" could cause Projected Density of States (PDOS) calculations to fail. The NSCF step for PDOS now runs without symmetry.

    |

-   LAMMPS

    -   Changed "Energy Convergence Tolerance (etol)" in Geometry Optimization to accept zero and use it as the default. With machine-learning potentials, the calculation could previously report convergence while residual forces remained.
    -   Added the option to select eight GPUs in the GPU category for Jobs using the SevenNet interatomic potential.
    -   Fixed an issue where LAMMPS Jobs using CHGNet ran on one thread in the CPU and HPC categories regardless of the allocated vCPUs. Like SevenNet and FairChem UMA, CHGNet now uses one process, and the thread count controls parallelism. The HPC category allows one node.
    -   Fixed an issue where a molecular dynamics Job could not be created and the form gave no reason if the element pairs for the radial distribution function (RDF) or the elements for mean-squared displacement (MSD) used an invalid format or named an element absent from the structure. The form now lists the allowed pairs or elements.

    |

-   GROMACS

    -   Added "Net Charge per Species" to Geometry Optimization and Classical MD. You can specify charges for systems containing molecular ions such as ammonium and acetate.
    -   Changed GROMACS to show an error when you create a Job if the shortest cell edge is less than 11.2 Å. Previously, the error appeared only when you ran the Job.
    -   Fixed an issue where Classical MD results for systems containing bonded molecules showed values from other quantities for total energy, potential energy, kinetic energy and temperature, and omitted values for the final step.
    -   Fixed an issue where Geometry Optimization always failed in the GPU category.

    |

-   RadonPy

    -   The "Solubility Parameter" workflow is now available for systems with up to 31 polymer chains.
    -   Fixed an issue where the Polymer Equilibration MD result card could show only the density or no values at all.
    -   Fixed an issue where the property calculation in step 3 could fail immediately in the CPU category for Jobs with a large target atom count and many polymer chains.
    -   Fixed an issue where a glass transition temperature calculation could report a value outside the cooling range. It now reports that the temperature could not be determined in that case. Also fixed an error that could occur during analysis after the calculation finished.

    |

-   Psi4

    -   Fixed an issue where the final structure in geometry optimization or vibrational analysis could omit chlorine atoms from molecules containing chlorine (Cl).
    -   Fixed an issue where a multistep Job that reached its time limit could fail to show results for a recalculated step and could stop before the next step after you reran it using "Copy Job" with "Output files".

    |

