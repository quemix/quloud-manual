**Ver.7.0**

|

-   Sign-in

    -   Changed Quloud to return signed-in users to the sign-in screen when their tenant is disabled.

    |

-   Invitation screen

    -   Fixed an issue where filtering by the status "Invited" could show accounts outside the tenant.
    -   Changed the Invitation screen to display an error if rejecting or approving a new user or resending an invitation email fails, for example after a permission change.

    |

-   Home screen

    -   Changed the home screen to display high-priority notices in a dialog the first time you open it after signing in.
    -   Added a badge showing the number of unread notices and a checkbox to acknowledge important notices. Once acknowledged, a notice disappears from the important notices on the home screen.
    -   Changed the point history in "Usage Status" to include entries with no individual user, such as compensation credits.
    -   Added an itemized breakdown of storage charges to "Orders".
    -   Changed Project permissions to allow tenant Owners as well as the creator to edit or delete a Project. Only Owners can change who shares it.
    -   Fixed an issue where the points reserved when running a calculation Job could fall short of the final charge.
    -   Fixed an issue where a private Project could appear as "Collabo" on the home screen or Material details screen.
    -   Fixed an issue where the point balance could take a long time to appear.

    |

-   Registering a Material

    -   Fixed an issue where using "+ New Material" immediately after opening a Project could leave the loading indicator on screen without creating the Material.
    -   Fixed an issue where a PubChem molecule search returned no results if the 3D structure could not be retrieved for some matches. Quloud now shows an error message if the search fails.
    -   Fixed an issue where a Materials Project search in "Search in Crystal DB" could give an internal error for a query that did not match the "Search Type", such as an element symbol under "Material ID". The message now reads "Invalid search condition."

    |

-   Material details screen

    -   Added an option to move a Material to another Project.
    -   Fixed an issue where an occasional error prevented input or output parameters from appearing on the Material details screen.

    |

-   Modeling screen

    -   Changed "Add Molecule" to let you translate or rotate the molecule again after confirming its position with "Set Position".
    -   Added a loading indicator to the Modeling screen while a model is being saved.
    -   Changed the Modeler for molecular Materials to hide "Add Crystal", the button for building an interface model.
    -   Fixed an issue where using "Undo" after generating a slab could leave the supercell replication factors at their new values.
    -   Fixed an issue where clicking "Undo" after generating a slab could cause an error.
    -   Fixed an issue where overwriting a model could leave data out of the generated rsdft.atom file and cause ASE or FLARE Jobs to fail when run.
    -   Fixed an issue where overwriting a model could leave Material files out of date and cause subsequent Job creation to fail.
    -   Fixed an issue where the bulk structure could replicate incorrectly if you added an atom with "Add atom", edited its coordinates in "Atomic Coordinates" and then changed the supercell settings.
    -   Fixed an issue where changing the supercell settings immediately after editing atomic coordinates discarded the coordinate changes.
    -   Fixed an issue where the model rotated with the cursor after you moved an atom or molecule with the arrows and released the mouse button.
    -   Fixed an issue where the "Move" arrows stayed visible if you moved an atom and then added a molecule with "Add Molecule".
    -   Fixed an issue where the screen could go blank if you replaced or added an atom in an isolated molecule and then used "Add Cell" to create a supercell.
    -   Fixed an issue where "Redo" could replay molecular movements incorrectly. This could happen after adding a molecule with "Add Molecule", translating or rotating it, using "Undo" to return to the state before the addition and then clicking "Redo" repeatedly.
    -   Fixed an issue where generating a slab after substituting an atom could also replace atoms you had left unchanged.
    -   Fixed an issue where generating a slab after moving an atom could put that atom in the wrong position.
    -   Fixed an issue where the "Move" arrows stayed visible after you moved an atom and then generated a slab.
    -   Fixed an issue where adding a molecule to an isolated molecule with "Add Molecule" could fail to work correctly.
    -   Fixed an issue where "Undo" or "Redo" could give the wrong atom count after you deleted an atom from an isolated molecule and used "Add Cell" to create a supercell.
    -   Fixed an issue where the "Move" arrows could stay visible after you moved an atom in an isolated molecule and used "Add Cell" to create a supercell.
    -   Fixed an issue where "Undo" could fail to restore the original structure after you added an atom to an isolated molecule and used "Add Cell" to create a supercell.
    -   Fixed an issue where generating a slab could reapply earlier atom additions or deletions. This could happen if you added or deleted atoms, generated a slab, used "Undo" to reverse the edits and then generated another slab without editing any atoms.
    -   Fixed an issue where generating a slab after adding or deleting atoms could give the wrong atom count.
    -   Fixed an issue where the model could keep its enlarged size after you increased the supercell replication factors and then reset them to 1×1×1.
    -   Fixed an issue where substituting, moving or deleting an atom at a cell corner left its translucent periodic images unchanged, and repeated clicks on "Undo" could not restore the original state.

    |

