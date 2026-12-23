===============================
Visualizing calculation results
===============================

.. note::

   This chapter covers Quloud Ver.7.0.4 (checked on December 23, 2026).

------------------------------
Overview
------------------------------

After a calculation succeeds, Quloud can extract values and plots from its
output files and display them under "Results" on the Job details screen.
Each card covers one group of results, such as SCF, electronic structure or
band structure.

For most Jobs, click "Parse Results" to create the cards. The "Effective
Mass" card appears automatically when the calculation succeeds.

.. note::

   In Ver.6.1.2, you viewed calculation results by choosing a Property from
   "Select Property" on the Material details screen. In Ver.7.0, results
   appear first on the Job details screen. From there, you can add the
   results you need to a Property. See :doc:`property`.

------------------------------
Prerequisites
------------------------------

To create result cards, the Job must have the status "Succeeded". The table shows what appears
under "Results" for other statuses. See :doc:`runjob`.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Status
     - Message under "Results"
   * - Registered
     - The job has not been run yet.
   * - Submitted / Prepared / Running
     - The job is running. Run "Parse Results" after it completes.
   * - Cancelled
     - The job was cancelled.
   * - Failed
     - The job failed.
   * - Timeout
     - No status message appears.

While a cancellation request is pending, the Job keeps its current status.
"Results" continues to show the running message in the table above.

------------------------------
Procedure
------------------------------

##############################
1. Click "Parse Results"
##############################

On the Job details screen, select "Results" in the left menu. Click "Parse
Results" at the top right to extract results from the output files. Before
you do this, the screen displays the following message.

   Run "Parse Results" to see the results here.

**Clicking "Parse Results" again does not create duplicate cards.** Quloud
recreates the card for each group of results, including any cards you deleted.

##############################
2. Switch between steps
##############################

In a multistep workflow, select a step's tab to see only the results from
the calculation performed in that step.

.. figure:: images/v70/visualization_results_step1.png
   :alt: Below Parse Results are tabs for Single-Point SCF, Fixed-Potential Electronic Structure (Band) and Electronic Band Structure. Step 1 shows SCF, Structure Optimization, Electronic Structure and Stress / Pressure cards, with a source and a parsed time below each table. The SCF card includes the smearing contribution (−TS) and the internal energy U (F+TS).

   Results for step 1

Just as some steps have no input fields, **some steps have no results**.
Their tabs display "There are no results for this step."

##############################
3. Read a card
##############################

At the bottom of a card, ``source`` identifies the file the values came from.
The ``parsed`` timestamp shows when Quloud last parsed the output. Parsing the same output again updates this timestamp.

------------------------------
Types of result cards
------------------------------

##############################
Tables of values
##############################

These cards show values extracted from output files. The "SCF", "Electronic
Structure" and "Stress / Pressure" cards in the example above are tables of
values. See "Values extracted for each workflow" below for the values
available for each calculation.

For Quantum ESPRESSO calculations with smearing, the "SCF" card also shows "Smearing
contribution (−TS)" and "Internal energy U (F+TS)". These values do not appear for
calculations with fixed occupations. To add them to a Job run in Ver.7.0.3 or earlier,
click "Parse Results".

**In Ver.7.0.4, "Total force" on the "Structure Optimization" card means different things
for different engines.** For Quantum ESPRESSO, it is the square root of the sum of the
squares of the force components on all atoms, excluding fixed components. It is
therefore never smaller than the largest force on a single atom. It is in Ry/Bohr, while the force convergence threshold is in
eV/Å. Even after conversion, a value above the threshold does not necessarily mean that
the calculation has not converged. For the force on each atom, see the last "Forces acting
on atoms" section in the file shown as ``source``. For OpenMX, "Total force" is the
largest force on a single atom.

##############################
Structures
##############################

Calculations that change the structure, such as geometry or lattice
optimization, also produce a final structure card.

.. figure:: images/v70/visualization_results_structure.png
   :alt: The top row for a lattice optimization shows Chemical Structure, Crystal Structure (including lattice lengths and angles, volume, space group and site count) and Final Structure, a 3D view of atoms and bonds. SCF, Structure Optimization and Lattice Optimization appear below.

   Structure cards for a lattice optimization

