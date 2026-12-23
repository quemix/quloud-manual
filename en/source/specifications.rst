==============
Specifications
==============

.. note::

   This chapter covers Quloud Ver.7.0.4 (checked on December 23, 2026).

---------------------
Engines and workflows
---------------------

See :doc:`introduction` for the workflows available with each calculation engine.

---------------------------------------
Workflows available under "Create Job"
---------------------------------------

In "Create Job", choose one item from "ENGINES" and one from "WORKFLOWS". The table
lists the available combinations. "Software" corresponds to "ENGINES" and
"Calculation" to "WORKFLOWS". "Capability code" identifies the calculation. "Steps run" shows the calculations in the order they run for each
combination.

.. include:: _generated/calc_list.rst

-----
Notes
-----

################################
General notes on running Jobs
################################

A Job with the status "Prepared" is waiting to resume after a compute node failed.
After three node failures, or if the Job has not resumed 30 minutes after the last
failure, Quloud stops the Job and sets its status to "Failed". See :doc:`runjob`.

A Job may show "Succeeded" even if the calculation failed. Before you use the
results, check the "Calculation Result" card on the Job details screen and the log.
The notes by software below describe known cases.

###################
Changes in Ver.7.0
###################

- While the Job details screen is open, the output file list, logs and status
  update automatically as the Job runs. Until Quloud transfers a file, you
  can see only its name, size and last modification time. You can view and
  download its contents after the calculation finishes. See :doc:`files` and
  :doc:`runjob`.
- If a Quantum ESPRESSO calculation fails to converge, the Job status changes
  to "Failed". In a multistep workflow such as Electronic Band Structure or
  Density of States, the remaining steps do not run if the SCF calculation
  fails to converge.
- If any expected output files are missing, the Job receives a separate result
  code. Its status stays the same.
- The Job details screen and the "Edit Job" dialog show different information
  for Jobs created in Ver.6.1.2 or earlier and Jobs created in Ver.7.0.
- For some Jobs migrated from Ver.5 to Ver.6, the "Material" column in the
  Job list is blank if Quloud cannot identify the associated Material.

#################
Notes by software
#################

The following notes describe limitations and settings for each engine.

+++++++++++++++++++++++++
Notes on Quantum ESPRESSO
+++++++++++++++++++++++++

For any Quantum ESPRESSO Job, increasing the thread count can make the
calculation take longer.

**"Hybrid (HSE06)" is available again as an exchange-correlation functional
as of Ver.7.0.1.** HSE06 substantially increases calculation time.

- You can select it for Single-Point SCF, Geometry Optimization and Lattice
  Optimization, and for four workflows that start with SCF: Fixed-Potential
  Electronic Structure, Electronic Band Structure, Density of States (DOS)
  and Projected Density of States (PDOS).
- It is unavailable for phonon calculations, NEB, X-ray Absorption Spectrum
  (XSpectra), FLARE and calculations with noncollinear magnetism.
- Use only norm-conserving pseudopotentials.
- For Electronic Band Structure, enable "Using Symmetry" and leave spin
  polarization off.

Step 1 of "Effective Mass" excludes band structures obtained by HSE06
interpolation. Even if you can select a Job, the effective mass calculation
will end with the status "Failed" if a band crosses the Fermi level.

After an SCF calculation with smearing converges, Quloud checks the
occupation of the highest band at each k point. If any occupation exceeds
0.001, Quloud multiplies the number of bands by 1.5, rounds the result up
to a whole number and reruns the calculation. It retries at most twice. This can
increase calculation time and change the result compared with earlier
versions. The check excludes NEB calculations. If a retry has enough bands,
the calculation result message shows the original and revised band counts.
If the second increase still leaves too few bands, the calculation ends
with an error.

Jobs created with GGA-PBEsol before Ver.7.0.1 omit the PBEsol setting from
the input file and run with GGA-PBE. Any results already obtained used
GGA-PBE as well. To calculate with PBEsol, create a new Job.

