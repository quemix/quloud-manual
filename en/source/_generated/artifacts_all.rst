.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. マスタ取得日時（dump 実行）: 2026-12-23T04:50:01Z
.. マスタ同期日時: 2026-12-23T04:49:48Z
.. 再生成: make dump && make generate


######
ASE-MD
######

++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``ase.in``
     - -
     - text
   * - Trajectory
     - ``QuloudJob.traj``
     - -
     - traj

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``ase.in``
     - -
     - text
   * - Trajectory
     - ``QuloudJob.traj``
     - -
     - traj

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``ase.in``
     - -
     - text
   * - Main output
     - ``asemd.out``
     - -
     - text
   * - Trajectory
     - ``QuloudJob.md``
     - -
     - ext\_xyz
   * - Trajectory
     - ``QuloudJob.traj``
     - -
     - traj
   * - Structure
     - ``QuloudJob.xyz``
     - -
     - xyz

+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``ase.in``
     - -
     - text
   * - Main output
     - ``neb_summary.json``
     - -
     - json


#####
FLARE
#####

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.yaml``
     - FLARE OTF settings file (the only argument of flare-otf)
     - yaml
   * - Main output
     - ``*lmp.flare``
     - Potential coefficients for LAMMPS (lmp.flare / L\_inv\_lmp.flare / sparse\_desc\_lmp.flare)
     - text
   * - Main output
     - ``myotf.out``
     - OTF run log (time series of energy, temperature, and uncertainty)
     - text
   * - Main output
     - ``myotf_flare.json``
     - Trained FLARE model (sparse GP)
     - json
   * - Auxiliary output
     - ``QuloudJob.mdene``
     - Time series of MD energies (generated from myotf.out)
     - text
   * - Auxiliary output
     - ``espresso.pwi``
     - Input of the QE run called internally by FLARE (last DFT call)
     - text
   * - Auxiliary output
     - ``espresso.pwo``
     - Output of the QE run called internally by FLARE (last DFT call)
     - text
   * - Auxiliary output
     - ``myotf-hyps.dat``
     - Training history of the Gaussian process hyperparameters
     - text
   * - Auxiliary output
     - ``myotf_atoms.json``
     - Atomic configuration at the final step (JSON representation of ASE Atoms)
     - json
   * - Auxiliary output
     - ``myotf_checkpt.json``
     - OTF restart checkpoint (read when otf.mode is restart)
     - json
   * - Auxiliary output
     - ``myotf_dft.pickle``
     - Internal state of the DFT calculator (Python pickle; not downloadable)
     - binary
   * - Trajectory
     - ``QuloudJob.md``
     - Trajectory (generated from myotf.out)
     - ext\_xyz
   * - Trajectory
     - ``myotf.xyz``
     - Structures of all OTF steps (extended XYZ)
     - xyz
   * - Structure
     - ``myotf_dft.xyz``
     - Structure of the frame for which DFT (QE) was actually called
     - xyz


#######
GROMACS
#######

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``*.gro``
     - Initial structure file (GROMACS format)
     - text
   * - Input
     - ``*.itp``
     - Topology include file (force field and molecule definitions)
     - text
   * - Input
     - ``*.top``
     - Topology file (including force field information)
     - text
   * - Input
     - ``em.mdp``
     - Energy minimization parameter file (automatically generated)
     - text
   * - Main output
     - ``em.gro``
     - Final structure after minimization
     - text
   * - Auxiliary output
     - ``em.edr``
     - Energy data (binary)
     - binary
   * - Trajectory
     - ``em.trr``
     - All-frame trajectory
     - binary
   * - Log
     - ``em.log``
     - Energy minimization log
     - text

++++++++++++
Classical MD
++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``*.gro``
     - Initial structure file (GROMACS format)
     - text
   * - Input
     - ``*.itp``
     - Topology include file (force field and molecule definitions)
     - text
   * - Input
     - ``*.top``
     - Topology file (including force field information)
     - text
   * - Input
     - ``nvt.mdp``
     - MD parameter file (automatically generated)
     - text
   * - Main output
     - ``nvt.gro``
     - Final structure after MD
     - text
   * - Auxiliary output
     - ``nvt.edr``
     - Energy data (binary)
     - binary
   * - Trajectory
     - ``nvt.trr``
     - Full-precision trajectory (written when the velocity output interval is set)
     - binary
   * - Trajectory
     - ``nvt.xtc``
     - Compressed trajectory
     - binary
   * - Log
     - ``nvt.log``
     - MD log
     - text


#####
HybMD
#####

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``md.ini``
     - -
     - text
   * - Main output
     - ``md.log``
     - -
     - text
   * - Trajectory
     - ``md.traj``
     - -
     - traj

++++++++++++++++
Single-Point SCF
++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``scf.ini``
     - -
     - text