- "Chemical Structure" lists the number of element types, chemical formula,
  number of atomic sites, total electrons and valence electrons.
- "Crystal Structure" lists the lattice constants, angles, volume, space
  group and number of symmetry operations.
- "Final Structure" shows the structure after the calculation in 3D.

Quloud creates these cards automatically for the workflow. They are not listed in the
tables under "Values extracted for each workflow".

##############################
Plots and animations
##############################

Depending on the workflow, you can view a graph of the results or an
animation of the structure.

.. figure:: images/v70/visualization_results_band.png
   :alt: Step 3 shows a Band Structure plot of energy in eV along Γ–X–W–K–Γ–L–U–W–L–K–U–X. A red dashed line marks the Fermi level. The legend reads Up & Down Spin. Min, Max and Apply appear above the Brillouin Zone view. The Bands card on the right gives the elapsed time.

   Band plot for Electronic Band Structure

To change the energy range on a band or density of states plot, enter
values in "Min (eV)" and "Max (eV)", then click "Apply".

.. list-table::
   :header-rows: 1
   :widths: 30 22 48

   * - Workflow
     - Engine
     - What you can view
   * - Electronic Band Structure
     - All supporting engines
     - A band plot and a "Brillouin Zone" view below it showing the zone and k-point path.
   * - Effective Mass
     - Quantum ESPRESSO
     - Effective mass for each band-edge segment, with the points for each segment overlaid on the band plot.
   * - Electrostatic Potential
     - Quantum ESPRESSO
     - A planar average plotted along the selected a, b or c axis.
   * - Density of States (DOS)
     - All supporting engines
     - A density of states curve.
   * - Projected Density of States (PDOS)
     - Quantum ESPRESSO
     - Partial density of states curves for individual orbitals.
   * - Phonon Band Dispersion (matdyn)
     - Quantum ESPRESSO
     - A phonon band plot.
   * - Phonon DOS (matdyn)
     - Quantum ESPRESSO
     - A phonon density of states curve.
   * - X-ray Absorption Spectrum (XSpectra)
     - Quantum ESPRESSO
     - The absorption spectrum.
   * - NEB (Nudged Elastic Band)
     - All supporting engines
     - The atomic trajectory in a structure viewer.
   * - Classical MD / Machine-Learning Potential MD / Molecular Dynamics
     - All supporting engines
     - Time series plots and the atomic trajectory in a structure viewer.
   * - Polymer Equilibration MD
     - RadonPy
     - Density over time and the trajectory.
   * - Molecular Vibration Analysis
     - Psi4
     - Thermodynamic quantities and a list of vibrational modes.
   * - Single-Point SCF
     - Psi4
     - Orbital energies, the HOMO-LUMO gap and the dipole moment.
   * - Exchange Coupling Parameters
     - OpenMX and SPRKKR
     - Exchange coupling (Jij) as a function of interatomic distance.
   * - Magnetic Monte Carlo
     - Quloud-Mag
     - Magnetization, magnetic susceptibility, entropy and total energy as functions of temperature.
   * - LLG Dynamics
     - Quloud-Mag
     - Magnetization and individual energy contributions over time.

Each row of the effective mass table represents one band-edge segment.
"Series" identifies the segment by the same name as in the plot legend.
The row gives the carrier (electron or hole), band, starting k-point and
direction. A "Spin" column appears when spin information is available.

The "five-point" and "finite difference" columns give the effective mass in
units of the free electron mass. Hole masses appear as negative values.
When an extremum lies between k-points, the two segments on either side can
give different masses even for the same valley. Sampling the band path with
more k-points brings the two values closer together.

.. figure:: images/v70/visualization_results_effmass.png
   :alt: The Effective Mass card has 15 rows showing series, carrier, band, starting k-point, direction and two estimates of m*/m₀. Electron values are positive and hole values negative. Below, colored segment points match the band plot legend. A red dashed line marks the Fermi level. Min, Max and Apply control the energy range.

   Effective masses and their segments on the band plot

For an electrostatic potential Job, click "Parse Results" to create the
"Electrostatic Potential (Planar Average)" card. Select "a axis", "b axis"
or "c axis" to see the potential averaged over planes perpendicular to that
axis. The plot shows the sum of the local ionic and Hartree potentials in eV
against position in Å.