**In Ver.7.0.4, NEB uses the "Spring Constant" value in hartree/bohr², not in the eV/Å²
shown on the form.** One hartree/bohr² is about 97.17 eV/Å², so the default of 0.5 means
about 48.6 eV/Å². To use a value in eV/Å², divide it by 97.17 before you enter it. The
smallest value you can enter is 0.01 (about 1 eV/Å²). The spring constant affects the
spacing of the images and how easily the calculation converges. In principle, it does
not change the activation energy of a converged calculation.

**For collinear and noncollinear magnetism in Quantum ESPRESSO, you can set
the initial spin only by element.** Choose collinear or noncollinear
magnetism under "Spin". Under "Pseudopotential", set "Initial Magnetic Moment
(starting_magnetization)" for each element. If a Job created in Ver.6.1.2
or earlier specifies different values for atoms of the same element, Quloud
uses their average.

For metallic materials, the reported valence band maximum may lie above the
conduction band minimum. Quloud determines these band edges from the band
occupations and displays them in the same format as for semiconductors and
insulators. If the band gap is 0.1 eV or less, Quloud shows a dash (``-``).
Check the band structure plot to see whether the material is metallic.

From Ver.7.0.3 onward, Quloud passes face-centered cubic primitive cells (such
as Si) to Quantum ESPRESSO with ``ibrav = 2`` and body-centered cubic primitive
cells with ``ibrav = -3``. Compared with Ver.7.0.2, horizontal distances between
the same k points on the band structure plot increase by a factor of √2 for
face-centered cubic cells and 2/√3 for body-centered cubic cells.

When you upload a file such as a pseudopotential, its name can contain
letters and digits, Japanese characters (such as kanji and kana), periods
(``.``), hyphens (``-``), plus signs (``+``) and underscores (``_``).
Quloud replaces other symbols, including spaces and parentheses, with
``_``. Check the filename after uploading.

For X-ray Absorption Spectrum (XSpectra), the following restrictions apply.

- You cannot select noncollinear magnetism under "Spin". The X-ray absorption
  calculation does not support it.
- **Input files from Ver.6.1.1 or earlier do not load the absorbing site
  correctly. To run the calculation, create a new Job in Ver.6.1.2 or later.**
- From Ver.7.0.1 onward, enter "X-ray k vector" and "X-ray epsilon" (the
  polarization vector) as Cartesian components. Earlier versions used
  coefficients of the lattice vectors, so **the same values can point in
  different crystal directions than before.** In Cartesian coordinates,
  the default vectors (0 0 1) and (1 0 0) are perpendicular for any lattice.
- The Cartesian axes follow the standard Quantum ESPRESSO orientation, which
  can differ from the model view for some crystal systems. From Ver.7.0.3
  onward, the x, y and z axes follow the cubic crystal axes for face-centered
  and body-centered cubic primitive cells. In Ver.7.0.1 and
  Ver.7.0.2 the z axis lay along the cubic [111] direction, so the same
  entries can now point in different crystal directions.
- For a quadrupole calculation, the two vectors must be perpendicular.
  Otherwise, an error appears when you create the Job or save it in "Edit Job".
  For example, in Ver.7.0.0 and earlier, a calculation on a Si primitive
  cell could run with (1 0 0) for "X-ray k vector" and (1 -1 -1) for
  "X-ray epsilon". As coefficients of the lattice vectors, these values gave
  perpendicular vectors. From Ver.7.0.1 onward, XSpectra reads the same values
  as Cartesian components. The resulting vectors are not perpendicular, so
  this pair triggers an error.
- For Li, B, C, N, O and F as the absorbing atom, only the K edge is available
  under "X-ray Absorption Edge". There are no L-edge core-hole pseudopotentials
  for these elements.

+++++++++++++++
Notes on OpenMX
+++++++++++++++