######
LAMMPS
######

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.lmp``
     - Initial structure (LAMMPS data format)
     - text
   * - Input
     - ``in.QuloudJob``
     - LAMMPS input script (generated by Quloud)
     - text
   * - Main output
     - ``log.lammps``
     - LAMMPS standard log (including the time series of the thermo output)
     - text
   * - Trajectory
     - ``QuloudJob.lammpstrj``
     - Atomic structure trajectory (dump output)
     - text
   * - Structure
     - ``QuloudJob.out.lmp``
     - Final structure (write\_data output; source for conversion to rsdft.atom.out.cif)
     - text

++++++++++++
Classical MD
++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.lmp``
     - Initial structure (LAMMPS data format)
     - text
   * - Input
     - ``in.QuloudJob``
     - LAMMPS input script (generated by Quloud)
     - text
   * - Main output
     - ``log.lammps``
     - LAMMPS standard log (including the time series of the thermo output)
     - text
   * - Trajectory
     - ``QuloudJob.lammpstrj``
     - Atomic structure trajectory (dump output)
     - text
   * - Structure
     - ``QuloudJob.out.lmp``
     - Final structure (write\_data output; source for conversion to rsdft.atom.out.cif)
     - text


##########
Quloud-Mag
##########

++++++++++++++++++++
Magnetic Monte Carlo
++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob_JXC_XCPLTEN_Dij.dat``
     - Bond table of the DMI vectors of the parent JXC (per-bond method only)
     - text
   * - Input
     - ``boundary.in``
     - Boundary conditions
     - text
   * - Input
     - ``control.in``
     - Control parameters
     - text
   * - Input
     - ``heis.in``
     - Heisenberg model input file
     - text
   * - Input
     - ``heis_bonds.in``
     - Table of per-bond exchange (J\_iso, DMI) (per-bond method only)
     - text
   * - Input
     - ``omp.in``
     - OpenMP thread count settings
     - text
   * - Main output
     - ``entropy_max*.txt``
     - Temperature dependence of the entropy (total / x / y / z components / component along the applied field)
     - text
   * - Main output
     - ``magnetic_susceptibility*.txt``
     - Temperature dependence of the susceptibility (total / x / y / z components / component along the applied field)
     - text
   * - Main output
     - ``magnetization_T*.txt``
     - Temperature dependence of the magnetization (total / x / y / z components / component along the applied field)
     - text
   * - Main output
     - ``total_energy_T_1_max.txt``
     - Temperature dependence of the total energy
     - text
   * - Auxiliary output
     - ``magnetization_loop*.txt``
     - Raw data of the magnetization loop (large; download only)
     - text
   * - Auxiliary output
     - ``total_energy_loop*.txt``
     - Raw data of the total-energy loop (large; download only)
     - text

++++++++++++
LLG Dynamics
++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``control.in``
     - Control parameters
     - text
   * - Input
     - ``omp.in``
     - OpenMP thread count settings
     - text
   * - Input
     - ``structure.in``
     - Micromagnetics structure input file
     - text
   * - Main output
     - ``*_energy_micro_loop.txt``
     - Time evolution of the energy breakdown (exchange / anisotropy / demagnetizing / external field / total energy)
     - text
   * - Main output
     - ``magnetization_micro_loop_*.txt``
     - Time evolution of the magnetization (total / x / y / z components)
     - text
   * - Auxiliary output
     - ``*configuration_micro_loop.txt``
     - Spatial distribution snapshot (large; download only)
     - text


######
OpenMX
######

++++++++++++++++
Single-Point SCF
++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``openmx.in``
     - OpenMX input file
     - text
   * - Main output
     - ``QuloudJob.out``
     - OpenMX standard output (SCF convergence history, total energy, eigenvalues, etc.)
     - text
   * - Log
     - ``QuloudJob.err``
     - OpenMX standard error output
     - text
   * - Log
     - ``openmx.exec.log``
     - OpenMX standard output
     - text

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``openmx.in``
     - OpenMX input file
     - text
   * - Main output
     - ``QuloudJob.out``
     - OpenMX standard output (SCF convergence history, total energy, eigenvalues, etc.)
     - text
   * - Log
     - ``QuloudJob.err``
     - OpenMX standard error output
     - text
   * - Log
     - ``openmx.exec.log``
     - OpenMX standard output
     - text

++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``openmx.in``
     - OpenMX input file
     - text
   * - Main output
     - ``QuloudJob.out``
     - OpenMX standard output (SCF convergence history, total energy, eigenvalues, etc.)
     - text
   * - Log
     - ``QuloudJob.err``
     - OpenMX standard error output
     - text
   * - Log
     - ``openmx.exec.log``
     - OpenMX standard output
     - text

+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``openmx.in``
     - OpenMX input file
     - text
   * - Main output
     - ``QuloudJob.out``
     - OpenMX standard output (SCF convergence history, total energy, eigenvalues, etc.)
     - text
   * - Log
     - ``QuloudJob.err``
     - OpenMX standard error output
     - text
   * - Log
     - ``openmx.exec.log``
     - OpenMX standard output
     - text