-   Creating calculation Jobs

    -   Fixed an issue where the final structure choices for a NEB Job could include Materials unrelated to the initial structure.
    -   Changed "Create Job" to let you select a workflow template and use a common form that shows the input fields for the selected workflow.
    -   Fixed an issue where "Copy Job" copied input files instead of output files for a Job that ended with the status "Timeout".

    |

-   Running calculation Jobs

    -   Added simple compute resource selection for each of the CPU, HPC and GPU categories when running a Job.
    -   Changed "Create Job" to hide engines outside your contract. For existing Jobs using those engines, "Edit Job", "Copy Job" and "Run Job" are disabled.
    -   Changed Job results to show more detail about a run's outcome in addition to success or failure.
    -   Changed Job charges to use the rate for the selected compute resource category (CPU, HPC or GPU) and configuration. Runs shorter than 60 seconds are billed as 60 seconds.
    -   Changed compute resource selection to offer the GPU category only for software that supports GPUs and to limit the GPU counts to those the software supports.
    -   Changed the Job details screen and "Edit Job" to display inputs differently for Jobs created in Ver.6.1.2 or earlier and those created in Ver.7.0.
    -   Fixed an issue where an internal error could leave the Job status unchanged after you cancelled a Job in AWS ParallelCluster.
    -   Fixed an issue where compute resource settings silently rounded out-of-range values, including thread and node counts.
    -   Fixed an issue where a Job always failed if it restarted automatically after an AWS node replacement, Spot Instance interruption or similar event.
    -   Fixed an issue where the Job details screen could show information from a Project you did not belong to.
    -   Fixed an issue where you could sometimes run a Job with an insufficient point balance.

    |

-   Property

    -   Changed "Add to Property" on the Job details screen to show a notification when registration succeeds or fails.

    |

-   Visualizing calculation results

    -   Fixed an issue where viewing calculation results or Properties could give an error for Jobs that finished normally but did not produce all their output files.

    |

-   Files

    -   Changed "File" on the Material details screen to make the Material's own files read-only, whether or not it has Jobs.
    -   Fixed an issue where directly editing and saving rsdft.atom left the structure metadata in sysinfo.json out of date and could cause subsequent Job creation to fail.

    |

-   Header menu

    -   Added an unread count badge to the "Notices" icon in the header.
    -   Changed the header menu to group the "Manual" link under "Help" and remove duplicate links.
    -   Changed the Users screen to keep you signed in and show an error if changing another user's role or deleting the user fails.
    -   Fixed an issue where a tenant's only Owner could change their own role and leave the tenant without an Owner.

    |

-   General

    -   Added an English interface and a display language setting in "Profile" to switch between Japanese and English.
    -   Changed the site to use consistent font sizes.
    -   Fixed an issue where some file requests could retrieve a file from an unintended path.
    -   Fixed an issue where you could inadvertently add a user from another group to a Project.
    -   Fixed an issue where deleting a Project could leave its Jobs or Materials outside any Project.
    -   Fixed an issue where deleting a user who had sent an invitation could appear to succeed even though an internal error left the account in place.
    -   Fixed an issue where some screens could retrieve data, including structures and calculation results, from Projects you did not belong to.
    -   Fixed an issue where you could use Jobs or Materials from a Project you did not belong to as a reference when creating or copying a Job.
    -   Fixed an issue where other users in the same group could access or act on Job information in Projects they did not belong to.
    -   Fixed an issue where a security flaw in internal processing could allow unauthorized actions from outside Quloud.
    -   Fixed an issue where opening an uploaded file could load a different file.
    -   Fixed an issue where accessing structure data owned by another member of the same Project could give a file-not-found error.
    -   Fixed an issue where members of a shared Project could get a permission error when editing a Job or Material.
    -   Fixed an issue where each contract renewal automatically increased the storage limit.

    |