OpenMX uses pseudoatomic basis functions and supports a limited set of
elements. When creating or running a Job, check Tables 1 and 2 in the
`OpenMX Ver.3.9 User's Manual (Japanese) <https://www.openmx-square.org/openmx_man3.9jp/openmx3.9_jp.pdf>`_.

**For Exchange Coupling Parameters, use at least two MPI processes.**
The calculation gives an error with one process. The CPU and HPC cards in simple
settings already use at least two. In advanced settings, keep "MPI processes" at 2 or more.
In Step 1 (SCF), set "Spin" to "Spin-Polarized (Non-degenerate)" or "Non-collinear
(Spin-Orbit Interaction)". You cannot create the Job with "Non-magnetic (Degenerate)".

Note the following when you fill in the form.

- For Electronic Band Structure, set "Eigenvalue Solver" to "Band". "Cluster" cannot
  calculate bands along a k-point path.
- For Density of States (DOS), set each "DOS k-grid" value to at least the "SCF k-grid"
  value for the same axis. "DOS Energy Range (max)" must be greater than
  "DOS Energy Range (min)".
- For Lattice Optimization, use the "OptC3" algorithm only for structures whose three
  lattice vectors are equivalent, such as cubic crystals. With other structures, the
  calculation stops partway or does not converge. Use "OptC4" for structures in which
  a1 and a2 are equivalent.
- Setting "NC Spin Constraint" to "On" applies no constraint. There is no field yet for
  the constraint direction of each atom, so the calculation runs unconstrained.

If Geometry Optimization, Lattice Optimization or NEB does not converge within "Max
Optimization Steps", the Job status changes to "Failed". For Geometry Optimization and
Lattice Optimization, no message says that the calculation did not converge. If one of
these Jobs fails, check whether the maximum number of steps was large enough.

**In Ver.7.0.4, NEB uses the "Spring Constant" value in hartree/bohr², not in the eV/Å²
shown on the form.** One hartree/bohr² is about 97.17 eV/Å², so the default of 0.5 means
about 48.6 eV/Å². To use a value in eV/Å², divide it by 97.17 before you enter it. The
smallest value you can enter is 0.01 (about 1 eV/Å²). The spring constant affects the
spacing of the images and how easily the calculation converges. In principle, it does
not change the activation energy of a converged calculation.

**In Ver.7.0.4, the total density of states (tdos) appears as a horizontal line at zero
in plots from spin-polarized Density of States (DOS) calculations.** The curves for up
spin (``dos1``) and down spin (``dos2``, plotted as negative values) are correct. To
obtain the total, subtract ``dos2`` from ``dos1``.

++++++++++++++
Notes on RSDFT
++++++++++++++

A calculation can run out of memory if the model is large or contains heavy
elements. If this happens, increase the number of threads and run the calculation
again. Using more threads can increase the calculation time.

RSDFT reports "Too many threads" if the region assigned to an MPI process
is outside the range of every nonlocal pseudopotential projector. In one example
with a small molecule at the center of a large cell, 3 or 16 processes
gave this error. The calculation ran with 4 processes (2×2×1) and with
8 (2×2×2). Choose an MPI process count that lets every region overlap at
least one projector. For more parallelism, keep that process count and increase
the number of OpenMP threads.

When creating an RSDFT Job from input files, you can upload the initial spin file ``fort.980`` along with ``rsdft.in`` and ``rsdft.atom``.

For First-Principles MD, "CPMD (Car-Parrinello)" under "MD Method" requires a 1×1×1
k-grid (the Γ point only). You cannot create the Job with any other k-grid. Set every
k-grid value to 1 or choose "BOMD (Born-Oppenheimer)". The default "Timestep" is
0.5 fs for BOMD and 0.01 fs for CPMD.