++++++++++++++
Effective Mass
++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``effmass.json``
     - Effective mass results (effective mass for each segment, and band diagram data used for the overlay)
     - json
   * - Auxiliary output
     - ``band.json``
     - Band diagram data created from the output of the parent band calculation
     - json

+++++++++++++++++
Density of States
+++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``openmx.in``
     - OpenMX input file
     - text
   * - Main output
     - ``QuloudJob.out``
     - OpenMX standard output (SCF convergence history, total energy, eigenvalues, etc.)
     - text
   * - Log
     - ``QuloudJob.err``
     - OpenMX standard error output
     - text
   * - Log
     - ``openmx.exec.log``
     - OpenMX standard output
     - text

++++++++++++++++++
Molecular Dynamics
++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``openmx.in``
     - OpenMX input file
     - text
   * - Main output
     - ``QuloudJob.ene``
     - Table of energy, temperature, and cell information at each MD step
     - text
   * - Main output
     - ``QuloudJob.out``
     - OpenMX standard output (SCF convergence history, total energy, eigenvalues, etc.)
     - text
   * - Auxiliary output
     - ``QuloudJob.md2``
     - Structure at the final step (with Mulliken charges and spins)
     - text
   * - Auxiliary output
     - ``openmx.in#``
     - Input written back by OpenMX after interpretation (with default values filled in)
     - text
   * - Trajectory
     - ``QuloudJob.md``
     - MD trajectory (XYZ including the time, energy, and cell vectors of each step)
     - text
   * - Structure
     - ``QuloudJob.bulk.xyz``
     - Bulk structure with periodic boundaries expanded (XYZ)
     - xyz
   * - Structure
     - ``QuloudJob.cif``
     - Final structure (CIF)
     - cif
   * - Structure
     - ``QuloudJob.xyz``
     - Final structure (XYZ)
     - xyz
   * - Log
     - ``QuloudJob.err``
     - OpenMX standard error output
     - text
   * - Log
     - ``openmx.exec.log``
     - OpenMX standard output
     - text

+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``openmx.in``
     - OpenMX input file
     - text
   * - Main output
     - ``QuloudJob.neb.ene``
     - Energy profile of the reaction path (energy of each image)
     - text
   * - Main output
     - ``QuloudJob.out``
     - OpenMX standard output (SCF convergence history, total energy, eigenvalues, etc.)
     - text
   * - Auxiliary output
     - ``QuloudJob.neb.opt``
     - NEB path optimization log (maximum force per image, etc.)
     - text
   * - Trajectory
     - ``QuloudJob.neb.md``
     - Animation structures of all images (Image index format)
     - text
   * - Structure
     - ``QuloudJob.neb.xyz``
     - Structures of all images (neb.md without the Cell\_Vectors columns)
     - text
   * - Log
     - ``QuloudJob.err``
     - OpenMX standard error output
     - text
   * - Log
     - ``openmx.exec.log``
     - OpenMX standard output
     - text

++++++++++++++++++++++++++++
Exchange Coupling Parameters
++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``jx.config``
     - OpenMX jx (exchange coupling constant calculation) settings file
     - text
   * - Main output
     - ``jx.log``
     - OpenMX jx (exchange coupling constant calculation) run log (including J\_ij data)
     - text
   * - Auxiliary output
     - ``QuloudJob.scfout``
     - OpenMX SCF wavefunctions and Hamiltonian (input of jx, binary)
     - binary
   * - Log
     - ``jx.exec.log``
     - OpenMX jx (exchange coupling constant calculation) standard output
     - text
   * - Log
     - ``openmx_scf.exec.log``
     - Standard output of OpenMX (SCF before the exchange coupling constant calculation)
     - text


####
Psi4
####

++++++++++++++++
Single-Point SCF
++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``psi4_input.in``
     - Psi4 input script (Python format)
     - text
   * - Main output
     - ``psi4.out``
     - Psi4 calculation log (including energies, etc.)
     - text

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``psi4_input.in``
     - Psi4 input script (Python format)
     - text
   * - Main output
     - ``psi4.out``
     - Psi4 calculation log (including the final energy and optimized structure)
     - text
   * - Structure
     - ``rsdft.atom.out.xyz``
     - Final structure after Psi4 geometry optimization (XYZ format)
     - text

++++++++++++++++++++++++++++
Molecular Vibration Analysis
++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``psi4_input.in``
     - Psi4 input script (Python format)
     - text
   * - Main output
     - ``psi4.out``
     - Psi4 calculation log (including frequencies and thermochemical data)
     - text


################
Quantum ESPRESSO
################