-   Quantum ESPRESSO

    -   Added Projected Density of States (PDOS) calculations.
    -   Fixed an issue where a Quantum ESPRESSO Job that ended without converging could show "Succeeded". Its status now changes to "Failed". In multistep workflows such as Electronic Band Structure and Density of States, the remaining steps do not run if SCF fails to converge.
    -   Changed the "Spin" choices for X-ray Absorption Spectrum (XSpectra) to exclude noncollinear magnetism. The form explains that XSpectra does not support it. Only the SCF step could succeed, and the next step would always fail.
    -   Changed "X-ray Absorption Edge" in XSpectra to offer only the K edge for Li, B, C, N, O and F as the absorbing atom. These elements have no L-edge core-hole pseudopotentials.
    -   Fixed an issue where you could create a NEB Job without a prompt or warning even when the initial and final structures differed in atom count or elements.
    -   Fixed an issue where you could create a Job without a warning when the charge density cutoff (ecutrho) was lower than the wavefunction cutoff (ecutwfc).
    -   Fixed an issue where some eigenvalues could cause Electronic Band Structure results to display incorrectly.
    -   Fixed an issue where the way lattice vectors were specified with CELL\_PARAMETERS could change the band plot and effective mass in Electronic Band Structure results.
    -   Fixed an issue where XSpectra could fail to read the Core.wfc file.
    -   Fixed an issue where the NEB input file neb.in omitted constraints set in the site property settings.
    -   Fixed an issue where increasing the MPI process count could cause Electronic Band Structure or Density of States Jobs to fail.
    -   Changed Electronic Band Structure and Density of States results to show the time for each step (SCF, NSCF, Bands or DOS, as applicable). Previously, only the SCF time appeared.
    -   Fixed an issue where NEB input files could use the unoptimized structure even when you selected an optimized structure as the initial or final structure. To use an optimized structure, first use "Save as Material" in the calculation results, then select the new Material.
    -   Fixed an issue where a Job created by uploading input files directly could ignore pseudopotential files uploaded with them if Quloud did not supply those pseudopotentials.
    -   Fixed an issue where you could create an XSpectra Job with "XANES Quadrupole" and all components of the X-ray k vector set to zero. The form now shows an error at creation time, before the Job can fail at run time.
    -   Added a note explaining that the valence band maximum, conduction band minimum and band gap shown in band structure results for metals can be misleading.

    |

-   RSDFT

    -   Fixed an issue where you could not upload the RSDFT initial spin file fort.980.

    |

-   LAMMPS

    -   Added enthalpy to LAMMPS calculation results.
    -   Changed temperature and pressure settings for NVT and NPT Classical MD to use "Temperature Schedule". Each interval sets a temperature and step count, plus pressure for NPT. The final interval runs production MD and collects measurements. Earlier intervals are transitions for equilibration.
    -   Fixed an issue where the final structure in LAMMPS geometry optimization results appeared as a rectangular box even when the cell was tilted.
    -   Fixed an issue where LAMMPS accepted a time step of zero for molecular dynamics, creating a Job that always failed when run.
    -   Fixed an issue where a calculation ran without warning even when the elements defined in an uploaded interatomic potential file did not match the structure.

    |

-   GROMACS

    -   Added geometry optimization and classical molecular dynamics calculations.

    |

-   ASE

    -   Fixed an issue where an ASE-MD Job could run with the wrong software in some computing environments.

    |

-   SPRKKR

    -   Fixed an issue where a parsing error could prevent Quloud from retrieving property data for SPRKKR Alpha or Sigma Jobs in the legacy format.
    -   Fixed an issue where creating an SPRKKR Exchange Coupling Parameters Job from another Project member's Job could fail to copy the input files.

    |

-   RadonPy

    -   Added QM geometry optimization and RESP charge calculations for polymers, polymer equilibration MD, and calculations of solubility parameter, glass transition temperature, thermal conductivity, Young's modulus and complex dielectric constant.

    |

-   Psi4

    -   Added quantum chemistry calculations for SCF, geometry optimization and molecular vibration analysis.

    |

-   HybMD

    -   Added SCF and machine-learning potential MD calculations.

    |