**In Ver.7.0.4, the total density of states (tdos) is incorrect in plots from
spin-polarized Density of States (DOS) calculations.** The plot shows the difference
between the up-spin and down-spin densities instead of their sum, so values can be
negative. The curves for up spin (``dos1``) and down spin (``dos2``, plotted as negative
values) are correct. To obtain the total, subtract ``dos2`` from ``dos1``.

+++++++++++++++
Notes on LAMMPS
+++++++++++++++

When creating a Job, you can upload an interatomic potential file only if it has one
of these extensions.

- ``.eam``
- ``.meam``
- ``.tersoff``
- ``.tersoff.mod``
- ``.tersoff.modc``
- ``.ann``
- ``.flare``

To use your own FLARE potential for Geometry Optimization or Classical MD,
select "FLARE (Self-Made Machine-Learning Potential)" under "Interatomic
Potential". "FLARE Job (Source of the Potential)" lists successful FLARE
Jobs that produced ``lmp.flare`` and belong to one of your Projects. If the list is
empty, check that a Job meets these conditions. If a previous selection
disappears from the list, follow the message and select a Job again.

Once you create a Job, you cannot replace an uploaded interatomic potential
file in "Edit Job". Create a new Job to use a different file.

With SevenNet, FairChem UMA or CHGNet as the interatomic potential, the CPU
and HPC categories use one MPI process. The HPC category uses one node.
Set the number of threads to control parallelism. See :doc:`runjob`.

For other potentials in the CPU and HPC categories, setting two or more
threads enables multithreaded force calculations only for potentials with
an OpenMP implementation, such as EAM and Tersoff. Potentials without one,
such as MEAM, BOP and SNAP, use one thread per MPI process to compute forces.

"Supercell Replicate" allows up to 100,000 atoms after replication. Multiply
the original atom count by the replication factors along a, b and c. If the
result exceeds the limit, an error appears when you create the Job or save
your edits.

A calculation on a large model with the CHGNet potential can run out of
memory. If this happens, increase the memory in the advanced settings in
"Run Job" and rerun the calculation.

For molecular dynamics, keep the following points in mind.

- Too many MD steps can exhaust memory and prevent the "Atomic Structure
  Trajectory" animation from appearing.
- The filename for mean-squared displacement (MSD) data changed in Ver.6.1.
  MSD data from Ver.6.0 or earlier no longer appear in the graph.

Set the temperature and pressure for molecular dynamics under "Temperature
Schedule".

With FairChem UMA, the schedule allows one row (one interval), so "Add row"
is hidden. The available ensembles are NVE and NVT. If you switch to FairChem
UMA in a Job with two or more rows or with the NPT ensemble, the form
explains why you cannot click "Create" or, in "Edit Job", "Save".

For Geometry Optimization, check convergence under "Calculation Result" on
the Job details screen. A Job can end with the status "Succeeded" before
it converges, for example when it reaches the maximum iteration count. In
that case the result shows a warning. A warning also appears if optimization
stops at the energy tolerance (``etol``) while the final force 2-norm
exceeds the force tolerance (``ftol``).

++++++++++++++++
Notes on GROMACS
++++++++++++++++

GROMACS generates the topology file, which defines the force field and
bonds, from the input structure. There is no field for uploading a topology.
AmberTools parameterizes organic molecules using the GAFF2 force field and
AM1-BCC charges. You cannot change the force field or charge calculation
method. For water, choose a "Water model". The default is TIP3P.

GROMACS supports pure organic substances and mixtures of organic molecules. It does
not support biomolecular force fields, metals or structures with periodic
covalent networks. Water and monatomic ions such as Na⁺ and Cl⁻ have
built-in models. Apart from species with a built-in model, molecules must
contain hydrogen. Hydrogen-free polyatomic ions such as NO₃⁻ are unsupported.

**If the system contains charged molecules, specify their charges under
"Net Charge per Species" when creating the Job.** In each row, enter a
case-sensitive formula such as ``NH4`` or ``CH3COO`` and a nonzero integer
charge from −4 to +4. Quloud treats unlisted species as neutral. Omit water
and monatomic ions because their models define their charges. Include
counterions so that the total charge is zero. The Job fails at run time if
a specified formula matches no species in the structure or if the total
charge is nonzero.