++++++++++++++++
Single-Point SCF
++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.scf.in``
     - -
     - text
   * - Input
     - ``<name>.upf``
     - -
     - upf
   * - Main output
     - ``QuloudJob.scf.out``
     - -
     - text
   * - Main output
     - ``work``
     - -
     - dir
   * - Log
     - ``QuloudJob.scf.err``
     - -
     - text

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.scf.in``
     - -
     - text
   * - Input
     - ``<name>.upf``
     - -
     - upf
   * - Main output
     - ``QuloudJob.scf.out``
     - -
     - text
   * - Main output
     - ``work``
     - -
     - dir
   * - Log
     - ``QuloudJob.scf.err``
     - -
     - text

++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.scf.in``
     - -
     - text
   * - Input
     - ``<name>.upf``
     - -
     - upf
   * - Main output
     - ``QuloudJob.scf.out``
     - -
     - text
   * - Main output
     - ``work``
     - -
     - dir
   * - Log
     - ``QuloudJob.scf.err``
     - -
     - text

+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.bands.in``
     - -
     - text
   * - Input
     - ``QuloudJob.bands2.in``
     - -
     - text
   * - Main output
     - ``QuloudJob.bands.out``
     - -
     - text
   * - Main output
     - ``QuloudJob.bands2.out``
     - -
     - text
   * - Main output
     - ``QuloudJob.nscf.out``
     - -
     - text
   * - Main output
     - ``QuloudJob.scf.out``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.bands``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.bands.gnu``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.bands.rap``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.bands2``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.bands2.gnu``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.bands2.rap``
     - -
     - text
   * - Auxiliary output
     - ``band.json``
     - -
     - json
   * - Log
     - ``QuloudJob.bands.err``
     - -
     - text
   * - Log
     - ``QuloudJob.bands2.err``
     - -
     - text
   * - Log
     - ``QuloudJob.scf.err``
     - -
     - text

++++++++++++++
Effective Mass
++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``effmass.json``
     - Effective mass results (effective mass for each segment, and band diagram data used for the overlay)
     - json
   * - Auxiliary output
     - ``band.json``
     - Band diagram data created from the output of the parent band calculation
     - json

+++++++++++++++++++++++
Electrostatic Potential
+++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.avg_a.in``
     - average.x input (a axis)
     - text
   * - Input
     - ``QuloudJob.avg_b.in``
     - average.x input (b axis)
     - text
   * - Input
     - ``QuloudJob.avg_c.in``
     - average.x input (c axis)
     - text
   * - Input
     - ``QuloudJob.pp.in``
     - pp.x input (plot\_num 11)
     - text
   * - Main output
     - ``QuloudJob.potential.cube``
     - Electrostatic potential (V\_bare + V\_H, Ry) as a Gaussian cube
     - cube
   * - Auxiliary output
     - ``QuloudJob.avg_a.dat``
     - Planar average along the a axis (bohr, Ry)
     - text
   * - Auxiliary output
     - ``QuloudJob.avg_b.dat``
     - Planar average along the b axis (bohr, Ry)
     - text
   * - Auxiliary output
     - ``QuloudJob.avg_c.dat``
     - Planar average along the c axis (bohr, Ry)
     - text
   * - Auxiliary output
     - ``QuloudJob.potential.filplot``
     - Intermediate pp.x file (read by average.x)
     - text
   * - Auxiliary output
     - ``electrostatic_potential.json``
     - Planar average converted to Å and eV (created by Parse Results)
     - json
   * - Log
     - ``QuloudJob.pp.out``
     - pp.x standard output
     - text

+++++++++++++++++
Density of States
+++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.dos.in``
     - -
     - text
   * - Main output
     - ``QuloudJob.dos``
     - -
     - text
   * - Main output
     - ``QuloudJob.dos.out``
     - -
     - text
   * - Main output
     - ``QuloudJob.nscf.out``
     - -
     - text
   * - Main output
     - ``QuloudJob.scf.out``
     - -
     - text
   * - Auxiliary output
     - ``dos.json``
     - -
     - json
   * - Log
     - ``QuloudJob.scf.err``
     - -
     - text

+++++++++++++++++++++++++++
Projected Density of States
+++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.nscf.in``
     - -
     - text
   * - Input
     - ``QuloudJob.pdos.in``
     - -
     - text
   * - Input
     - ``QuloudJob.scf.in``
     - -
     - text
   * - Main output
     - ``QuloudJob.nscf.out``
     - -
     - text
   * - Main output
     - ``QuloudJob.pdos.out``
     - -
     - text
   * - Main output
     - ``QuloudJob.scf.out``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.pdos.pdos_atm#*``
     - -
     - text
   * - Auxiliary output
     - ``QuloudJob.pdos.pdos_tot``
     - -
     - text
   * - Auxiliary output
     - ``atomic_proj.xml``
     - -
     - xml
   * - Auxiliary output
     - ``pdos.json``
     - -
     - json
   * - Log
     - ``QuloudJob.scf.err``
     - -
     - text