The zero of potential is arbitrary in a periodic system. For uses such as
the FNV correction for defects, take the difference between the values for
the pristine crystal and the defect cell. For the full three-dimensional
data, use the output file ``QuloudJob.potential.cube``.

.. figure:: images/v70/visualization_results_potential.png
   :alt: The Electrostatic Potential (Planar Average) card has the a axis selected. The curve shows electrostatic potential in eV against position in Å. Text below explains the planar average of the local ionic plus Hartree potential, the arbitrary zero and the location of the 3D data in QuloudJob.potential.cube.

   Planar average of the electrostatic potential

The Magnetic Monte Carlo and LLG Dynamics plots have two drop-down menus.
Select a physical quantity in the first and a component in the second.
When there are many data points, a note above the plot indicates that only
a subset is displayed.

.. note::

   In Ver.7.0.4, the following values are not displayed correctly. For details, see the
   notes for each engine in :doc:`specifications`.

   - The total density of states (tdos) from spin-polarized Density of States (DOS)
     calculations with OpenMX or RSDFT
   - The total energy from Magnetic Monte Carlo with Quloud-Mag

---------------------------------
View results from the new engines
---------------------------------

For GROMACS and HybMD MD runs, you can view quantities such as temperature, total
energy, potential energy and kinetic energy over time, along with the atomic
trajectory. The HybMD SCF step has no table of result values.

GROMACS also shows pressure, volume and density over time. Choose the quantity under
"Select Data" below the plot. In the NVE and NVT ensembles,
the cell is fixed, so volume and density stay constant. To add these plots to a Job run in
Ver.7.0.3 or earlier, click "Parse Results".

.. figure:: images/v70/visualization_results_gromacs_md.png
   :alt: The Time Evolution Data (MD) card plots Density (g/cm^3) against Time (ps). Below the plot, Density is chosen under Select Data, followed by the source file and the parsed time.

   Density over time in a GROMACS NPT run

For RadonPy, "Polymer Equilibration MD" shows density over time and the
trajectory. Other polymer property calculations have no dedicated result
cards. See :doc:`files` to view their output files.

For Psi4, the SCF results show orbital energies, the HOMO-LUMO gap and the
dipole moment. Molecular vibration analysis lists thermodynamic quantities
and vibrational modes. After geometry optimization, use the structure card
to inspect the resulting structure.

------------------------------
Actions on a card
------------------------------

Click the three-dot menu (⋮) at the top right of a card.

.. figure:: images/v70/visualization_card_menu.png
   :alt: The SCF card's three-dot menu shows Add to Property and, in red, Delete.

   Result card menu

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Menu item
     - Action
   * - "Add to Property"
     - Register the card as a Property so you can compare results for the
       Material. See :doc:`property`.
   * - "Save as Material"
     - Available only on the final structure card. Save the calculated
       structure as a new Material for further calculations.
   * - "Delete"
     - Confirm to delete the card. If the card is registered as a Property,
       deleting it also removes that registration. The output files remain
       available. Click "Parse Results" to recreate the card, then register
       it again if you want to use it as a Property.

------------------------------
Notes
------------------------------

- **A successful Job can produce no cards.** The workflow may have no result
  extraction rules, or the required output file may be missing from this
  Job. Click "Parse Results" to see the reason.
- Jobs created in Ver.6.1.2 or earlier display different results from those
  created in Ver.7.0. See :doc:`specifications`.
- **If NEB with ASE reaches its step limit before converging, the "NEB (Reaction
  Path)" card displays a warning.** Use the activation energy and other values
  on the card for reference only. If NEB with OpenMX does not converge, the Job
  status changes to "Failed".
- To download the output files themselves, select "Files" in the left menu.
  See :doc:`files`.

----------------------------------
Values extracted for each workflow
----------------------------------

The tables below list the values shown on numerical result cards, grouped by
engine and workflow. Each heading, such as "SCF" or "Electronic Structure",
corresponds to one card. Plots and structure cards are described above.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Column
     - Meaning
   * - Name
     - The name of the value on the card.
   * - Key
     - The internal identifier for the value.
   * - Type
     - The type of value.
   * - Unit
     - The unit of the value, or ``-`` if it has no unit.

.. include:: _generated/results_all.rst