**The shortest cell edge must be at least 11.2 Å to create a Job.** A
smaller cell cannot accommodate the electrostatic cutoff radius. Enlarge
the cell using the lattice parameters in the Modeler. A small cell can
also prevent the electrostatic energy from converging in a sparse system
with few molecules. In "Add Cell", you can set the padding around the
molecule. The default is 35 Å. Materials created with "Add Cell" before
Ver.7.0.2 have 10 Å of padding and may have a cell that is too small.

"Periodic Boundary Conditions" offers only "xyz (all directions)". A Job saved with xy
or no in Ver.7.0.3 or earlier fails if you run it as it is. In "Edit Job", select
"xyz (all directions)" and save the Job before you run it.

If the structure contains an unsupported element, you can still create the Job, but
it fails with an error when you run it.

Automatic topology generation can take up to about 10 minutes per molecular
species. Wait for it to finish even if you see no progress indicator.

If geometry optimization does not converge within the maximum number of
steps, the Job status stays "Succeeded". The calculation result on the Job
details screen shows a warning that the calculation did not converge.
Check it before using the results.

If you created a Classical MD Job before Ver.7.0.1 and have yet to run it,
check its ensemble and thermostat. If it uses NPT or the Berendsen thermostat,
running it as saved gives an error. Create a new Job.

++++++++++++++++
Notes on RadonPy
++++++++++++++++

RadonPy Jobs require a Material with SMILES information. Only Materials
registered from a polymer preset qualify. RadonPy is unavailable for
Materials registered by other methods, including a PubChem search or a
crystal structure file upload.

For a solubility parameter calculation, set the number of polymer chains
to an integer from 2 to 31. Values outside this range give an error in
"Create Job" and prevent you from creating the Job.

The resources you choose in "Run Job" determine the thread count, MPI
process count and GPU use automatically. There are no separate fields for
these settings. RadonPy runs on a single node. Even if you select two or
more nodes in the HPC category, it uses only the first.

++++++++++++
Notes on ASE
++++++++++++

ASE molecular dynamics and NEB calculations with fairchem run as a single
process. In the CPU category, if you leave the thread count at its default
of 1, the MPI process setting determines the number of OpenMP threads.
The GPU category sets the MPI process count to 1.

For Machine-Learning Potential MD with the NVT ensemble, use a structure with at least
two atoms. You cannot create the Job for a structure with a single atom because the
Langevin method, which controls the temperature, cannot handle it.

"Timestep" is in fs, with a default of 1.0. In Ver.6.1.2 it was in ps, with a default of
0.001. To reuse an earlier value, multiply it by 1000.

**For "NEB (Nudged Elastic Band)", choose initial and final structures with matching lattice vectors in the periodic directions.**

**In Ver.7.0.4, the "Saddle point image index" and the activation energies from NEB can
refer to different images.** This happens when the initial or final state has a higher
energy than every intermediate image. Quloud selects the saddle point from the
intermediate images only, but calculates the activation energies from the highest energy
among all images, including both ends. To check the energy of each image, see
``energies_eV`` in the output file ``neb_summary.json``.

ASE reads the structure file ``rsdft.atom`` as a CIF file. If it lists
symmetry operations (``_symmetry_equiv_pos_as_xyz``) but gives neither the
space group name (``_symmetry_space_group_name_H-M``) nor its number
(``_symmetry_Int_Tables_number``), ASE cannot read the structure. The Job
fails at run time and the log shows ``SpacegroupValueError``.

This can happen if you edited atoms in the Modeler and used "Overwrite"
in Ver.6.1.2 or earlier, or if you edited ``rsdft.atom`` yourself. Open the
Material in the Modeler, save it as a new Material and create the Job from
that new Material.