+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.scf.in``
     - Record of the pseudopotential selection (not passed directly to neb.x in NEB)
     - text
   * - Input
     - ``QuloudJob.neb.in`` or ``neb.in``
     - neb.x input (the former name neb.in is also accepted)
     - text
   * - Input
     - ``<name>.upf``
     - -
     - upf
   * - Main output
     - ``QuloudJob.dat``
     - Energy profile along the path (reaction coordinate / energy [eV] / error [eV/A])
     - text
   * - Main output
     - ``neb.out``
     - neb.x standard output (activation energy, per-image energies, convergence status)
     - text
   * - Main output
     - ``work``
     - -
     - dir
   * - Auxiliary output
     - ``QuloudJob.int``
     - Interpolated curve of the path energy
     - text
   * - Auxiliary output
     - ``QuloudJob.path``
     - Restart information for path optimization
     - text
   * - Auxiliary output
     - ``pw_<number>.in``
     - Per-image pw.x inputs generated by neb.x
     - text
   * - Auxiliary output
     - ``neb.dat``
     - &PATH namelist that neb.x extracts from the input (a product, not an input)
     - text
   * - Structure
     - ``QuloudJob.axsf``
     - Animation structures of all images (XCrySDen AXSF)
     - axsf
   * - Structure
     - ``QuloudJob.crd``
     - Atomic coordinates of all images (ATOMIC\_POSITIONS format)
     - text
   * - Structure
     - ``QuloudJob.xyz``
     - Structures of all images (XYZ)
     - xyz
   * - Log
     - ``neb.err``
     - neb.x standard error output
     - text

++++++
Phonon
++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.ph.in`` or ``ph.in``
     - ph.x input (DFPT; the former name ph.in is also accepted)
     - text
   * - Main output
     - ``ph.out``
     - ph.x standard output (frequencies and computation time for each q-point)
     - text
   * - Auxiliary output
     - ``QuloudJob.dyn<number>`` or ``matdyn.dyn<number>``
     - Dynamical matrices (fildyn; dyn0 holds the q-point grid information, dyn1 and later hold each q-point)
     - text
   * - Log
     - ``ph.err``
     - ph.x standard error output
     - text

++++++++++++++++++++++++++++++++++++
X-ray Absorption Spectrum (XSpectra)
++++++++++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.xspectra.in`` or ``xspectra.in``
     - xspectra.x input (the former name xspectra.in is also accepted)
     - text
   * - Main output
     - ``xanes.dat``
     - XANES spectrum (energy vs. absorption intensity)
     - text
   * - Main output
     - ``xspectra.out``
     - xspectra.x standard output (convergence status, computation time)
     - text
   * - Auxiliary output
     - ``Core.wfc``
     - Core wavefunctions (filecore)
     - text
   * - Auxiliary output
     - ``xanes.sav``
     - xspectra.x restart data (Lanczos coefficients)
     - binary
   * - Log
     - ``xspectra.err``
     - xspectra.x standard error output
     - text

+++++++++++++++++++++++++++++++++
SCF for X-ray Absorption Spectrum
+++++++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.scf.in``
     - -
     - text
   * - Input
     - ``<name>.upf``
     - -
     - upf
   * - Main output
     - ``QuloudJob.scf.out``
     - -
     - text
   * - Main output
     - ``work``
     - -
     - dir
   * - Log
     - ``QuloudJob.scf.err``
     - -
     - text

++++++++++++++++++++++++++++++++++++
Fixed-Potential Electronic Structure
++++++++++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``QuloudJob.nscf.out``
     - -
     - text

+++++++++++++++++++++++++++++++++++++++++++
Fixed-Potential Electronic Structure (Band)
+++++++++++++++++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.nscf.in``
     - -
     - text
   * - Main output
     - ``QuloudJob.nscf.out``
     - -
     - text

+++++++++++++++++++++
Force Constants (q2r)
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.q2r.in`` or ``q2r.in``
     - q2r.x input (the former name q2r.in is also accepted)
     - text
   * - Main output
     - ``QuloudJob.fc`` or ``matdyn.fc``
     - Real-space force constants (flfrc; input of matdyn.x)
     - text
   * - Main output
     - ``q2r.out``
     - q2r.x standard output
     - text

+++++++++++++++++++++++++++++++
Phonon Band Dispersion (matdyn)
+++++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.matdyn.in`` or ``matdyn_disp.in``
     - matdyn.x input (dispersion curve; the former name matdyn\_disp.in is also accepted)
     - text
   * - Main output
     - ``QuloudJob.freq`` or ``matdyn.freq``
     - Phonon frequencies (flfrq)
     - text
   * - Main output
     - ``matdyn_disp.out``
     - matdyn.x standard output (dispersion curve)
     - text
   * - Auxiliary output
     - ``QuloudJob.freq.gp`` or ``matdyn.freq.gp``
     - Phonon frequencies (gnuplot format)
     - text
   * - Auxiliary output
     - ``matdyn.modes``
     - Phonon eigenvectors (flvec)
     - text

