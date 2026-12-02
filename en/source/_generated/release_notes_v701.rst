**Ver.7.0.1**

|

-   Modeling screen

    -   Fixed an issue where clearing "Show Axes" in the settings menu made the model disappear. Also fixed an issue where "Undo" could restore the wrong structure after you applied a supercell and then converted it to a primitive or conventional cell.

    |

-   Creating calculation Jobs

    -   Fixed an issue where entering text in an optional numeric field in "Create Job" left "Create" enabled and allowed the Job to be created or saved with an invalid value.

    |

-   Running calculation Jobs

    -   Changed the advanced settings in "Run Job" to accept the execution time limit in hours or minutes, as in the simple settings. The Job details screen also shows the limit in hours or minutes.
    -   Added a confirmation dialog when cancelling a Job.
    -   Changed Jobs that reach their time limit to stop the calculation, transfer the output produced so far, then end. Transfer time of up to five minutes counts toward the run time, so point charges can exceed the estimate. The dialog previously described the figure as the estimated maximum points if the Job was forcibly terminated at the time limit. The label now reads "Estimated Points (computation stops at the specified time)".
    -   Fixed an issue where points due in the future, for example at contract renewal, could let you run a Job that exceeded your current balance and left it negative.

    |

-   Property

    -   Fixed an issue where some Properties registered from calculation results displayed incorrectly under "Property" on the Material details screen. Examples included [object Object] for the composition in "Chemical Structure", negative band gaps for metals and incorrect plots for DOS, phonons, X-ray absorption spectra and MD time series.

    |

-   Files

    -   Fixed an issue where "Download" was missing for some log files (.log) in the Job file list.

    |

-   General

    -   Fixed an issue where the Job list showed a blank software name for GROMACS, HybMD, RadonPy and Psi4 Jobs. Sorting by that column could then prevent the list from displaying.
    -   Fixed an issue where parts of the English interface still appeared in Japanese, including structure information cards, Job step tabs and calculation result labels.

    |

-   Quantum ESPRESSO

    -   Changed XSpectra to interpret the components of "X-ray k vector" and "X-ray epsilon" as Cartesian components. They were previously coefficients of the lattice vectors, so the same entries can now give different directions. This fixes a failure in quadrupole calculations using the default vectors for Materials whose lattice vectors are not perpendicular.
    -   Changed the exchange-correlation options to make "Hybrid (HSE06)" available again after it was unavailable in Ver.7.0.0. See the Specifications chapter for supported workflows and conditions. Also fixed an issue where selecting GGA-PBEsol ran the calculation with GGA-PBE.
    -   Changed the result code and message on the Job details screen to identify a failure to converge in NEB, the phonon step of Phonon Band Dispersion or Phonon DOS, and X-ray Absorption Spectrum (XSpectra). Previously, the results reported an abnormal termination without a reason. The Job status stays "Failed".
    -   Fixed an issue where Phonon Band Dispersion and Phonon DOS results omitted the time for step 4 (matdyn), and Density of States results omitted the time for the DOS step.
    -   The NEB form now checks the final structure when you create a Job or save changes in "Edit Job". If the final Material has the same atomic positions as the initial structure, the form reports an error. Previously, you could save a different Material with identical positions as the final structure, and the Job would fail at run time.
    -   Fixed an issue where creating a Quantum ESPRESSO Job failed without explanation if the structure file could not be read as a crystal, for example for a molecular Material. The form now explains why creation failed.

    |

-   LAMMPS

    -   Changed Classical MD with FairChem UMA to hide "Add row" in "Temperature Schedule" and the NPT ensemble option. FairChem UMA does not support either choice. Previously, selecting one caused an error at Job creation.
    -   Changed Geometry Optimization results to show a warning on the Job details screen if the calculation ends without converging, for example after reaching the iteration limit. The Job status stays "Succeeded".
    -   Fixed an issue where LAMMPS Jobs using SevenNet or FairChem UMA always failed with the default CPU or HPC settings. Both potentials now use one MPI process, with the vCPUs used as threads. The HPC category allows one node.
    -   Fixed an issue where creating a Job failed without explanation if the uploaded interatomic potential did not define every element in the structure. The form now lists the missing elements.

    |

-   GROMACS

    -   Changed geometry optimization results to show a warning on the Job details screen if the calculation reaches the maximum step count without converging. The Job status stays "Succeeded". Also fixed an issue where "Converged" in the energy minimization results was blank when the calculation converged to machine precision.
    -   Fixed an issue where Classical MD Jobs always failed with the NPT ensemble or the Berendsen thermostat. NPT now uses C-rescale for pressure control, and Berendsen has been removed from the thermostat choices.
    -   Fixed an issue where Jobs always failed for molecules containing elements with two-letter symbols, such as chlorine (Cl) or bromine (Br).

    |

-   Psi4

    -   Changed the Psi4 form to hide "van der Waals correction" and "Dispersion Correction Type" for ωB97X-D3BJ and MP2. The ωB97X-D3BJ functional already includes dispersion, so these fields had no effect. Specifying a correction for MP2 caused the calculation to fail.
    -   Fixed an issue where "Edit Job" let you save an incompatible combination of reference wavefunction, spin multiplicity, charge state, method and basis set. The Job then failed when run. Saving now displays an error, as it does when you create a Job.
    -   Fixed an issue where enabling "van der Waals correction" let you create a Psi4 Job with an unsupported method and correction, such as HF with D2 or M06-2X with D3(BJ). These Jobs failed when run. Creating a Job or saving changes in "Edit Job" now shows an error listing the supported corrections.
    -   Fixed an issue where selecting cc-pVDZ or cc-pVTZ for a molecule containing calcium (Ca) incorrectly flagged calcium as unsupported and prevented you from creating or saving the Job.

    |

-   HybMD

    -   Fixed an issue where you could create and run a Job with an uploaded pseudopotential for the wrong element. Quloud now reports a mismatch when you create the Job, save changes in "Edit Job" or run it with "Continue Job". Formats without element information are exempt from the check.

    |

