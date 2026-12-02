**Ver.7.0.3**

|

-   Sign-up

    -   Changed the service application acknowledgment email to say that the start and end dates will be provided after review if they are still undecided. The provisional registration email now includes the recipient's organization and department in the salutation.

    |

-   Invitation screen

    -   Fixed an issue where "Last sign in at" was blank for every user in the user list.
    -   Fixed an issue where saving a Member unchanged in "Edit User" on the user list produced the message "Failed to change roles" in a tenant with only one Owner.

    |

-   Home screen

    -   Fixed an issue where deleting a Project could remove some of its Jobs or Materials even if the Project could not be deleted, for example because it contained a running Job. If deletion is blocked, the Project and all its Jobs and Materials now stay intact.
    -   Fixed an issue where a failure to load the Project, Job or Material list on the home screen showed an empty list with a count of zero. A message now explains that the list could not be loaded and offers "Reload".

    |

-   Registering a Material

    -   Fixed an issue where registering a Material from a CIF with partial occupancy, such as a site with occupancy below 1, could fail without explanation. The message now explains that structures with partial occupancy are unsupported.

    |

-   Material details screen

    -   Fixed an issue where "Derived Materials" and "Source Materials" in the Material pane on the Material details screen could show Materials or Jobs from Projects you did not belong to.

    |

-   Modeling screen

    -   Fixed an issue where "Interface", "Surface" (slab generation) or "Cell Transform" could fail to generate a structure without explaining why. The message now gives the reason, such as no interface with matching lattices or a structure that could not be read as a crystal.

    |

-   Creating calculation Jobs

    -   Fixed an issue where Job creation and editing rounded values entered with three or more significant digits to two significant digits in fields that use scientific notation, such as convergence thresholds. The fields still display two significant digits, but Quloud saves the value you entered.
    -   Fixed an issue where creating multiple Jobs in the same Project at nearly the same time could cause one of them to fail at creation.

    |

-   Running calculation Jobs

    -   Changed Quloud to stop a Job stuck in "Prepared" after three compute node failures or if it has not resumed 30 minutes after the last failure. The status changes to "Failed" and the Job consumes no points. The result explains that Quloud could not secure a compute node and suggests trying again later or choosing different resources. Previously, the Job could stay in "Prepared" indefinitely.
    -   Fixed an issue where clicking "Run" in "Run Job" gave no feedback if submission failed, for example because the Job had already been submitted from another tab. The dialog now explains why.
    -   Fixed an issue where an invalid start time from the compute server, such as a time after the Job ended, could lead to incorrect start and run times on the Job details screen and an incorrect point charge.
    -   Fixed an issue where editing a Job's name or description with the pencil icon on the Job details screen could leave the editor open without a message when saving failed, for example because another Job had the same name.
    -   Fixed an issue where cancelling a running Job left out files already written on the compute server. Quloud now collects those outputs in the Job's files, and the calculation result shows a warning that the run was interrupted.
    -   Fixed an issue where deleting a Job while "Copy Job" was copying "Output files" displayed "Error occurred at JOB creation". The message now reads "Copy cancelled."

    |

-   Property

    -   Changed "Create Job" in the three-dot menu (⋮) on a Property's final structure card to open the same "Select Engine / Workflow" dialog as "Create Job" on the Material details screen. The new Job uses the structure of the displayed Material. The previous form did not show or validate some fields correctly. For example, it showed an unused k-grid field for Quantum ESPRESSO DOS with "Hybrid (HSE06)".

    |

-   Visualizing calculation results

    -   Added "Brillouin Zone" to the Electronic Band Structure result card to show the Brillouin zone and k-point path.
    -   Fixed an issue where choosing "Delete" for a result card registered as a Property gave an error and left the card in place. Deleting the card now also removes it from Property.
    -   Fixed an issue where hovering over a point at the end of a plot axis could show the rounded tick label instead of the actual value, for example 2 for a value of 2.48.

    |

-   Files

    -   Fixed an issue where downloading large results with "Batch Download" or a directory's "Download" action could fail after a long wait or without a message. ZIP files now use the browser's download manager, where you can see progress.
    -   Fixed an issue where opening a large output file, such as a calculation log, with "Show" could take a long time and fail to display the file. For output files over 2 MB, the preview now shows the first and last 1 MB. Download the file for the full contents.

    |

-   General

    -   Changed storage usage to update when you delete a Job, Material or Project, and after a Job ends. Previously, usage updated only at the daily recalculation. If deletion brings usage below the limit, the restriction now clears without a page reload.
    -   Added access to SPR-KKR, Quloud-Mag and FLARE.
    -   Fixed an issue where repeated clicks during Job, Material or Project deletion could give an error. The delete button is now disabled while deletion is in progress. Trying to delete a Job or Material from a tab left open after the item was deleted now displays "Not found".

    |