++++++++++++++
Notes on FLARE
++++++++++++++

To restart a previous calculation, follow these steps.

1.  Copy the previous FLARE Job with "Copy Job". Choose "Output files" as the source.
2.  Open "Edit Job" for the copy and select "Restart" under "OTF Mode".

"Restart" is available only when you edit a Job that has the restart checkpoint. You
cannot select it when creating a new Job. If any required checkpoint files are missing,
the form explains why when you save the Job.

For "Number of Steps", enter the total including steps already completed.
It must exceed the step reached in the previous Job. Of the on-the-fly
(OTF) settings, you can change the step count and "Write Model Verbosity".
Fields such as the time step, temperature and uncertainty threshold are
disabled. The calculation uses the values from the previous Job's checkpoint.
Specify the Quantum ESPRESSO settings for the reference calculation in the
new Job.

If "MD Engine" is "Langevin" (the default), use a structure with at least two atoms. With
a single atom, an error appears when you create the Job or save it in "Edit Job".

**Per-atom constraints and initial spin are unavailable for "On-the-fly Machine-Learning Potential Generation".**

FLARE also uses ASE to read ``rsdft.atom``. If the log shows
``SpacegroupValueError`` because space group information is missing,
follow the steps in `Notes on ASE`_ to save the Material again.

++++++++++++++
Notes on HybMD
++++++++++++++

Increasing the thread count does not shorten calculation time and can make
the calculation take longer. To shorten the run, increase the MPI process
count.

MD calculations need a structure with at least two atoms. With a single atom, as in the
primitive cell of face-centered cubic Ni, an error appears when you create the Job, save
it in "Edit Job" or continue it with "Continue Job". In the Modeler, convert the
structure to a conventional cell or a supercell and use that Material.

The only supported choice under "MLIP Device" is the CPU. You cannot select a GPU.

In "Edit Job", if you replace just one of the continuation files (trajectory
or density), the other field does not show which file is already attached.
Check which file you intend to replace.

To continue a calculation, either upload the files directly or select a
completed Job and use "Continue Job". See :doc:`runjob`. "Continue Job"
carries over the original Job's trajectory and pseudopotential files. A
positive integer random seed normally increases by one, for example from
111 to 112. The sequence wraps within the range 1 to 2,147,483,647. A seed
of zero or a blank value stays as it is.

The default "Core Width" is the recommended value for each element and
pseudopotential family (BLPS or HQLPP). Before you select a file, or if
Quloud cannot identify the family, it uses the BLPS recommendation.

Quloud checks the element in an uploaded pseudopotential file against the
element in the structure. A mismatch gives an error when you create the Job,
save it in "Edit Job" or run it with "Continue Job". Check the element
yourself for formats that contain no element information. These include
``.recpot`` files for BLPS, goLPS and DFT-MUEC, and ``.cpi`` files for OEPP.

+++++++++++++
Notes on Psi4
+++++++++++++

Psi4 is available only for molecular Materials. You cannot select it for a
crystal Material.

If you select ROHF under "Reference", choose HF or MP2 as the method.
ROHF does not support DFT exchange-correlation functionals. The form still
lists them, but if you select an unsupported combination, "Create" or
"Save" in "Edit Job" gives an error and the Job is not created or saved.

Some basis sets do not support all elements. If the basis set does not
support an element in the structure, an error appears when you create the
Job or save your edits.

If the method is ωB97X-D3BJ, which includes a dispersion correction, or
MP2, the form hides "van der Waals correction" and "Dispersion Correction
Type". For other methods, if you enable "van der Waals correction", choose
a type from the table. For an unsupported combination, clicking "Create"
or "Save" in "Edit Job" gives an error and lists the supported types.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Method
     - Supported dispersion corrections
   * - HF, CAM-B3LYP
     - D3(BJ), D3(zero)
   * - B3LYP, PBE
     - D3(BJ), D3(zero), D2, NL
   * - M06-2X
     - D3(zero)

