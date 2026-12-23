**Ver.7.0.4**

|

-   Invitation screen

    -   Fixed an issue where clicking "Approve" appeared to do nothing if Quloud could not send the invitation email. Quloud now displays the reason and leaves the invitation unapproved, so you can click "Approve" again later.

    |

-   Registering a Material

    -   Changed Material creation so that you cannot combine a database search with a "Software" selection or uploaded files. Previously you could specify both, but Quloud ignored the structure selected from the search.
    -   Fixed an issue where "Search Crystal" could start a search and never return results when the query contained only spaces or a comma. You can no longer click "Search" if the query contains only spaces, and a query such as "," displays an error.
    -   Fixed an issue where a search in "Search Crystal" never finished loading after you cleared "Num Sites" with the × button.

    |

-   Modeling screen

    -   Fixed an error that occurred when you selected a Material without a structure file in "Add Molecule". The Modeler now explains why it cannot add the molecule.
    -   Fixed an issue where nothing appeared if "Packmol" could not pack the molecules. The Modeler now displays the reason and suggests changes, such as using fewer molecules or a lower tolerance.

    |

-   Creating calculation Jobs

    -   Changed the ▲▼ step in numeric fields to suit the field and the size of its value. Previously, some fields for small values changed in steps of 1 or 0.1. The steps no longer introduce rounding errors.

    |

-   Header menu

    -   Fixed an issue where the password change dialog and the completion message in the profile appeared in English on the Japanese screen.

    |

-   General

    -   Added access to OpenMX, RSDFT and ASE (Geometry Optimization, Lattice Optimization, Machine-Learning Potential MD and NEB).

    |

-   Quantum ESPRESSO

    -   Added "Max Path Optimization Steps" and "Path Convergence Threshold" to NEB. The defaults are the values used previously, 50 and 0.05 eV/Å.
    -   Added "Smearing contribution (−TS)" and "Internal energy U (F+TS)" to the "SCF" card for calculations with smearing. They do not appear for fixed occupations. For existing Jobs, click "Parse Results" to add them.
    -   Fixed an issue in the English interface where the "No" option for the acoustic sum rule in phonon calculations did not show its name correctly.
    -   Fixed an issue where Density of States (DOS) plots without spin polarization showed two identical overlapping curves.

    |

-   GROMACS

    -   Added plots of pressure, volume and density over time to Classical MD results. For existing Jobs, click "Parse Results" to add them.
    -   Added fields for the random seed and the energy and velocity output intervals to Classical MD. If left blank, the seed changes with each run, energies are saved at the output interval and velocities are not saved.
    -   Changed "Periodic Boundary Conditions" to offer only "xyz (all directions)". Calculations with xy or no always failed. To run a Job saved with xy or no, select xyz in "Edit Job" and save it.
    -   Fixed an issue where very large "Output Frequency" values were silently replaced with a different value. The field no longer accepts values above 2147483647.

    |

-   FLARE

    -   Fixed an issue where you could select "Restart" for a Job without the restart files. You can now select it only when editing a Job copied from the output files of a previous Job with "Copy Job".
    -   Addressed an issue where calculations on a structure with a single atom always failed when "MD Engine" was "Langevin". An error now appears when you create the Job or save it in "Edit Job".

    |

-   Quloud-Mag

    -   Changed Magnetic Monte Carlo to keep the results obtained so far if a Job times out or is cancelled. To continue the calculation, copy the Job with "Copy Job" (source: "Output files") and run the copy. This does not work if the total number of sets (temperatures × magnetic fields × samples) does not exceed the number of MPI processes. See Specifications.
    -   Added a note to the LLG Dynamics form explaining that the calculation does not use the structure or composition of the selected Material. The calculation itself is unchanged.

    |

-   HybMD

    -   Addressed an issue where molecular dynamics on a structure with a single atom always failed or started from invalid velocities. An error now appears when you create the Job, save it in "Edit Job" or use "Continue Job".

    |