+++++++++++++++++++
Phonon DOS (matdyn)
+++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.matdyn.in`` or ``matdyn_dos.in``
     - matdyn.x input (phonon DOS; the former name matdyn\_dos.in is also accepted)
     - text
   * - Main output
     - ``QuloudJob.dos`` or ``matdyn.dos``
     - Phonon density of states (fldos)
     - text
   * - Main output
     - ``matdyn_dos.out``
     - matdyn.x standard output (phonon DOS)
     - text
   * - Auxiliary output
     - ``QuloudJob.freq.gp`` or ``matdyn.freq.gp``
     - Phonon frequencies (gnuplot format)
     - text
   * - Auxiliary output
     - ``QuloudJob.freq`` or ``matdyn.freq``
     - Phonon frequencies (flfrq)
     - text
   * - Auxiliary output
     - ``matdyn.modes``
     - Phonon eigenvectors (flvec)
     - text


#######
RadonPy
#######

+++++++++++++++++++++++++++++++++++++++
QM Geometry Optimization & RESP Charges
+++++++++++++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``monomer.pickle``
     - Monomer object with RESP charges (file handed over to the next step)
     - binary
   * - Main output
     - ``qm_result.json``
     - QM calculation results (HOMO/LUMO, dipole moment, polarizability, etc.)
     - json
   * - Log
     - ``psi4.log`` or ``*_psi4*.log``
     - Psi4 calculation log
     - text

++++++++++++++++++++++++
Polymer Equilibration MD
++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``monomer.pickle``
     - Monomer object carried over from the QM step
     - binary
   * - Main output
     - ``eq_result.json``
     - Equilibration MD results (density, energy, Rg, etc.)
     - json
   * - Auxiliary output
     - ``polymer_cell.lammps`` or ``eq<number>_last.data``
     - LAMMPS data file (amorphous polymer cell)
     - text
   * - Trajectory
     - ``eq.xtc`` or ``eq<number>.xtc``
     - Equilibration MD trajectory (XTC format)
     - binary
   * - Log
     - ``eq.log`` or ``eq<number>.log``
     - LAMMPS equilibration MD log
     - text

++++++++++++++++++++
Solubility Parameter
++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``sp_result.json``
     - Solubility parameter results (SP\_total/SP\_vdw/SP\_ele/CED)
     - json
   * - Log
     - ``sp.log``
     - LAMMPS rerun log
     - text

++++++++++++++++++++++++++++
Glass Transition Temperature
++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``tg_result.json``
     - Glass transition temperature results (Tg / thermal expansion coefficient)
     - json
   * - Log
     - ``tg.log``
     - LAMMPS cooling MD log
     - text

++++++++++++++++++++
Thermal Conductivity
++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``tc_result.json``
     - Thermal conductivity results (κ / thermal diffusivity, etc.)
     - json
   * - Log
     - ``tc.log`` or ``nemd_TC-MP_*.log``
     - LAMMPS NEMD calculation log
     - text

+++++++++++++++++++++++++++++++++++++++
Young's Modulus (Mechanical Properties)
+++++++++++++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``elong_result.json``
     - Young's modulus and stress-strain calculation results
     - json
   * - Log
     - ``elong.log`` or ``eq<number>_deform_*.log``
     - LAMMPS deformation MD log
     - text

