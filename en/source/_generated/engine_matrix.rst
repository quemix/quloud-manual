.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. マスタ取得日時（dump 実行）: 2026-12-01T23:10:23Z
.. マスタ同期日時: 2026-12-01T08:51:04Z
.. 再生成: make dump && make generate

.. list-table::
   :header-rows: 1
   :widths: 22 14 28 20 16

   * - Engine
     - Engine code
     - Capability
     - Capability code
     - Category
   * - ASE-MD
     - ``asemd``
     - Lattice Optimization
     - ``lattice_opt``
     - Machine-Learning MD
   * - ASE-MD
     - ``asemd``
     - Geometry Optimization
     - ``geometry_opt``
     - Machine-Learning MD
   * - ASE-MD
     - ``asemd``
     - Machine-Learning Potential MD
     - ``ml_md``
     - Machine-Learning MD
   * - ASE-MD
     - ``asemd``
     - NEB (Nudged Elastic Band)
     - ``neb``
     - Machine-Learning MD
   * - FLARE
     - ``flare``
     - Machine-Learning Potential MD
     - ``ml_md``
     - Machine-Learning MD
   * - GROMACS
     - ``gromacs``
     - Geometry Optimization
     - ``geometry_opt``
     - Classical MD / Molecular Mechanics
   * - GROMACS
     - ``gromacs``
     - Classical MD
     - ``classical_md``
     - Classical MD / Molecular Mechanics
   * - HybMD
     - ``hybmd``
     - Machine-Learning Potential MD
     - ``ml_md``
     - FP/ML Hybrid MD
   * - HybMD
     - ``hybmd``
     - Single-Point SCF
     - ``scf``
     - FP/ML Hybrid MD
   * - LAMMPS
     - ``lammps``
     - Geometry Optimization
     - ``geometry_opt``
     - Classical MD
   * - LAMMPS
     - ``lammps``
     - Classical MD
     - ``classical_md``
     - Classical MD
   * - Quloud-Mag
     - ``mag``
     - Magnetic Monte Carlo
     - ``monte_carlo_mag``
     - Magnetic Simulation
   * - Quloud-Mag
     - ``mag``
     - LLG Dynamics
     - ``llg_dynamics``
     - Magnetic Simulation
   * - OpenMX
     - ``openmx``
     - Single-Point SCF
     - ``scf``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - Geometry Optimization
     - ``geometry_opt``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - Lattice Optimization
     - ``lattice_opt``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - Electronic Band Structure
     - ``band_structure``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - Effective Mass
     - ``effective_mass``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - Density of States
     - ``dos``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - Molecular Dynamics
     - ``molecular_dynamics``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - NEB (Nudged Elastic Band)
     - ``neb``
     - First-Principles Calc.
   * - OpenMX
     - ``openmx``
     - Exchange Coupling Parameters
     - ``exchange_coupling``
     - First-Principles Calc.
   * - Psi4
     - ``psi4``
     - Single-Point SCF
     - ``scf``
     - Quantum Chemistry
   * - Psi4
     - ``psi4``
     - Geometry Optimization
     - ``geometry_opt``
     - Quantum Chemistry
   * - Psi4
     - ``psi4``
     - Molecular Vibration Analysis
     - ``frequency``
     - Quantum Chemistry
   * - Quantum ESPRESSO
     - ``qe``
     - Single-Point SCF
     - ``scf``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Geometry Optimization
     - ``geometry_opt``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Lattice Optimization
     - ``lattice_opt``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Electronic Band Structure
     - ``band_structure``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Effective Mass
     - ``effective_mass``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Electrostatic Potential
     - ``electrostatic_potential``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Density of States
     - ``dos``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Projected Density of States
     - ``projected_dos``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - NEB (Nudged Elastic Band)
     - ``neb``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Phonon
     - ``phonon``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - X-ray Absorption Spectrum (XSpectra)
     - ``xspectra``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - SCF for X-ray Absorption Spectrum
     - ``xas_scf``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Fixed-Potential Electronic Structure
     - ``nscf``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Fixed-Potential Electronic Structure (Band)
     - ``bands``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Force Constants (q2r)
     - ``q2r``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Phonon Band Dispersion (matdyn)
     - ``matdyn_disp``
     - First-Principles Calc.
   * - Quantum ESPRESSO
     - ``qe``
     - Phonon DOS (matdyn)
     - ``matdyn_dos``
     - First-Principles Calc.
   * - RadonPy
     - ``radonpy``
     - QM Geometry Optimization & RESP Charges
     - ``qm_resp``
     - Polymer Property Calculation
   * - RadonPy
     - ``radonpy``
     - Polymer Equilibration MD
     - ``polymer_equilibration``
     - Polymer Property Calculation
   * - RadonPy
     - ``radonpy``
     - Solubility Parameter
     - ``polymer_sp``
     - Polymer Property Calculation
   * - RadonPy
     - ``radonpy``
     - Glass Transition Temperature
     - ``polymer_tg``
     - Polymer Property Calculation
   * - RadonPy
     - ``radonpy``
     - Thermal Conductivity
     - ``polymer_tc``
     - Polymer Property Calculation
   * - RadonPy
     - ``radonpy``
     - Young's Modulus (Mechanical Properties)
     - ``polymer_elong``
     - Polymer Property Calculation
   * - RadonPy
     - ``radonpy``
     - Complex Dielectric Constant
     - ``polymer_dielectric``
     - Polymer Property Calculation
   * - RSDFT
     - ``rsdft``
     - Single-Point SCF
     - ``scf``
     - First-Principles Calc.
   * - RSDFT
     - ``rsdft``
     - Geometry Optimization
     - ``geometry_opt``
     - First-Principles Calc.
   * - RSDFT
     - ``rsdft``
     - Lattice Optimization
     - ``lattice_opt``
     - First-Principles Calc.
   * - RSDFT
     - ``rsdft``
     - Electronic Band Structure
     - ``band_structure``
     - First-Principles Calc.
   * - RSDFT
     - ``rsdft``
     - Density of States
     - ``dos``
     - First-Principles Calc.
   * - RSDFT
     - ``rsdft``
     - Molecular Dynamics
     - ``molecular_dynamics``
     - First-Principles Calc.
   * - SPRKKR
     - ``sprkkr``
     - Single-Point SCF
     - ``scf``
     - Magnetic Simulation
   * - SPRKKR
     - ``sprkkr``
     - Exchange Coupling Parameters
     - ``exchange_coupling``
     - Magnetic Simulation
