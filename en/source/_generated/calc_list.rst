.. これは tools/gen_master_tables.py が生成したファイルです。手で編集しないでください。
.. マスタ取得日時（dump 実行）: 2026-12-01T23:10:23Z
.. マスタ同期日時: 2026-12-01T08:51:04Z
.. 再生成: make dump && make generate

.. list-table::
   :header-rows: 1
   :widths: 20 24 16 40

   * - Software
     - Calculation
     - Capability code
     - Steps run
   * - Quantum ESPRESSO
     - Single-Point SCF
     - ``scf``
     - Single-Point SCF
   * - Quantum ESPRESSO
     - Geometry Optimization
     - ``geometry_opt``
     - Geometry Optimization
   * - Quantum ESPRESSO
     - Lattice Optimization
     - ``lattice_opt``
     - Lattice Optimization
   * - Quantum ESPRESSO
     - Fixed-Potential Electronic Structure
     - ``nscf``
     - Single-Point SCF → Fixed-Potential Electronic Structure
   * - Quantum ESPRESSO
     - Electronic Band Structure
     - ``band_structure``
     - Single-Point SCF → Fixed-Potential Electronic Structure (Band) → Electronic Band Structure
   * - Quantum ESPRESSO
     - NEB (Nudged Elastic Band)
     - ``neb``
     - NEB (Nudged Elastic Band)
   * - Quantum ESPRESSO
     - Density of States
     - ``dos``
     - Single-Point SCF → Fixed-Potential Electronic Structure → Density of States
   * - Quantum ESPRESSO
     - Projected Density of States
     - ``projected_dos``
     - Single-Point SCF → Fixed-Potential Electronic Structure → Projected Density of States
   * - Quantum ESPRESSO
     - Effective Mass
     - ``effective_mass``
     - Effective Mass
   * - Quantum ESPRESSO
     - Electrostatic Potential
     - ``electrostatic_potential``
     - Electrostatic Potential
   * - Quantum ESPRESSO
     - Phonon Band Dispersion (matdyn)
     - ``matdyn_disp``
     - Geometry Optimization → Phonon → Force Constants (q2r) → Phonon Band Dispersion (matdyn)
   * - Quantum ESPRESSO
     - Phonon DOS (matdyn)
     - ``matdyn_dos``
     - Geometry Optimization → Phonon → Force Constants (q2r) → Phonon DOS (matdyn)
   * - Quantum ESPRESSO
     - X-ray Absorption Spectrum (XSpectra)
     - ``xspectra``
     - SCF for X-ray Absorption Spectrum → X-ray Absorption Spectrum (XSpectra)
   * - OpenMX
     - Single-Point SCF
     - ``scf``
     - Single-Point SCF
   * - OpenMX
     - Geometry Optimization
     - ``geometry_opt``
     - Geometry Optimization
   * - OpenMX
     - Lattice Optimization
     - ``lattice_opt``
     - Lattice Optimization
   * - OpenMX
     - Electronic Band Structure
     - ``band_structure``
     - Electronic Band Structure
   * - OpenMX
     - Density of States
     - ``dos``
     - Density of States
   * - OpenMX
     - Effective Mass
     - ``effective_mass``
     - Effective Mass
   * - OpenMX
     - First-Principles MD
     - ``fp_md``
     - Molecular Dynamics
   * - OpenMX
     - NEB (Nudged Elastic Band)
     - ``neb``
     - NEB (Nudged Elastic Band)
   * - OpenMX
     - Exchange Coupling Parameters
     - ``exchange_coupling``
     - Single-Point SCF → Exchange Coupling Parameters
   * - RSDFT
     - Single-Point SCF
     - ``scf``
     - Single-Point SCF
   * - RSDFT
     - Geometry Optimization
     - ``geometry_opt``
     - Geometry Optimization
   * - RSDFT
     - Lattice Optimization
     - ``lattice_opt``
     - Lattice Optimization
   * - RSDFT
     - Electronic Band Structure
     - ``band_structure``
     - Electronic Band Structure
   * - RSDFT
     - Density of States
     - ``dos``
     - Density of States
   * - RSDFT
     - First-Principles MD
     - ``fp_md``
     - Molecular Dynamics
   * - ASE-MD
     - Geometry Optimization
     - ``geometry_opt``
     - Geometry Optimization
   * - ASE-MD
     - Lattice Optimization
     - ``lattice_opt``
     - Lattice Optimization
   * - ASE-MD
     - Machine-Learning Potential MD
     - ``ml_md``
     - Machine-Learning Potential MD
   * - ASE-MD
     - NEB (Nudged Elastic Band)
     - ``neb``
     - NEB (Nudged Elastic Band)
   * - LAMMPS
     - Classical MD
     - ``classical_md``
     - Classical MD
   * - LAMMPS
     - Geometry Optimization
     - ``geometry_opt``
     - Geometry Optimization
   * - FLARE + Quantum ESPRESSO
     - On-the-fly Machine-Learning Potential Generation
     - ``ml_ff``
     - Machine-Learning Potential MD → Single-Point SCF
   * - Quloud-Mag
     - LLG Dynamics
     - ``llg_dynamics``
     - LLG Dynamics
   * - Quloud-Mag
     - Magnetic Monte Carlo
     - ``monte_carlo_mag``
     - Magnetic Monte Carlo
   * - SPRKKR
     - Single-Point SCF
     - ``scf``
     - Single-Point SCF
   * - SPRKKR
     - Exchange Coupling Parameters
     - ``exchange_coupling``
     - Exchange Coupling Parameters
   * - GROMACS
     - Geometry Optimization
     - ``geometry_opt``
     - Geometry Optimization
   * - GROMACS
     - Classical MD
     - ``classical_md``
     - Classical MD
   * - HybMD
     - Machine-Learning Potential MD
     - ``ml_md``
     - Machine-Learning Potential MD → Single-Point SCF
   * - RadonPy
     - Polymer Density
     - ``polymer_density``
     - QM Geometry Optimization & RESP Charges → Polymer Equilibration MD
   * - RadonPy
     - Solubility Parameter
     - ``polymer_sp``
     - QM Geometry Optimization & RESP Charges → Polymer Equilibration MD → Solubility Parameter
   * - RadonPy
     - Glass Transition Temperature
     - ``polymer_tg``
     - QM Geometry Optimization & RESP Charges → Polymer Equilibration MD → Glass Transition Temperature
   * - RadonPy
     - Thermal Conductivity
     - ``polymer_tc``
     - QM Geometry Optimization & RESP Charges → Polymer Equilibration MD → Thermal Conductivity
   * - RadonPy
     - Young's Modulus (Mechanical Properties)
     - ``polymer_elong``
     - QM Geometry Optimization & RESP Charges → Polymer Equilibration MD → Young's Modulus (Mechanical Properties)
   * - RadonPy
     - Complex Dielectric Constant
     - ``polymer_dielectric``
     - QM Geometry Optimization & RESP Charges → Polymer Equilibration MD → Complex Dielectric Constant
   * - Psi4
     - Single-Point SCF
     - ``scf``
     - Single-Point SCF
   * - Psi4
     - Geometry Optimization
     - ``geometry_opt``
     - Geometry Optimization
   * - Psi4
     - Molecular Vibration Analysis
     - ``frequency``
     - Geometry Optimization → Molecular Vibration Analysis