+++++++++++++++++++++++++++
Complex Dielectric Constant
+++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Main output
     - ``dielectric_result.json``
     - Complex permittivity results (ε'/ε''/tan δ)
     - json
   * - Log
     - ``dielectric.log`` or ``ef_*GHz_*EF_*.log``
     - LAMMPS electric-field MD log
     - text


#####
RSDFT
#####

++++++++++++++++
Single-Point SCF
++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``rsdft.in``
     - RSDFT input file (XCTYPE/NGRID/KGRID/ECUT, etc.)
     - text
   * - Main output
     - ``rsdft.json``
     - Main RSDFT calculation results (scalar values such as total energy breakdown, efermi, egap, and spin)
     - json
   * - Auxiliary output
     - ``cif_*.dat``
     - Intermediate files for symmetry analysis and CIF generation (atomic basis / symmetry operations / symmetry description)
     - text
   * - Auxiliary output
     - ``eigenvalues.json``
     - Eigenvalues (band energies) for each k-point and spin
     - json
   * - Auxiliary output
     - ``scfconv.csv``
     - SCF convergence history (CSV)
     - csv
   * - Auxiliary output
     - ``vrho.dat1``
     - Charge density (binary)
     - binary
   * - Log
     - ``QuloudJob.err``
     - RSDFT standard error output
     - text
   * - Log
     - ``QuloudJob.out``
     - RSDFT standard output (SCF convergence history, etc.)
     - text

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``rsdft.in``
     - RSDFT input file (XCTYPE/NGRID/KGRID/ECUT, etc.)
     - text
   * - Main output
     - ``rsdft.json``
     - Main RSDFT calculation results (scalar values such as total energy breakdown, efermi, egap, and spin)
     - json
   * - Auxiliary output
     - ``cif_*.dat``
     - Intermediate files for symmetry analysis and CIF generation (atomic basis / symmetry operations / symmetry description)
     - text
   * - Auxiliary output
     - ``eigenvalues.json``
     - Eigenvalues (band energies) for each k-point and spin
     - json
   * - Auxiliary output
     - ``linmin_ef.dat``
     - Internal state of the line search and Fermi energy search (binary)
     - binary
   * - Auxiliary output
     - ``optconv.csv``
     - Convergence history of atomic position optimization (maximum force at each iteration)
     - csv
   * - Auxiliary output
     - ``scfconv.csv``
     - SCF convergence history (CSV)
     - csv
   * - Auxiliary output
     - ``vrho.dat1``
     - Charge density (binary)
     - binary
   * - Auxiliary output
     - ``wopt.dat``
     - Internal state of atomic position optimization (binary, for restart)
     - binary
   * - Log
     - ``QuloudJob.err``
     - RSDFT standard error output
     - text
   * - Log
     - ``QuloudJob.out``
     - RSDFT standard output (SCF convergence history, etc.)
     - text

++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``rsdft.in``
     - RSDFT input file (XCTYPE/NGRID/KGRID/ECUT, etc.)
     - text
   * - Main output
     - ``rsdft.json``
     - Main RSDFT calculation results (scalar values such as total energy breakdown, efermi, egap, and spin)
     - json
   * - Auxiliary output
     - ``cif_*.dat``
     - Intermediate files for symmetry analysis and CIF generation (atomic basis / symmetry operations / symmetry description)
     - text
   * - Auxiliary output
     - ``eigenvalues.json``
     - Eigenvalues (band energies) for each k-point and spin
     - json
   * - Auxiliary output
     - ``linmin_ef.dat``
     - Internal state of the line search and Fermi energy search (binary)
     - binary
   * - Auxiliary output
     - ``optconv.csv``
     - Convergence history of atomic position optimization (maximum force at each iteration)
     - csv
   * - Auxiliary output
     - ``optlat.restart``
     - State of the lattice search (scale and energy at each search point)
     - text
   * - Auxiliary output
     - ``rsdft.json_min``
     - Calculation results at the minimum-energy point (same format as rsdft.json)
     - json
   * - Auxiliary output
     - ``scfconv.csv``
     - SCF convergence history (CSV)
     - csv
   * - Auxiliary output
     - ``ve.dat``
     - Volume-energy curve (one row = volume / total energy / a1 / a2 / a3 / Ecut / Ngrid×3 / number of atoms)
     - text
   * - Auxiliary output
     - ``vrho.dat1``
     - Charge density (binary)
     - binary
   * - Auxiliary output
     - ``wopt.dat``
     - Internal state of atomic position optimization (binary, for restart)
     - binary
   * - Log
     - ``QuloudJob.err``
     - RSDFT standard error output
     - text
   * - Log
     - ``QuloudJob.out``
     - RSDFT standard output (SCF convergence history, etc.)
     - text

+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``rsdft.in``
     - RSDFT input file (XCTYPE/NGRID/KGRID/ECUT, etc.)
     - text
   * - Main output
     - ``band.json``
     - Band structure data (output directly by rsdft.x; no conversion script needed)
     - json
   * - Main output
     - ``rsdft.json``
     - Main RSDFT calculation results (scalar values such as total energy breakdown, efermi, egap, and spin)
     - json
   * - Auxiliary output
     - ``cif_*.dat``
     - Intermediate files for symmetry analysis and CIF generation (atomic basis / symmetry operations / symmetry description)
     - text
   * - Auxiliary output
     - ``eigenvalues.json``
     - Eigenvalues (band energies) for each k-point and spin
     - json
   * - Auxiliary output
     - ``scfconv.csv``
     - SCF convergence history (CSV)
     - csv
   * - Auxiliary output
     - ``vrho.dat1``
     - Charge density (binary)
     - binary
   * - Log
     - ``QuloudJob.err``
     - RSDFT standard error output
     - text
   * - Log
     - ``QuloudJob.out``
     - RSDFT standard output (SCF convergence history, etc.)
     - text

+++++++++++++++++
Density of States
+++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``rsdft.in``
     - RSDFT input file (XCTYPE/NGRID/KGRID/ECUT, etc.)
     - text
   * - Main output
     - ``dos.json``
     - Density of states data (output directly by rsdft.x)
     - json
   * - Main output
     - ``rsdft.json``
     - Main RSDFT calculation results (scalar values such as total energy breakdown, efermi, egap, and spin)
     - json
   * - Auxiliary output
     - ``cif_*.dat``
     - Intermediate files for symmetry analysis and CIF generation (atomic basis / symmetry operations / symmetry description)
     - text
   * - Auxiliary output
     - ``eigenvalues.json``
     - Eigenvalues (band energies) for each k-point and spin
     - json
   * - Auxiliary output
     - ``scfconv.csv``
     - SCF convergence history (CSV)
     - csv
   * - Auxiliary output
     - ``vrho.dat1``
     - Charge density (binary)
     - binary
   * - Log
     - ``QuloudJob.err``
     - RSDFT standard error output
     - text
   * - Log
     - ``QuloudJob.out``
     - RSDFT standard output (SCF convergence history, etc.)
     - text

++++++++++++++++++
Molecular Dynamics
++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``rsdft.in``
     - RSDFT input file (XCTYPE/NGRID/KGRID/ECUT, etc.)
     - text
   * - Main output
     - ``rsdft.json``
     - Main RSDFT calculation results (scalar values such as total energy breakdown, efermi, egap, and spin)
     - json
   * - Auxiliary output
     - ``cif_*.dat``
     - Intermediate files for symmetry analysis and CIF generation (atomic basis / symmetry operations / symmetry description)
     - text
   * - Auxiliary output
     - ``eigenvalues.json``
     - Eigenvalues (band energies) for each k-point and spin
     - json
   * - Auxiliary output
     - ``etot.json``
     - MD time series (total energy Etot / DFT energy Edft)
     - json
   * - Auxiliary output
     - ``fke.json``
     - MD time series (fictitious kinetic energy FKE)
     - json
   * - Auxiliary output
     - ``scfconv.csv``
     - SCF convergence history (CSV)
     - csv
   * - Auxiliary output
     - ``temp.json``
     - MD time series (ion temperature, Temperature)
     - json
   * - Auxiliary output
     - ``vrho.dat1``
     - Charge density (binary)
     - binary
   * - Trajectory
     - ``TRAJECTORY.cif``
     - MD trajectory (multi-frame CIF delimited by #RS-CPMD\_STEP->)
     - text
   * - Log
     - ``QuloudJob.err``
     - RSDFT standard error output
     - text
   * - Log
     - ``QuloudJob.out``
     - RSDFT standard output (SCF convergence history, etc.)
     - text


######
SPRKKR
######

++++++++++++++++
Single-Point SCF
++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.pot``
     - SPR-KKR potential file
     - text
   * - Input
     - ``QuloudJob_SCF.inp``
     - SPR-KKR SCF input file
     - text
   * - Input
     - ``QuloudJob_lattice_orientation.json``
     - Determination result after aligning the .pot lattice to the standard orientation (space group and rotation matrix)
     - json
   * - Input
     - ``occupation.dat``
     - Site occupancies (derived from kkr\_occupancy)
     - text
   * - Main output
     - ``QuloudJob_SCF.log``
     - SCF iteration table (written by kkrscfMPI itself; primary source for result extraction)
     - text
   * - Auxiliary output
     - ``QuloudJob.pot_new``
     - Converged potential (input for the exchange coupling parameter calculation)
     - text
   * - Auxiliary output
     - ``QuloudJob_SCF*.dos``
     - Density of states at the start of the SCF
     - text
   * - Structure
     - ``rsdft.atom``
     - Atomic structure file
     - text
   * - Log
     - ``buildbot.log``
     - Build bot log
     - text
   * - Log
     - ``sprkkr_scf.exec.log``
     - Standard output of kkrscfMPI
     - text

++++++++++++++++++++++++++++
Exchange Coupling Parameters
++++++++++++++++++++++++++++

.. list-table::
   :header-rows: 1
   :widths: 14 34 38 14

   * - Role
     - File
     - Contents
     - Format
   * - Input
     - ``QuloudJob.pot``
     - SPR-KKR potential file
     - text
   * - Input
     - ``QuloudJob_JXC.inp``
     - SPR-KKR JXC input file
     - text
   * - Input
     - ``QuloudJob_JXC_kmesh.json``
     - Record of the NKTAB conversion for all-site output (NOSYM)
     - json
   * - Main output
     - ``QuloudJob_JXC_J_ij.dat``
     - Exchange coupling parameter J\_ij data file
     - text
   * - Main output
     - ``QuloudJob_JXC_XCPLTEN_Jij.dat``
     - Bond table of exchange coupling tensors (J\_xx, J\_yy, J\_xy, J\_yx) (MODE FREL)
     - text
   * - Auxiliary output
     - ``QuloudJob_JXC_Jij_*.agr``
     - J\_ij graph file (the element name is included in the file name)
     - text
   * - Auxiliary output
     - ``QuloudJob_JXC_XCPLTEN_Dij.dat``
     - Bond table of DMI vectors (D\_x, D\_y, D\_z) (MODE FREL)
     - text
   * - Structure
     - ``rsdft.atom``
     - Atomic structure file
     - text
   * - Log
     - ``buildbot.log``
     - Build bot log
     - text
   * - Log
     - ``sprkkr_jxc.exec.log``
     - Standard output of kkrgenMPI (source for extracting the Curie temperature)
     - text