-   Quantum ESPRESSO

    -   Added the "Effective Mass" workflow. Select a successful Electronic Band Structure Job for the same Material to calculate the effective mass at the band edges. The result card shows a table and an overlay on the band plot. The calculation usually takes a few seconds to just over ten seconds on the Quloud server. It uses no compute node and consumes no points.
    -   Added the "Electrostatic Potential" workflow. Select a successful Single-Point SCF, Geometry Optimization or Lattice Optimization Job for the same Material. The calculation outputs the sum of the local ionic and Hartree potentials. The result card plots averages over planes perpendicular to each lattice axis. The three-dimensional values are available in a cube file.
    -   Changed the lattice setting for Quantum ESPRESSO calculations to ibrav = 2 for face-centered cubic primitive cells (such as Si) and ibrav = -3 for body-centered cubic primitive cells. The XSpectra axes now follow the cubic crystal axes, so the same entries for "X-ray k vector" and "X-ray epsilon" can point in different crystal directions than in Ver.7.0.2. Compared with Ver.7.0.2, horizontal distances between the same k points on the band structure plot increase by a factor of √2 for face-centered cubic cells and 2/√3 for body-centered cubic cells.
    -   Fixed an issue where "Input" on the Job details screen showed the default NSCF k-grid for Jobs such as DOS and PDOS using "Hybrid (HSE06)". These calculations used the SCF k-grid.
    -   Fixed an issue where Electronic Band Structure results had no band plot if the input specified tot\_magnetization or if SCF used fixed occupations without smearing.
    -   Fixed an issue where the high-symmetry point labels on the horizontal axis of the band plot were shifted by one position. This fix applies only to Jobs run in Ver.7.0.3 or later.
    -   Fixed an issue where automatic retries also failed for SCF and similar calculations when the cell was small relative to the MPI process count. The retries had repeated the same calculation with the same settings.
    -   Fixed an issue where smearing calculations with too few bands by default could omit states that should be occupied and converge to an incorrect solution without a warning. If the highest band is occupied, Quloud now increases the band count and reruns SCF. Affected Jobs can take longer and give different results than in previous versions.

    |

-   LAMMPS

    -   Added "FLARE (Self-Made Machine-Learning Potential)" under "Interatomic Potential" for Geometry Optimization and Classical MD. Select a successful FLARE Job under "FLARE Job (Source of the Potential)" to use the potential it generated.
    -   Changed "Supercell Replicate" in Geometry Optimization and molecular dynamics to block Job creation if replication would produce more than 100,000 atoms, because the compute node would run out of memory.
    -   Changed Geometry Optimization results to show a warning for lack of convergence if optimization stops at the energy tolerance (etol) while the force still exceeds the force tolerance (ftol). Jobs with etol at its default of zero are unaffected.
    -   Fixed an issue where disabling and then re-enabling "Box Optimization (box/relax)" in Geometry Optimization hid "Pressure Anisotropy" and ran the calculation with the default "Anisotropic (aniso)" regardless of your selection.
    -   Fixed an issue where LAMMPS Jobs in the CPU and HPC categories ran slowly because all processes shared one CPU core when using potentials other than CHGNet, SevenNet and FairChem UMA. Also fixed failures to start on two or more HPC nodes and an issue where selecting two or more threads had no effect. Only potentials with an OpenMP implementation, such as EAM and Tersoff, use multiple threads.

    |

-   Quloud-Mag

    -   Added "Exchange coupling assignment" to Magnetic Monte Carlo. With "Per bond", the calculation assigns the exchange coupling (J and DMI) from a fully relativistic (FREL) SPR-KKR calculation to each bond. The default is "Shell average (conventional)", as in earlier versions.
    -   Changed Magnetic Monte Carlo to report magnetization M(T) in μB per site, consistent with the magnetic moment specified in the input. The reported values are half those in previous versions. LLG Dynamics now omits the final magnetization sample at the exact end of the simulation.

    |

-   RadonPy

    -   Changed Solubility Parameter calculations to require at least two polymer chains. With just one chain, the calculation could fail or return a meaningless value.
    -   Fixed an issue where step 1 continued to the next calculation even if DFT geometry optimization failed for every conformer. The Job now stops and explains the failure. A message also explains any failure to calculate RESP charges.

    |

-   Psi4

    -   Fixed an issue where "Run Job" discarded edits to input files such as psi4\_input\_step1.in made before the run. Only the thread count and memory are now updated to match the run settings.
    -   Fixed an issue where Psi4 Jobs in the CPU and HPC categories ran on one thread regardless of the allocated vCPUs. Psi4 now runs as one process, and the thread count controls parallelism. The HPC category allows one node.

    |

-   HybMD

    -   Changed the default "Core Width" from 1.88973 bohr (1 Å) for all elements to the recommended value for each element and pseudopotential family (BLPS or HQLPP). When you select a pseudopotential file, the form uses the recommendation for that family unless you have entered your own value. The old default could assign Bader charges to the wrong elements and produce incorrect force corrections in calculations with an electric field.
    -   Fixed an issue where "Continue Job" carried over atom positions but restarted the calculation with the original Job's initial velocities. A continuation now also adds one to the original random seed unless it is zero or blank.

    |