NL is unavailable for Geometry Optimization and Molecular Vibration Analysis
because it lacks an analytic gradient.

+++++++++++++++
Notes on SPRKKR
+++++++++++++++

**Use a primitive cell in the Modeler whenever possible. SPRKKR does not
expect a conventional cell and may fail to read its crystal symmetry
information.**

An SCF Job keeps the status "Succeeded" even if it reaches the iteration
limit. Check the iteration count and the calculated values as well as the
status to determine whether the calculation converged.

For Exchange Coupling Parameters (JXC), Step 1, "Select SCF Result", lists
successful SPR-KKR SCF Jobs for the same Material that still have the
required output. Enter a positive integer for both "Number of k points
(NKTAB)" and "Number of Energy mesh (NE)". In itinerant magnets such as
Fe, Co and Ni, exchange coupling to distant atoms affects the Curie
temperature. Increase "Maximum distance from atomic site (CLURAD)" and
check whether the Curie temperature has converged.

The JXC results appear on the Step 2 tab, "Exchange Coupling Parameters".
"Parse Results" selects the Step 1 tab, "Select SCF Result". Select Step 2
again to see the Curie temperature and other results.

+++++++++++++++++++
Notes on Quloud-Mag
+++++++++++++++++++

For Magnetic Monte Carlo, use "Select JXC Result" in Step 1 to select a
successful SPR-KKR exchange coupling Job for the same Material. It supplies
the exchange coupling constants.

"Exchange coupling assignment" defaults to "Shell average (conventional)".
With the option beginning "Per bond", each bond uses its own exchange
coupling J and Dzyaloshinskii–Moriya interaction (DMI) from a fully
relativistic (FREL) JXC calculation. This also enables "Simulation cell",
which defaults to "Same cell as JXC". Select the option beginning
"Conventional cell" to apply the supercell replication factors n1 through n3
to the conventional cell.

**If a Magnetic Monte Carlo Job run in Ver.7.0.4 or later ends as "Timeout" or
"Cancelled", you can continue it from where it stopped under the conditions below.**
Copy the Job with "Copy Job", choose "Output files" as the
source, and run the copy without changing its inputs. The calculation proceeds in sets,
each a combination of one temperature, one magnetic field and one sample. The copy
calculates only the sets that did not finish.

- "Number of Samples" is the only input you can change. If you increase it, the copy
  calculates only the added sets. If you change any other input, the calculation starts
  from the beginning.
- If the total number of sets (temperatures × magnetic fields × samples) does not exceed
  the number of MPI processes, a Job that stops partway leaves no results to continue
  from. The default inputs give 13 sets (13 temperatures, one field and one sample).
- To keep files with averages up to the point where the Job stopped, set "Number of
  Samples" to 2 or more and make the total number of sets several times the number of
  MPI processes. Result cards appear only for Jobs with the status "Succeeded".
- When a Job continues an earlier calculation, its log shows
  ``heis_progress: resume: done=<finished sets>/<total sets>``.
- To start over, choose "Input files" as the source in "Copy Job". If the inputs of the
  copy include the progress record ``heis_progress.log``, delete it in "Files" before you
  run the Job. The record is included when you copy a Job that itself continued an
  earlier calculation.

**In Ver.7.0.4, the total energy from Magnetic Monte Carlo is always zero.** This applies
to the output files as well as the plot.

LLG Dynamics uses only the physical quantities you enter, such as M0, A0, the anisotropy
constants and alpha, and the mesh. **It does not use the structure or composition of the
selected Material.** With the default values, every Material gives the same result. Enter
values that suit your Material. You can also derive them from SPR-KKR results.

Set "Time Step" to at most the simulation time. Set
"Thermalization Time" to zero to skip thermalization or to at least one
time step to use it. For an alternating magnetic field, choose a time step
that gives more than two steps per period.
