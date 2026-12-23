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

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Pretrained-model Provider
     - ``pretrained_model_provider``
     - Selection
     - -
     - ``7net``
     - required
     - SevenNet (``7net``) / fairchem (``fairchem``)
     - -
   * - Model Name
     - ``pretrained_model_name_7net``
     - Selection
     - -
     - ``7net-mf-ompa``
     - required
     - 7net-mf-ompa (``7net-mf-ompa``)
     - "Pretrained-model Provider" is "SevenNet"
   * - Model Name
     - ``pretrained_model_name_fairchem``
     - Selection
     - -
     - ``uma-s-1p1``
     - required
     - uma-s-1p1 (``uma-s-1p1``)
     - "Pretrained-model Provider" is "fairchem"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold
     - ``scf_convergence``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 1e-12
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number
     - eV/Å
     - ``0.05``
     - at least 1e-06
     - -
     - -
   * - Stress Convergence Threshold
     - ``opt_pressure_convergence``
     - Number
     - GPa
     - ``0.5``
     - at least 0.0001
     - -
     - -


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Pretrained-model Provider
     - ``pretrained_model_provider``
     - Selection
     - -
     - ``7net``
     - required
     - SevenNet (``7net``) / fairchem (``fairchem``)
     - -
   * - Model Name
     - ``pretrained_model_name_7net``
     - Selection
     - -
     - ``7net-mf-ompa``
     - required
     - 7net-mf-ompa (``7net-mf-ompa``)
     - "Pretrained-model Provider" is "SevenNet"
   * - Model Name
     - ``pretrained_model_name_fairchem``
     - Selection
     - -
     - ``uma-s-1p1``
     - required
     - uma-s-1p1 (``uma-s-1p1``)
     - "Pretrained-model Provider" is "fairchem"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold
     - ``scf_convergence``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 1e-12
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number
     - eV/Å
     - ``0.05``
     - at least 1e-06
     - -
     - -


+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Pretrained-model Provider
     - ``pretrained_model_provider``
     - Selection
     - -
     - ``7net``
     - required
     - SevenNet (``7net``) / fairchem (``fairchem``)
     - -
   * - Model Name
     - ``pretrained_model_name_7net``
     - Selection
     - -
     - ``7net-mf-ompa``
     - required
     - 7net-mf-ompa (``7net-mf-ompa``)
     - "Pretrained-model Provider" is "SevenNet"
   * - Model Name
     - ``pretrained_model_name_fairchem``
     - Selection
     - -
     - ``uma-s-1p1``
     - required
     - uma-s-1p1 (``uma-s-1p1``)
     - "Pretrained-model Provider" is "fairchem"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Timestep
     - ``timestep``
     - Number
     - fs
     - ``1.0``
     - 0.001 to 100.0, required
     - -
     - -
   * - Number of Steps
     - ``num_steps``
     - Integer
     - -
     - ``10000``
     - at least 1, required
     - -
     - -
   * - Temperature
     - ``temperature``
     - Number
     - K
     - ``300.0``
     - at least 0.0, required
     - -
     - -
   * - Ensemble
     - ``ensemble``
     - Selection
     - -
     - ``NVT``
     - required
     - NVE (microcanonical) (``NVE``) / NVT (canonical) (``NVT``) / NPT (isothermal-isobaric) (``NPT``)
     - -
   * - Pressure (NPT only)
     - ``pressure``
     - Number
     - GPa
     - ``0.0``
     - -
     - -
     - "Ensemble" is "NPT (isothermal-isobaric)"


+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Pretrained-model Provider
     - ``pretrained_model_provider``
     - Selection
     - -
     - ``7net``
     - required
     - SevenNet (``7net``) / fairchem (``fairchem``)
     - -
   * - Model Name
     - ``pretrained_model_name_7net``
     - Selection
     - -
     - ``7net-mf-ompa``
     - required
     - 7net-mf-ompa (``7net-mf-ompa``)
     - "Pretrained-model Provider" is "SevenNet"
   * - Model Name
     - ``pretrained_model_name_fairchem``
     - Selection
     - -
     - ``uma-s-1p1``
     - required
     - uma-s-1p1 (``uma-s-1p1``)
     - "Pretrained-model Provider" is "fairchem"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - NEB Images
     - ``num_images``
     - Integer
     - -
     - ``5``
     - 3 to 20, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold
     - ``scf_convergence``
     - Number (exponential notation)
     - Ry
     - ``1e-05``
     - at least 1e-12
     - -
     - -
   * - Climbing Image NEB
     - ``climb_image``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Spring Constant
     - ``spring_constant``
     - Number
     - eV/Å²
     - ``0.5``
     - at least 0.01
     - -
     - -



#####
FLARE
#####

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - OTF Mode
     - ``flare_otf_mode``
     - Selection
     - -
     - ``fresh``
     - required
     - Fresh (``fresh``) / Restart (``restart``)
     - -
   * - Gaussian Process Type
     - ``flare_gp``
     - Selection
     - -
     - ``SGP_Wrapper``
     - required
     - Sparse GP (SGP\_Wrapper) (``SGP_Wrapper``) / Full GP (GaussianProcess) (``GaussianProcess``)
     - -
   * - MD Engine
     - ``flare_otf_md_engine``
     - Selection
     - -
     - ``Langevin``
     - required
     - Langevin (``Langevin``) / NPT (``NPT``)
     - -
   * - Kernel
     - ``flare_kernel_name``
     - Selection
     - -
     - ``NormalizedDotProduct``
     - required
     - NormalizedDotProduct (``NormalizedDotProduct``) / SquaredExponential (``SquaredExponential``)
     - -
   * - Kernel sigma
     - ``flare_kernel_sigma``
     - Number
     - -
     - ``2.0``
     - at least 0.0, required
     - -
     - -
   * - Kernel power
     - ``flare_kernel_power``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - Temperature
     - ``flare_otf_temperature_K``
     - Number
     - K
     - ``800.0``
     - at least 0.0, required
     - -
     - -
   * - Descriptor
     - ``flare_descriptor_name``
     - Selection
     - -
     - ``B2``
     - required
     - B2 (ACE) (``B2``)
     - -
   * - Radial Basis Number (nmax)
     - ``flare_descriptor_nmax``
     - Integer
     - -
     - ``5``
     - at least 1, required
     - -
     - -
   * - Max Angular Momentum (lmax)
     - ``flare_descriptor_lmax``
     - Integer
     - -
     - ``3``
     - at least 0, required
     - -
     - -
   * - Cutoff Function
     - ``flare_descriptor_cutoff_function``
     - Selection
     - -
     - ``quadratic``
     - required
     - quadratic (``quadratic``) / cos (``cos``)
     - -
   * - Radial Basis Function
     - ``flare_descriptor_radial_basis``
     - Selection
     - -
     - ``chebyshev``
     - required
     - Chebyshev (``chebyshev``)
     - -
   * - Langevin Friction
     - ``flare_otf_friction``
     - Number
     - -
     - ``0.10180527006906766``
     - at least 0.0, required
     - -
     - "MD Engine" is "Langevin"
   * - NPT Temperature Damping Time
     - ``flare_otf_ttime``
     - Number
     - fs
     - ``2.0``
     - at least 0.0, required
     - -
     - "MD Engine" is "NPT"
   * - Energy Noise
     - ``flare_energy_noise``
     - Number (exponential notation)
     - -
     - ``0.01``
     - at least 0.0, required
     - -
     - -
   * - NPT Pressure Damping Factor
     - ``flare_otf_pfactor``
     - Number
     - -
     - ``100.0``
     - at least 0.0
     - -
     - "MD Engine" is "NPT"
   * - Forces Noise
     - ``flare_forces_noise``
     - Number (exponential notation)
     - -
     - ``0.05``
     - at least 0.0, required
     - -
     - -
   * - External Stress
     - ``flare_otf_externalstress``
     - Number
     - bar
     - ``0.0``
     - -
     - -
     - "MD Engine" is "NPT"
   * - Stress Noise
     - ``flare_stress_noise``
     - Number (exponential notation)
     - -
     - ``0.005``
     - at least 0.0, required
     - -
     - -
   * - Timestep
     - ``flare_otf_dt``
     - Number
     - ps
     - ``0.001``
     - at least 0.0001, required
     - -
     - -
   * - Cutoff Radius
     - ``flare_cutoff``
     - Number
     - Å
     - ``5.0``
     - at least 0.0, required
     - -
     - -
   * - Number of Steps
     - ``flare_otf_number_of_steps``
     - Integer
     - -
     - ``2000``
     - at least 1, required
     - -
     - -
   * - Variance Type
     - ``flare_variance_type``
     - Selection
     - -
     - ``local``
     - required
     - local (``local``) / DTC (``DTC``) / SOR (``SOR``)
     - -
   * - Hyperparameter Optimization Iterations
     - ``flare_max_iterations``
     - Integer
     - -
     - ``20``
     - at least 0, required
     - -
     - -
   * - Use LAMMPS Mapping
     - ``flare_use_mapping``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Initial Velocity (Temperature K)
     - ``flare_otf_initial_velocity``
     - Number
     - K
     - ``800.0``
     - at least 0.0, required
     - -
     - -
   * - Uncertainty Tolerance Factor
     - ``flare_otf_std_tolerance_factor``
     - Number
     - -
     - ``-0.04``
     - required
     - -
     - -
   * - Max Atoms Added per DFT Call (-1: unlimited)
     - ``flare_otf_max_atoms_added``
     - Integer
     - -
     - ``-1``
     - required
     - -
     - -
   * - Train Hyps Start (DFT Call No.)
     - ``flare_otf_train_hyps_start``
     - Integer
     - -
     - ``10``
     - at least 0, required
     - -
     - -
   * - Train Hyps End (DFT Call No., inf for unlimited)
     - ``flare_otf_train_hyps_end``
     - Text
     - -
     - ``inf``
     - -
     - -
     - -
   * - Write Model Verbosity
     - ``flare_otf_write_model``
     - Selection
     - -
     - ``4``
     - required
     - 0 (no write) (``0``) / 1 (at end) (``1``) / 2 (after hyp opt) (``2``) / 3 (after DFT call) (``3``) / 4 (with checkpoint) (``4``)
     - -
   * - Atom Update Style
     - ``flare_otf_update_style``
     - Selection
     - -
     - ``threshold``
     - required
     - threshold (add above threshold) (``threshold``) / add\_n (add max N atoms) (``add_n``)
     - -
   * - Atom Update Threshold
     - ``flare_otf_update_threshold``
     - Number
     - -
     - ``0.02``
     - at least 0.0, required
     - -
     - -
   * - Train on Forces Only
     - ``flare_otf_force_only``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -



#######
GROMACS
#######

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Periodic Boundary Conditions
     - ``pbc``
     - Selection
     - -
     - ``xyz``
     - required
     - xyz (all directions) (``xyz``)
     - -
   * - Water model
     - ``water_model``
     - Selection
     - -
     - ``tip3p``
     - -
     - TIP3P (``tip3p``) / SPC/E (``spce``) / SPC (``spc``) / TIP4P-Ew (``tip4pew``) / OPC (``opc``) / OPC3 (``opc3``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``1000``
     - 1 to 2000, required
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number
     - kJ/mol/nm
     - ``100.0``
     - at least 0.001, required
     - -
     - -
   * - Initial Step Size
     - ``gromacs_emstep``
     - Number
     - nm
     - ``0.01``
     - at least 0.0001
     - -
     - -
   * - Net Charge per Species
     - ``gromacs_species_charges``
     - Table (molecular formula and net charge)
     - -
     - -
     - -
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Integrator (Minimization Algorithm)
     - ``gromacs_integrator``
     - Selection
     - -
     - ``steep``
     - required
     - Steepest Descent (``steep``) / Conjugate Gradient (``cg``) / L-BFGS (``l-bfgs``)
     - -


++++++++++++
Classical MD
++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Periodic Boundary Conditions
     - ``pbc``
     - Selection
     - -
     - ``xyz``
     - required
     - xyz (all directions) (``xyz``)
     - -
   * - Water model
     - ``water_model``
     - Selection
     - -
     - ``tip3p``
     - -
     - TIP3P (``tip3p``) / SPC/E (``spce``) / SPC (``spc``) / TIP4P-Ew (``tip4pew``) / OPC (``opc``) / OPC3 (``opc3``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Timestep
     - ``timestep``
     - Number
     - fs
     - ``1.0``
     - 0.001 to 100.0, required
     - -
     - -
   * - Number of Steps
     - ``num_steps``
     - Integer
     - -
     - ``10000``
     - at least 1, required
     - -
     - -
   * - Temperature
     - ``temperature``
     - Number
     - K
     - ``300.0``
     - at least 0.0, required
     - -
     - -
   * - Ensemble
     - ``ensemble``
     - Selection
     - -
     - ``NVT``
     - required
     - NVE (microcanonical) (``NVE``) / NVT (canonical) (``NVT``) / NPT (isothermal-isobaric) (``NPT``)
     - -
   * - Pressure (NPT only)
     - ``pressure``
     - Number
     - GPa
     - ``0.0``
     - -
     - -
     - "Ensemble" is "NPT (isothermal-isobaric)"
   * - Net Charge per Species
     - ``gromacs_species_charges``
     - Table (molecular formula and net charge)
     - -
     - -
     - -
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Temperature Coupling Algorithm
     - ``thermostat``
     - Selection
     - -
     - ``V-rescale``
     - required
     - V-rescale (recommended) (``V-rescale``) / Nosé-Hoover (``Nose-Hoover``)
     - -
   * - Temperature Coupling Time Constant
     - ``gromacs_tau_t``
     - Number
     - ps
     - ``1.0``
     - at least 0.001, required
     - -
     - -
   * - Output Frequency
     - ``gromacs_output_freq``
     - Integer
     - steps
     - ``100``
     - 1 to 2147483647, required
     - -
     - -
   * - Energy Output Frequency (blank: same as Output Frequency)
     - ``gromacs_energy_freq``
     - Integer
     - steps
     - -
     - 1 to 2147483647
     - -
     - -
   * - Velocity Output Frequency (blank: not saved)
     - ``gromacs_velocity_freq``
     - Integer
     - steps
     - -
     - 1 to 2147483647
     - -
     - -
   * - Random Seed (blank: random each run)
     - ``gromacs_random_seed``
     - Integer
     - -
     - -
     - 0 to 2147483647
     - -
     - -



#####
HybMD
#####

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Timestep
     - ``timestep``
     - Number
     - fs
     - ``0.5``
     - 0.001 to 100.0, required
     - -
     - -
   * - Number of Steps
     - ``num_steps``
     - Integer
     - -
     - ``100``
     - at least 1, required
     - -
     - -
   * - Temperature
     - ``temperature``
     - Number
     - K
     - ``300.0``
     - at least 0.0, required
     - -
     - -
   * - MD Integrator
     - ``hybmd_dynamics_func``
     - Selection
     - -
     - ``Langevin``
     - required
     - Langevin (``Langevin``) / Nose-Hoover Chain (``NHC``)
     - -
   * - External Electric Field X
     - ``hybmd_efield_x``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - External Electric Field Y
     - ``hybmd_efield_y``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - External Electric Field Z
     - ``hybmd_efield_z``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - OFDFT/Bader Update Interval
     - ``hybmd_of_interval``
     - Integer
     - -
     - ``10``
     - at least 1, required
     - -
     - -
   * - Machine-Learning Potential
     - ``hybmd_mlip_potential``
     - Selection
     - -
     - ``chgnet``
     - required
     - CHGNet (``chgnet``) / Orb-v3 (``orbv3``)
     - -
   * - MLIP Device
     - ``hybmd_mlip_device``
     - Selection
     - -
     - ``cpu``
     - required
     - CPU (``cpu``)
     - -
   * - Initialization Mode
     - ``hybmd_init_mode``
     - Selection
     - -
     - ``scratch``
     - required
     - Start from Structure (``scratch``) / Continue from Trajectory (``continue``)
     - -
   * - Initial Structure Format
     - ``hybmd_structure_format``
     - Selection
     - -
     - ``cif``
     - -
     - CIF (``cif``) / Extended XYZ (``extxyz``) / VASP (``vasp``)
     - "Initialization Mode" is "Start from Structure"
   * - Restart Trajectory
     - ``hybmd_restart_file``
     - File
     - -
     - -
     - -
     - -
     - "Initialization Mode" is "Continue from Trajectory"
   * - Langevin Friction
     - ``hybmd_friction``
     - Number
     - -
     - ``0.1``
     - at least 0.0
     - -
     - "MD Integrator" is "Langevin"
   * - NHC Damping Time
     - ``hybmd_tdamp``
     - Number
     - fs
     - ``50.0``
     - at least 0.0
     - -
     - "MD Integrator" is "Nose-Hoover Chain"
   * - Trajectory Output Interval
     - ``hybmd_traj_interval``
     - Integer
     - -
     - ``1``
     - at least 1
     - -
     - -
   * - Bader Method for Electric-Field Force
     - ``hybmd_bader_force``
     - Selection
     - -
     - ``pybader``
     - required
     - pybader (``pybader``)
     - -
   * - Random Seed
     - ``hybmd_seed``
     - Integer
     - -
     - ``111``
     - at least 0
     - -
     - -
   * - Trajectory Output Filename
     - ``hybmd_traj_file``
     - Text
     - -
     - ``md.traj``
     - required
     - -
     - -
   * - MD Log Filename
     - ``hybmd_log_file``
     - Text
     - -
     - ``md.log``
     - required
     - -
     - -
   * - Bader Charge Log Filename
     - ``hybmd_bader_log_file``
     - Text
     - -
     - ``bader.log``
     - required
     - -
     - -
   * - Stop File Name
     - ``hybmd_stopfile_name``
     - Text
     - -
     - ``hybmd_stopfile``
     - -
     - -
     - -


++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LDA (``LDA``) / GGA-PBE (``GGA-PBE``) / GGA-PBEsol (``GGA-PBEsol``)
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - OFDFT Grid Cutoff Energy
     - ``ecut_wfc``
     - Number
     - eV
     - ``800.0``
     - at least 0.0, required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - OFDFT Task
     - ``hybmd_job_task``
     - Selection
     - -
     - ``Optdensity``
     - required
     - Optimize Density (``Optdensity``) / Calculation (``Calculation``)
     - -
   * - Max Density-Optimization Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``1000``
     - at least 1, required
     - -
     - -
   * - Density-Optimization Convergence Threshold
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Hartree
     - ``1e-08``
     - at least 0.0, required
     - -
     - -
   * - Kinetic Energy Density Functional
     - ``hybmd_kedf``
     - Selection
     - -
     - ``GGA``
     - required
     - TF (``TF``) / vW (``vW``) / GGA (``GGA``) / WT (``WT``) / MGP (``MGP``)
     - -
   * - KEDF Kernel
     - ``hybmd_kedf_kernel``
     - Selection
     - -
     - ``LKT``
     - -
     - LKT (``LKT``)
     - "Kinetic Energy Density Functional" is "GGA"
   * - Initial Electron Density
     - ``hybmd_density_initialization``
     - Selection
     - -
     - ``atomic``
     - required
     - Atomic Density Superposition (``atomic``) / Homogeneous Electron Gas (``heg``) / Read Density File (``read``)
     - -
   * - Initial Density File
     - ``hybmd_density_file``
     - File
     - -
     - -
     - -
     - -
     - "Initial Electron Density" is "Read Density File"
   * - Density Optimization Method
     - ``hybmd_opt_method``
     - Selection
     - -
     - ``CG-HS``
     - required
     - CG-HS (``CG-HS``) / CG-DY (``CG-DY``) / CG-FR (``CG-FR``) / LBFGS (``LBFGS``)
     - -
   * - Max Line-Search Steps
     - ``hybmd_opt_maxls``
     - Integer
     - -
     - ``200``
     - at least 1
     - -
     - -
   * - Max Function Evaluations
     - ``hybmd_opt_maxfun``
     - Integer
     - -
     - ``50``
     - at least 1
     - -
     - -
   * - Line-Search Coefficient c1
     - ``hybmd_opt_c1``
     - Number (exponential notation)
     - -
     - ``0.0001``
     - at least 0.0
     - -
     - -
   * - Line-Search Coefficient c2
     - ``hybmd_opt_c2``
     - Number
     - -
     - ``0.8``
     - at least 0.0
     - -
     - -
   * - Initial Step Size
     - ``hybmd_opt_h0``
     - Number
     - -
     - ``0.025``
     - at least 0.0
     - -
     - -
   * - PME Linear Interpolation
     - ``hybmd_math_linearie``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Number of Multi-Step Optimizations
     - ``hybmd_math_multistep``
     - Integer
     - -
     - ``1``
     - at least 1
     - -
     - -
   * - Reuse Density (MATH.reuse)
     - ``hybmd_math_reuse``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Initial Magnetic Moment
     - ``hybmd_density_magmom``
     - Number
     - -
     - ``0.0``
     - -
     - -
     - "Spin" is "Collinear magnetic"
   * - Density Output Filename
     - ``hybmd_density_output``
     - Text
     - -
     - -
     - -
     - -
     - -
   * - Write Bader Analysis
     - ``hybmd_output_write_bader``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Bader Voxel Offset
     - ``hybmd_output_voxeloff``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Valence Bader Charge
     - ``hybmd_bader_charge_val``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Core-Density Bader Charge
     - ``hybmd_bader_charge_core``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Reference-Density Bader Charge
     - ``hybmd_bader_charge_ref``
     - Enabled / Disabled
     - -
     - Enabled
     - -
     - -
     - -
   * - Pseudopotential Files (element = filename)
     - ``hybmd_pp_files``
     - Text (multiple lines)
     - -
     - -
     - required
     - -
     - -
   * - Core Widths (element = value)
     - ``hybmd_core_widths``
     - Text (multiple lines)
     - -
     - -
     - -
     - -
     - -



######
LAMMPS
######

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Interatomic Potential
     - ``lammps_iap``
     - Selection
     - -
     - ``chgnet``
     - required
     - CHGNet (Machine-Learning Potential) (``chgnet``) / SevenNet (Machine-Learning Potential) (``sevennet``) / FairChem UMA (Machine-Learning Potential) (``fairchem``) / File Upload (``file``) / FLARE (Self-Made Machine-Learning Potential) (``flare``)
     - -
   * - SevenNet Model Name
     - ``lammps_sevennet_model``
     - Text
     - -
     - ``7net-mf-ompa``
     - required
     - -
     - "Interatomic Potential" is "SevenNet (Machine-Learning Potential)"
   * - FLARE Job (Source of the Potential)
     - ``parent_flare_job_qid``
     - Job selection
     - -
     - -
     - required
     - -
     - "Interatomic Potential" is "FLARE (Self-Made Machine-Learning Potential)"
   * - Interatomic Potential File
     - ``lammps_iap_file``
     - File
     - -
     - -
     - required
     - -
     - "Interatomic Potential" is "File Upload"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Boundary Condition (a-axis)
     - ``lammps_boundary_a``
     - Selection
     - -
     - ``p``
     - required
     - Periodic (``p``) / Fixed (``f``)
     - -
   * - Boundary Condition (b-axis)
     - ``lammps_boundary_b``
     - Selection
     - -
     - ``p``
     - required
     - Periodic (``p``) / Fixed (``f``)
     - -
   * - Boundary Condition (c-axis)
     - ``lammps_boundary_c``
     - Selection
     - -
     - ``p``
     - required
     - Periodic (``p``) / Fixed (``f``)
     - -
   * - Supercell Replicate (a-axis)
     - ``lammps_replicate_n1``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - -
   * - Supercell Replicate (b-axis)
     - ``lammps_replicate_n2``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - -
   * - Supercell Replicate (c-axis)
     - ``lammps_replicate_n3``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - -
   * - Energy Convergence Tolerance (etol)
     - ``lammps_etol``
     - Number (exponential notation)
     - -
     - ``0``
     - 0 to 1000.0, required
     - -
     - -
   * - Force Convergence Tolerance (ftol)
     - ``lammps_ftol``
     - Number (exponential notation)
     - eV/Å
     - ``1.0e-7``
     - 1e-18 to 1000.0, required
     - -
     - -
   * - Max Iterations (maxiter)
     - ``lammps_maxiter``
     - Integer
     - -
     - ``1000``
     - at least 0, required
     - -
     - -
   * - Max Energy Evaluations (maxeval)
     - ``lammps_maxeval``
     - Integer
     - -
     - ``10000``
     - at least 0, required
     - -
     - -
   * - Box Optimization (box/relax)
     - ``lammps_box_opt``
     - Enabled / Disabled
     - -
     - Enabled
     - required
     - -
     - -
   * - Pressure Anisotropy
     - ``lammps_aniso``
     - Selection
     - -
     - ``aniso``
     - required
     - Anisotropic (aniso) (``aniso``) / Isotropic (iso) (``iso``) / Triclinic (tri) (``tri``)
     - "Box Optimization (box/relax)" is "Enabled"
   * - thermo\_style
     - ``lammps_thermo_style``
     - Text
     - -
     - ``custom step etotal temp density vol press enthalpy``
     - required
     - -
     - -
   * - thermo Output Interval
     - ``lammps_thermo``
     - Integer
     - -
     - ``10``
     - at least 1, required
     - -
     - -
   * - dump Command
     - ``lammps_dump``
     - Text
     - -
     - ``1 all atom 5 QuloudJob.lammpstrj``
     - required
     - -
     - -


++++++++++++
Classical MD
++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Interatomic Potential
     - ``lammps_iap``
     - Selection
     - -
     - ``chgnet``
     - required
     - CHGNet (Machine-Learning Potential) (``chgnet``) / SevenNet (Machine-Learning Potential) (``sevennet``) / FairChem UMA (Machine-Learning Potential) (``fairchem``) / File Upload (``file``) / FLARE (Self-Made Machine-Learning Potential) (``flare``)
     - -
   * - SevenNet Model Name
     - ``lammps_sevennet_model``
     - Text
     - -
     - ``7net-mf-ompa``
     - required
     - -
     - "Interatomic Potential" is "SevenNet (Machine-Learning Potential)"
   * - FLARE Job (Source of the Potential)
     - ``parent_flare_job_qid``
     - Job selection
     - -
     - -
     - required
     - -
     - "Interatomic Potential" is "FLARE (Self-Made Machine-Learning Potential)"
   * - Interatomic Potential File
     - ``lammps_iap_file``
     - File
     - -
     - -
     - required
     - -
     - "Interatomic Potential" is "File Upload"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Boundary Condition (a-axis)
     - ``lammps_boundary_a``
     - Selection
     - -
     - ``p``
     - required
     - Periodic (``p``) / Fixed (``f``)
     - -
   * - Boundary Condition (b-axis)
     - ``lammps_boundary_b``
     - Selection
     - -
     - ``p``
     - required
     - Periodic (``p``) / Fixed (``f``)
     - -
   * - Boundary Condition (c-axis)
     - ``lammps_boundary_c``
     - Selection
     - -
     - ``p``
     - required
     - Periodic (``p``) / Fixed (``f``)
     - -
   * - Supercell Replicate (a-axis)
     - ``lammps_replicate_n1``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - -
   * - Supercell Replicate (b-axis)
     - ``lammps_replicate_n2``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - -
   * - Supercell Replicate (c-axis)
     - ``lammps_replicate_n3``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - -
   * - Timestep
     - ``timestep``
     - Number
     - ps
     - ``0.001``
     - 0.0001 to 1000.0, required
     - -
     - -
   * - Number of Steps
     - ``num_steps``
     - Integer
     - -
     - ``10000``
     - at least 1, required
     - -
     - "Ensemble" is "NVE (microcanonical)"
   * - Temperature
     - ``temperature``
     - Number
     - K
     - ``300.0``
     - at least 0.0, required
     - -
     - "Ensemble" is "NVE (microcanonical)"
   * - Ensemble
     - ``lammps_ensemble``
     - Selection
     - -
     - ``nvt``
     - required
     - NVE (microcanonical) (``nve``) / NVT (canonical) (``nvt``) / NPT (isothermal-isobaric) (``npt``)
     - -
   * - Temperature Schedule
     - ``lammps_temperature_schedule``
     - Table (temperature schedule)
     - -
     - ``[{"temp": 300.0, "pres": 0.0, "steps": 10000}]``
     - required
     - -
     - "Ensemble" is one of "NVT (canonical)", "NPT (isothermal-isobaric)"
   * - Pressure Anisotropy
     - ``lammps_aniso``
     - Selection
     - -
     - ``aniso``
     - required
     - Anisotropic (aniso) (``aniso``) / Isotropic (iso) (``iso``) / Triclinic (tri) (``tri``)
     - "Ensemble" is "NPT (isothermal-isobaric)"
   * - Additional Quantity (compute)
     - ``lammps_compute``
     - Selection
     - -
     - ``none``
     - required
     - Not calculated (``none``) / Radial Distribution Function (rdf) (``rdf``) / Mean-Squared Displacement (msd) (``msd``)
     - -
   * - Pairs to compute rdf (blank = all pairs, e.g. Si-O, Si-Si)
     - ``lammps_compute_rdf_pairs``
     - Text
     - -
     - -
     - -
     - -
     - "Additional Quantity (compute)" is "Radial Distribution Function (rdf)"
   * - Elements to compute msd (blank = all elements, e.g. Si, O)
     - ``lammps_compute_msd_elements``
     - Text
     - -
     - -
     - -
     - -
     - "Additional Quantity (compute)" is "Mean-Squared Displacement (msd)"
   * - thermo\_style
     - ``lammps_thermo_style``
     - Text
     - -
     - ``custom step etotal temp density vol press enthalpy``
     - required
     - -
     - -
   * - thermo Output Interval
     - ``lammps_thermo``
     - Integer
     - -
     - ``10``
     - at least 1, required
     - -
     - -
   * - dump Command
     - ``lammps_dump``
     - Text
     - -
     - ``1 all atom 50 QuloudJob.lammpstrj``
     - required
     - -
     - -



##########
Quloud-Mag
##########

++++++++++++++++++++
Magnetic Monte Carlo
++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Boundary Condition (a-dir.)
     - ``mag_boundary_x``
     - Selection
     - -
     - ``1``
     - -
     - Free (``0``) / Periodic (``1``)
     - -
   * - Boundary Condition (b-dir.)
     - ``mag_boundary_y``
     - Selection
     - -
     - ``1``
     - -
     - Free (``0``) / Periodic (``1``)
     - -
   * - Boundary Condition (c-dir.)
     - ``mag_boundary_z``
     - Selection
     - -
     - ``1``
     - -
     - Free (``0``) / Periodic (``1``)
     - -
   * - Exchange coupling assignment
     - ``mag_exchange_mode``
     - Selection
     - -
     - ``shell``
     - -
     - Shell average (conventional) (``shell``) / Per bond (FREL J and DMI; field/anisotropy x, y, z in the SCF standard orientation) (``bond``)
     - -
   * - Simulation cell
     - ``mag_cell``
     - Selection
     - -
     - ``jxc``
     - -
     - Same cell as JXC (``jxc``) / Conventional cell (supercell n1-n3 in conventional cells) (``conventional``)
     - "Exchange coupling assignment" is "Per bond (FREL J and DMI; field/anisotropy x, y, z in the SCF standard orientation)"
   * - Supercell n1
     - ``mag_n1``
     - Integer
     - -
     - ``10``
     - 1 to 1000, required
     - -
     - -
   * - Supercell n2
     - ``mag_n2``
     - Integer
     - -
     - ``10``
     - 1 to 1000, required
     - -
     - -
   * - Supercell n3
     - ``mag_n3``
     - Integer
     - -
     - ``10``
     - 1 to 1000, required
     - -
     - -
   * - Temperature Min (K)
     - ``mag_temp_min``
     - Number
     - -
     - ``0``
     - 0 to 10000, required
     - -
     - -
   * - Temperature Max (K)
     - ``mag_temp_max``
     - Number
     - -
     - ``1200``
     - 0 to 10000, required
     - -
     - -
   * - Temperature Step ΔT (K)
     - ``mag_temp_delta``
     - Number
     - -
     - ``100``
     - 0.001 to 10000, required
     - -
     - -
   * - Monte Carlo Steps (Equilibrium)
     - ``mag_nstep_equilibrium``
     - Integer
     - -
     - ``10000``
     - at least 1, required
     - -
     - -
   * - Monte Carlo Steps (Measurement)
     - ``mag_nstep_measure``
     - Integer
     - -
     - ``10000``
     - at least 1, required
     - -
     - -
   * - Number of Samples
     - ``mag_nreplica``
     - Integer
     - -
     - ``1``
     - 1 to 10000, required
     - -
     - -
   * - Magnetic Field Min (Tesla)
     - ``mag_hmag_min``
     - Number
     - -
     - ``0``
     - 0 to 10000, required
     - -
     - -
   * - Magnetic Field Max (Tesla)
     - ``mag_hmag_max``
     - Number
     - -
     - ``0.1``
     - 0 to 10000, required
     - -
     - -
   * - Magnetic Field Step ΔH (Tesla)
     - ``mag_hmag_delta``
     - Number
     - -
     - ``1``
     - 0.001 to 10000, required
     - -
     - -
   * - Magnetic Field Direction x
     - ``mag_hmag_x``
     - Number
     - -
     - ``0``
     - required
     - -
     - -
   * - Magnetic Field Direction y
     - ``mag_hmag_y``
     - Number
     - -
     - ``0``
     - required
     - -
     - -
   * - Magnetic Field Direction z
     - ``mag_hmag_z``
     - Number
     - -
     - ``1``
     - required
     - -
     - -
   * - Uniaxial Anisotropy k1x (meV)
     - ``mag_aniso_unix``
     - Number
     - -
     - ``0``
     - -
     - -
     - -
   * - Uniaxial Anisotropy k1y (meV)
     - ``mag_aniso_uniy``
     - Number
     - -
     - ``0``
     - -
     - -
     - -
   * - Uniaxial Anisotropy k1z (meV)
     - ``mag_aniso_uniz``
     - Number
     - -
     - ``0``
     - -
     - -
     - -
   * - Cubic Anisotropy k2x (meV)
     - ``mag_aniso_cubx``
     - Number
     - -
     - ``0``
     - -
     - -
     - -
   * - Cubic Anisotropy k2y (meV)
     - ``mag_aniso_cuby``
     - Number
     - -
     - ``0``
     - -
     - -
     - -
   * - Cubic Anisotropy k2z (meV)
     - ``mag_aniso_cubz``
     - Number
     - -
     - ``0``
     - -
     - -
     - -
   * - Initial State Parameter
     - ``mag_initial_state``
     - Selection
     - -
     - ``0``
     - -
     - Searching Equilibrium (``0``) / Random Start (``1``) / According to heis.in (Init Mag.) (``2``)
     - -
   * - Algorithm
     - ``mag_algorithm``
     - Selection
     - -
     - ``0``
     - -
     - Metropolis (``0``) / Heat Bath (``1``)
     - -


++++++++++++
LLG Dynamics
++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Nx
     - ``mag_llg_nx``
     - Integer
     - -
     - ``50``
     - at least 1, required
     - -
     - -
   * - Ny
     - ``mag_llg_ny``
     - Integer
     - -
     - ``50``
     - at least 1, required
     - -
     - -
   * - Nz
     - ``mag_llg_nz``
     - Integer
     - -
     - ``50``
     - at least 1, required
     - -
     - -
   * - Lx
     - ``mag_llg_lx``
     - Number (exponential notation)
     - m
     - ``1e-08``
     - at least 1e-15, required
     - -
     - -
   * - Ly
     - ``mag_llg_ly``
     - Number (exponential notation)
     - m
     - ``1e-08``
     - at least 1e-15, required
     - -
     - -
   * - Lz
     - ``mag_llg_lz``
     - Number (exponential notation)
     - m
     - ``1e-08``
     - at least 1e-15, required
     - -
     - -
   * - Boundary Type
     - ``mag_llg_bc``
     - Selection
     - -
     - ``1``
     - -
     - Free (``0``) / Periodic (``1``)
     - -
   * - Temperature
     - ``mag_llg_temperature``
     - Number
     - K
     - ``296``
     - 0 to 10000, required
     - -
     - -
   * - M0 (Saturation Magnetization)
     - ``mag_llg_m0``
     - Number (exponential notation)
     - A/m
     - ``473980.0``
     - at least 0, required
     - -
     - -
   * - Mnormal (Normalized Magnetization)
     - ``mag_llg_mnormal``
     - Number
     - -
     - ``0.7779475927``
     - 0 to 1, required
     - -
     - -
   * - A0 (Exchange Stiffness)
     - ``mag_llg_a0``
     - Number (exponential notation)
     - J/m
     - ``8.3845e-12``
     - at least 0, required
     - -
     - -
   * - Ku1\_x0 (1st Anisotropy Const. x)
     - ``mag_llg_ku1x0``
     - Number
     - J/m³
     - ``0``
     - required
     - -
     - -
   * - Ku1\_y0 (1st Anisotropy Const. y)
     - ``mag_llg_ku1y0``
     - Number
     - J/m³
     - ``0``
     - required
     - -
     - -
   * - Ku1\_z0 (1st Anisotropy Const. z)
     - ``mag_llg_ku1z0``
     - Number
     - J/m³
     - ``0``
     - required
     - -
     - -
   * - Ku2\_x0 (2nd Anisotropy Const. x)
     - ``mag_llg_ku2x0``
     - Number
     - J/m³
     - ``0``
     - required
     - -
     - -
   * - Ku2\_y0 (2nd Anisotropy Const. y)
     - ``mag_llg_ku2y0``
     - Number
     - J/m³
     - ``0``
     - required
     - -
     - -
   * - Ku2\_z0 (2nd Anisotropy Const. z)
     - ``mag_llg_ku2z0``
     - Number
     - J/m³
     - ``0``
     - required
     - -
     - -
   * - alpha (Gilbert Damping Constant)
     - ``mag_llg_alpha``
     - Number
     - -
     - ``0.002847469702``
     - 0 to 1, required
     - -
     - -
   * - Field Strength
     - ``mag_llg_field_strength``
     - Number
     - A/m
     - ``0.1``
     - at least 0, required
     - -
     - -
   * - Frequency
     - ``mag_llg_frequency``
     - Number (exponential notation)
     - Hz
     - ``500000000.0``
     - at least 0, required
     - -
     - -
   * - hx (Field Direction x)
     - ``mag_llg_hx``
     - Number
     - -
     - ``0``
     - required
     - -
     - -
   * - hy (Field Direction y)
     - ``mag_llg_hy``
     - Number
     - -
     - ``0``
     - required
     - -
     - -
   * - hz (Field Direction z)
     - ``mag_llg_hz``
     - Number
     - -
     - ``1``
     - required
     - -
     - -
   * - Simulation Time
     - ``mag_llg_simulation_time``
     - Number (exponential notation)
     - s
     - ``1e-09``
     - at least 0, required
     - -
     - -
   * - Time Step
     - ``mag_llg_time_step``
     - Number (exponential notation)
     - s
     - ``1e-13``
     - at least 1e-20, required
     - -
     - -
   * - Thermalization Time
     - ``mag_llg_thermalization_time``
     - Number (exponential notation)
     - s
     - ``1e-07``
     - at least 0, required
     - -
     - -



######
OpenMX
######

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``) / Non-collinear (Spin-Orbit Interaction) (``nc``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LSDA-CA (``LSDA-CA``) / LSDA-PW (``LSDA-PW``) / GGA-PBE (``GGA-PBE``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic Temperature
     - ``smearing_width``
     - Number
     - K
     - ``300.0``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Cutoff Energy
     - ``ecut``
     - Number
     - Ry
     - ``200.0``
     - at least 1.0, required
     - -
     - "Fix Grid Points" is "Disabled"
   * - Fix Grid Points
     - ``grid_fixed``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Grid Points (a-axis)
     - ``ngrid_a``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (b-axis)
     - ``ngrid_b``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (c-axis)
     - ``ngrid_c``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``on1``
     - -
     - on1 (vac-z-vac) (``on1``) / on2 (metal-z-metal) (``on2``) / on3 (vac-z-metal) (``on3``) / on4 (metal-z-metal with E field) (``on4``)
     - "Effective Screening Medium" is "Enabled"
   * - Orbital Basis Accuracy
     - ``orbital_basis_accuracy``
     - Selection
     - -
     - ``Standard``
     - required
     - Quick (``Quick``) / Standard (``Standard``) / Precise (``Precise``)
     - -
   * - Electric Field (a-axis)
     - ``electric_field_a``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (b-axis)
     - ``electric_field_b``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (c-axis)
     - ``electric_field_c``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - NC Spin Constraint
     - ``openmx_ncspin``
     - Selection
     - -
     - ``off``
     - -
     - On (``on``) / Off (``off``)
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)"
   * - NC Spin Constraint Potential
     - ``openmx_ncv``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)" and "NC Spin Constraint" is "On"
   * - ESM Direction
     - ``openmx_esm_dir``
     - Selection
     - -
     - ``z``
     - -
     - x (``x``) / y (``y``) / z (``z``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Potential Difference
     - ``openmx_esm_efield``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "on4 (metal-z-metal with E field)"

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Mixing Type
     - ``openmx_mixing_type``
     - Selection
     - -
     - ``rmm-diisk``
     - required
     - Simple (``Simple``) / RMM-DIISK (``rmm-diisk``)
     - -
   * - Initial Mixing Weight
     - ``openmx_init_weight``
     - Number
     - -
     - ``0.3``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Min Mixing Weight
     - ``openmx_min_weight``
     - Number
     - -
     - ``0.001``
     - 0.0 to 1.0, in steps of 0.001, required
     - -
     - -
   * - Max Mixing Weight
     - ``openmx_max_weight``
     - Number
     - -
     - ``0.4``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Mixing History
     - ``openmx_mix_history``
     - Integer
     - -
     - ``30``
     - at least 1, required
     - -
     - -
   * - Start Pulay Mixing
     - ``openmx_start_pulay``
     - Integer
     - -
     - ``6``
     - at least 1, required
     - -
     - -
   * - Eigenvalue Solver
     - ``openmx_solver``
     - Selection
     - -
     - ``band``
     - required
     - Band (``band``) / Cluster (``cluster``)
     - -


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``) / Non-collinear (Spin-Orbit Interaction) (``nc``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LSDA-CA (``LSDA-CA``) / LSDA-PW (``LSDA-PW``) / GGA-PBE (``GGA-PBE``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic Temperature
     - ``smearing_width``
     - Number
     - K
     - ``300.0``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Cutoff Energy
     - ``ecut``
     - Number
     - Ry
     - ``200.0``
     - at least 1.0, required
     - -
     - "Fix Grid Points" is "Disabled"
   * - Fix Grid Points
     - ``grid_fixed``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Grid Points (a-axis)
     - ``ngrid_a``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (b-axis)
     - ``ngrid_b``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (c-axis)
     - ``ngrid_c``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``on1``
     - -
     - on1 (vac-z-vac) (``on1``) / on2 (metal-z-metal) (``on2``) / on3 (vac-z-metal) (``on3``) / on4 (metal-z-metal with E field) (``on4``)
     - "Effective Screening Medium" is "Enabled"
   * - Orbital Basis Accuracy
     - ``orbital_basis_accuracy``
     - Selection
     - -
     - ``Standard``
     - required
     - Quick (``Quick``) / Standard (``Standard``) / Precise (``Precise``)
     - -
   * - Electric Field (a-axis)
     - ``electric_field_a``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (b-axis)
     - ``electric_field_b``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (c-axis)
     - ``electric_field_c``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Optimization Algorithm
     - ``openmx_opt_type``
     - Selection
     - -
     - ``RF``
     - required
     - Steepest Descent (Opt) (``Opt``) / DIIS (``DIIS``) / BFGS (``BFGS``) / Rational Function (RF) (``RF``) / Eigenvector Following (EF) (``EF``)
     - -
   * - DIIS History
     - ``openmx_diis_history``
     - Integer
     - -
     - ``3``
     - 1 to 19, required
     - -
     - -
   * - Start DIIS
     - ``openmx_start_diis``
     - Integer
     - -
     - ``5``
     - at least 1, required
     - -
     - -
   * - Mixing Type
     - ``openmx_mixing_type``
     - Selection
     - -
     - ``rmm-diisk``
     - required
     - Simple (``Simple``) / RMM-DIISK (``rmm-diisk``)
     - -
   * - Initial Mixing Weight
     - ``openmx_init_weight``
     - Number
     - -
     - ``0.3``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Min Mixing Weight
     - ``openmx_min_weight``
     - Number
     - -
     - ``0.001``
     - 0.0 to 1.0, in steps of 0.001, required
     - -
     - -
   * - Max Mixing Weight
     - ``openmx_max_weight``
     - Number
     - -
     - ``0.4``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Mixing History
     - ``openmx_mix_history``
     - Integer
     - -
     - ``30``
     - at least 1, required
     - -
     - -
   * - Start Pulay Mixing
     - ``openmx_start_pulay``
     - Integer
     - -
     - ``6``
     - at least 1, required
     - -
     - -
   * - Eigenvalue Solver
     - ``openmx_solver``
     - Selection
     - -
     - ``band``
     - required
     - Band (``band``) / Cluster (``cluster``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number (exponential notation)
     - eV/Å
     - ``0.0154``
     - at least 1e-06
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - NC Spin Constraint
     - ``openmx_ncspin``
     - Selection
     - -
     - ``off``
     - -
     - On (``on``) / Off (``off``)
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)"
   * - NC Spin Constraint Potential
     - ``openmx_ncv``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)" and "NC Spin Constraint" is "On"
   * - ESM Direction
     - ``openmx_esm_dir``
     - Selection
     - -
     - ``z``
     - -
     - x (``x``) / y (``y``) / z (``z``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Potential Difference
     - ``openmx_esm_efield``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "on4 (metal-z-metal with E field)"


++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``) / Non-collinear (Spin-Orbit Interaction) (``nc``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LSDA-CA (``LSDA-CA``) / LSDA-PW (``LSDA-PW``) / GGA-PBE (``GGA-PBE``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic Temperature
     - ``smearing_width``
     - Number
     - K
     - ``300.0``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Cutoff Energy
     - ``ecut``
     - Number
     - Ry
     - ``200.0``
     - at least 1.0, required
     - -
     - "Fix Grid Points" is "Disabled"
   * - Fix Grid Points
     - ``grid_fixed``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Grid Points (a-axis)
     - ``ngrid_a``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (b-axis)
     - ``ngrid_b``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (c-axis)
     - ``ngrid_c``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``on1``
     - -
     - on1 (vac-z-vac) (``on1``) / on2 (metal-z-metal) (``on2``) / on3 (vac-z-metal) (``on3``) / on4 (metal-z-metal with E field) (``on4``)
     - "Effective Screening Medium" is "Enabled"
   * - Orbital Basis Accuracy
     - ``orbital_basis_accuracy``
     - Selection
     - -
     - ``Standard``
     - required
     - Quick (``Quick``) / Standard (``Standard``) / Precise (``Precise``)
     - -
   * - Electric Field (a-axis)
     - ``electric_field_a``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (b-axis)
     - ``electric_field_b``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (c-axis)
     - ``electric_field_c``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Optimization Algorithm
     - ``openmx_opt_type``
     - Selection
     - -
     - ``RFC5``
     - required
     - Lattice Only, Steepest Descent (OptC1) (``OptC1``) / Lattice Only, Fixed Cell Angles, Steepest Descent (OptC2) (``OptC2``) / \|a1\|=\|a2\|=\|a3\|, Fixed Cell Angles, Steepest Descent (OptC3) (``OptC3``) / \|a1\|=\|a2\|≠\|a3\|, Fixed Cell Angles, Steepest Descent (OptC4) (``OptC4``) / Lattice+Internal, Steepest Descent (OptC5) (``OptC5``) / Lattice+Internal, RF/DIIS/BFGS (RFC5) (``RFC5``)
     - -
   * - DIIS History
     - ``openmx_diis_history``
     - Integer
     - -
     - ``3``
     - 1 to 19, required
     - -
     - -
   * - Start DIIS
     - ``openmx_start_diis``
     - Integer
     - -
     - ``5``
     - at least 1, required
     - -
     - -
   * - Mixing Type
     - ``openmx_mixing_type``
     - Selection
     - -
     - ``rmm-diisk``
     - required
     - Simple (``Simple``) / RMM-DIISK (``rmm-diisk``)
     - -
   * - Initial Mixing Weight
     - ``openmx_init_weight``
     - Number
     - -
     - ``0.3``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Min Mixing Weight
     - ``openmx_min_weight``
     - Number
     - -
     - ``0.001``
     - 0.0 to 1.0, in steps of 0.001, required
     - -
     - -
   * - Max Mixing Weight
     - ``openmx_max_weight``
     - Number
     - -
     - ``0.4``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Mixing History
     - ``openmx_mix_history``
     - Integer
     - -
     - ``30``
     - at least 1, required
     - -
     - -
   * - Start Pulay Mixing
     - ``openmx_start_pulay``
     - Integer
     - -
     - ``6``
     - at least 1, required
     - -
     - -
   * - Eigenvalue Solver
     - ``openmx_solver``
     - Selection
     - -
     - ``band``
     - required
     - Band (``band``) / Cluster (``cluster``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number (exponential notation)
     - eV/Å
     - ``0.0154``
     - at least 1e-06
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - NC Spin Constraint
     - ``openmx_ncspin``
     - Selection
     - -
     - ``off``
     - -
     - On (``on``) / Off (``off``)
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)"
   * - NC Spin Constraint Potential
     - ``openmx_ncv``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)" and "NC Spin Constraint" is "On"
   * - ESM Direction
     - ``openmx_esm_dir``
     - Selection
     - -
     - ``z``
     - -
     - x (``x``) / y (``y``) / z (``z``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Potential Difference
     - ``openmx_esm_efield``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "on4 (metal-z-metal with E field)"


+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``) / Non-collinear (Spin-Orbit Interaction) (``nc``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LSDA-CA (``LSDA-CA``) / LSDA-PW (``LSDA-PW``) / GGA-PBE (``GGA-PBE``)
     - -
   * - SCF k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic Temperature
     - ``smearing_width``
     - Number
     - K
     - ``300.0``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Cutoff Energy
     - ``ecut``
     - Number
     - Ry
     - ``200.0``
     - at least 1.0, required
     - -
     - "Fix Grid Points" is "Disabled"
   * - Fix Grid Points
     - ``grid_fixed``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Grid Points (a-axis)
     - ``ngrid_a``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (b-axis)
     - ``ngrid_b``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (c-axis)
     - ``ngrid_c``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``on1``
     - -
     - on1 (vac-z-vac) (``on1``) / on2 (metal-z-metal) (``on2``) / on3 (vac-z-metal) (``on3``) / on4 (metal-z-metal with E field) (``on4``)
     - "Effective Screening Medium" is "Enabled"
   * - Orbital Basis Accuracy
     - ``orbital_basis_accuracy``
     - Selection
     - -
     - ``Standard``
     - required
     - Quick (``Quick``) / Standard (``Standard``) / Precise (``Precise``)
     - -
   * - Electric Field (a-axis)
     - ``electric_field_a``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (b-axis)
     - ``electric_field_b``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (c-axis)
     - ``electric_field_c``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Band Calculation Path
     - ``band_kpath``
     - Path specification
     - -
     - ``{"method": "k-auto", "points": [{"label": "Γ", "x": 0.0, "y": 0.0, "z": 0.0, "division": 20}, {"label": "Γ", "x": 1.0, "y": 0.0, "z": 0.0, "division": 20}]}``
     - -
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - NC Spin Constraint
     - ``openmx_ncspin``
     - Selection
     - -
     - ``off``
     - -
     - On (``on``) / Off (``off``)
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)"
   * - NC Spin Constraint Potential
     - ``openmx_ncv``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)" and "NC Spin Constraint" is "On"
   * - ESM Direction
     - ``openmx_esm_dir``
     - Selection
     - -
     - ``z``
     - -
     - x (``x``) / y (``y``) / z (``z``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Potential Difference
     - ``openmx_esm_efield``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "on4 (metal-z-metal with E field)"

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Mixing Type
     - ``openmx_mixing_type``
     - Selection
     - -
     - ``rmm-diisk``
     - required
     - Simple (``Simple``) / RMM-DIISK (``rmm-diisk``)
     - -
   * - Initial Mixing Weight
     - ``openmx_init_weight``
     - Number
     - -
     - ``0.3``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Min Mixing Weight
     - ``openmx_min_weight``
     - Number
     - -
     - ``0.001``
     - 0.0 to 1.0, in steps of 0.001, required
     - -
     - -
   * - Max Mixing Weight
     - ``openmx_max_weight``
     - Number
     - -
     - ``0.4``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Mixing History
     - ``openmx_mix_history``
     - Integer
     - -
     - ``30``
     - at least 1, required
     - -
     - -
   * - Start Pulay Mixing
     - ``openmx_start_pulay``
     - Integer
     - -
     - ``6``
     - at least 1, required
     - -
     - -
   * - Eigenvalue Solver
     - ``openmx_solver``
     - Selection
     - -
     - ``band``
     - required
     - Band (``band``) / Cluster (``cluster``)
     - -


++++++++++++++
Effective Mass
++++++++++++++

This calculation has no items to enter in "Create Job".

+++++++++++++++++
Density of States
+++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``) / Non-collinear (Spin-Orbit Interaction) (``nc``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LSDA-CA (``LSDA-CA``) / LSDA-PW (``LSDA-PW``) / GGA-PBE (``GGA-PBE``)
     - -
   * - SCF k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic Temperature
     - ``smearing_width``
     - Number
     - K
     - ``300.0``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Cutoff Energy
     - ``ecut``
     - Number
     - Ry
     - ``200.0``
     - at least 1.0, required
     - -
     - "Fix Grid Points" is "Disabled"
   * - Fix Grid Points
     - ``grid_fixed``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Grid Points (a-axis)
     - ``ngrid_a``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (b-axis)
     - ``ngrid_b``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (c-axis)
     - ``ngrid_c``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``on1``
     - -
     - on1 (vac-z-vac) (``on1``) / on2 (metal-z-metal) (``on2``) / on3 (vac-z-metal) (``on3``) / on4 (metal-z-metal with E field) (``on4``)
     - "Effective Screening Medium" is "Enabled"
   * - Orbital Basis Accuracy
     - ``orbital_basis_accuracy``
     - Selection
     - -
     - ``Standard``
     - required
     - Quick (``Quick``) / Standard (``Standard``) / Precise (``Precise``)
     - -
   * - Electric Field (a-axis)
     - ``electric_field_a``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (b-axis)
     - ``electric_field_b``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (c-axis)
     - ``electric_field_c``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - DOS k-grid (a-axis)
     - ``openmx_dos_kgrid_a``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - DOS k-grid (b-axis)
     - ``openmx_dos_kgrid_b``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - DOS k-grid (c-axis)
     - ``openmx_dos_kgrid_c``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - DOS Energy Range (min)
     - ``openmx_dos_erange_min``
     - Number
     - eV
     - ``-20.0``
     - required
     - -
     - -
   * - DOS Energy Range (max)
     - ``openmx_dos_erange_max``
     - Number
     - eV
     - ``20.0``
     - required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - NC Spin Constraint
     - ``openmx_ncspin``
     - Selection
     - -
     - ``off``
     - -
     - On (``on``) / Off (``off``)
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)"
   * - NC Spin Constraint Potential
     - ``openmx_ncv``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)" and "NC Spin Constraint" is "On"
   * - ESM Direction
     - ``openmx_esm_dir``
     - Selection
     - -
     - ``z``
     - -
     - x (``x``) / y (``y``) / z (``z``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Potential Difference
     - ``openmx_esm_efield``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "on4 (metal-z-metal with E field)"

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Mixing Type
     - ``openmx_mixing_type``
     - Selection
     - -
     - ``rmm-diisk``
     - required
     - Simple (``Simple``) / RMM-DIISK (``rmm-diisk``)
     - -
   * - Initial Mixing Weight
     - ``openmx_init_weight``
     - Number
     - -
     - ``0.3``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Min Mixing Weight
     - ``openmx_min_weight``
     - Number
     - -
     - ``0.001``
     - 0.0 to 1.0, in steps of 0.001, required
     - -
     - -
   * - Max Mixing Weight
     - ``openmx_max_weight``
     - Number
     - -
     - ``0.4``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Mixing History
     - ``openmx_mix_history``
     - Integer
     - -
     - ``30``
     - at least 1, required
     - -
     - -
   * - Start Pulay Mixing
     - ``openmx_start_pulay``
     - Integer
     - -
     - ``6``
     - at least 1, required
     - -
     - -
   * - Eigenvalue Solver
     - ``openmx_solver``
     - Selection
     - -
     - ``band``
     - required
     - Band (``band``) / Cluster (``cluster``)
     - -


++++++++++++++++++
Molecular Dynamics
++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``) / Non-collinear (Spin-Orbit Interaction) (``nc``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LSDA-CA (``LSDA-CA``) / LSDA-PW (``LSDA-PW``) / GGA-PBE (``GGA-PBE``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic Temperature
     - ``smearing_width``
     - Number
     - K
     - ``300.0``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Cutoff Energy
     - ``ecut``
     - Number
     - Ry
     - ``200.0``
     - at least 1.0, required
     - -
     - "Fix Grid Points" is "Disabled"
   * - Fix Grid Points
     - ``grid_fixed``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Grid Points (a-axis)
     - ``ngrid_a``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (b-axis)
     - ``ngrid_b``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (c-axis)
     - ``ngrid_c``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``on1``
     - -
     - on1 (vac-z-vac) (``on1``) / on2 (metal-z-metal) (``on2``) / on3 (vac-z-metal) (``on3``) / on4 (metal-z-metal with E field) (``on4``)
     - "Effective Screening Medium" is "Enabled"
   * - Orbital Basis Accuracy
     - ``orbital_basis_accuracy``
     - Selection
     - -
     - ``Standard``
     - required
     - Quick (``Quick``) / Standard (``Standard``) / Precise (``Precise``)
     - -
   * - Electric Field (a-axis)
     - ``electric_field_a``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (b-axis)
     - ``electric_field_b``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (c-axis)
     - ``electric_field_c``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Timestep
     - ``timestep``
     - Number
     - fs
     - ``0.5``
     - 0.01 to 10.0, required
     - -
     - -
   * - Number of Steps
     - ``num_steps``
     - Integer
     - -
     - ``2000``
     - at least 1, required
     - -
     - -
   * - Temperature
     - ``temperature``
     - Number
     - K
     - ``300.0``
     - at least 0.0, required
     - -
     - -
   * - Ensemble
     - ``ensemble``
     - Selection
     - -
     - ``NVT``
     - required
     - NVE (microcanonical) (``NVE``) / NVT (canonical) (``NVT``)
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - Mass of Heat Bath
     - ``md_mass_heat_bath``
     - Number
     - bohr²AMU
     - ``20.0``
     - at least 0.0, required
     - -
     - "Ensemble" is "NVT (canonical)"
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - NC Spin Constraint
     - ``openmx_ncspin``
     - Selection
     - -
     - ``off``
     - -
     - On (``on``) / Off (``off``)
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)"
   * - NC Spin Constraint Potential
     - ``openmx_ncv``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)" and "NC Spin Constraint" is "On"
   * - ESM Direction
     - ``openmx_esm_dir``
     - Selection
     - -
     - ``z``
     - -
     - x (``x``) / y (``y``) / z (``z``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Potential Difference
     - ``openmx_esm_efield``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "on4 (metal-z-metal with E field)"

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Mixing Type
     - ``openmx_mixing_type``
     - Selection
     - -
     - ``rmm-diisk``
     - required
     - Simple (``Simple``) / RMM-DIISK (``rmm-diisk``)
     - -
   * - Initial Mixing Weight
     - ``openmx_init_weight``
     - Number
     - -
     - ``0.3``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Min Mixing Weight
     - ``openmx_min_weight``
     - Number
     - -
     - ``0.001``
     - 0.0 to 1.0, in steps of 0.001, required
     - -
     - -
   * - Max Mixing Weight
     - ``openmx_max_weight``
     - Number
     - -
     - ``0.4``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Mixing History
     - ``openmx_mix_history``
     - Integer
     - -
     - ``30``
     - at least 1, required
     - -
     - -
   * - Start Pulay Mixing
     - ``openmx_start_pulay``
     - Integer
     - -
     - ``6``
     - at least 1, required
     - -
     - -
   * - Eigenvalue Solver
     - ``openmx_solver``
     - Selection
     - -
     - ``band``
     - required
     - Band (``band``) / Cluster (``cluster``)
     - -


+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``) / Non-collinear (Spin-Orbit Interaction) (``nc``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LSDA-CA (``LSDA-CA``) / LSDA-PW (``LSDA-PW``) / GGA-PBE (``GGA-PBE``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic Temperature
     - ``smearing_width``
     - Number
     - K
     - ``300.0``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Cutoff Energy
     - ``ecut``
     - Number
     - Ry
     - ``200.0``
     - at least 1.0, required
     - -
     - "Fix Grid Points" is "Disabled"
   * - Fix Grid Points
     - ``grid_fixed``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Grid Points (a-axis)
     - ``ngrid_a``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (b-axis)
     - ``ngrid_b``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Grid Points (c-axis)
     - ``ngrid_c``
     - Integer
     - -
     - ``0``
     - at least 0
     - -
     - "Fix Grid Points" is "Enabled"
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``on1``
     - -
     - on1 (vac-z-vac) (``on1``) / on2 (metal-z-metal) (``on2``) / on3 (vac-z-metal) (``on3``) / on4 (metal-z-metal with E field) (``on4``)
     - "Effective Screening Medium" is "Enabled"
   * - Orbital Basis Accuracy
     - ``orbital_basis_accuracy``
     - Selection
     - -
     - ``Standard``
     - required
     - Quick (``Quick``) / Standard (``Standard``) / Precise (``Precise``)
     - -
   * - Electric Field (a-axis)
     - ``electric_field_a``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (b-axis)
     - ``electric_field_b``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -
   * - Electric Field (c-axis)
     - ``electric_field_c``
     - Number
     - V/Å
     - ``0.0``
     - required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - NEB Images
     - ``num_images``
     - Integer
     - -
     - ``5``
     - 3 to 20, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number (exponential notation)
     - eV/Å
     - ``0.0154``
     - at least 1e-06
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - Climbing Image NEB
     - ``climb_image``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Spring Constant
     - ``spring_constant``
     - Number
     - eV/Å²
     - ``0.5``
     - at least 0.01
     - -
     - -
   * - NC Spin Constraint
     - ``openmx_ncspin``
     - Selection
     - -
     - ``off``
     - -
     - On (``on``) / Off (``off``)
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)"
   * - NC Spin Constraint Potential
     - ``openmx_ncv``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Spin" is "Non-collinear (Spin-Orbit Interaction)" and "NC Spin Constraint" is "On"
   * - ESM Direction
     - ``openmx_esm_dir``
     - Selection
     - -
     - ``z``
     - -
     - x (``x``) / y (``y``) / z (``z``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Potential Difference
     - ``openmx_esm_efield``
     - Number
     - eV
     - ``0.0``
     - required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "on4 (metal-z-metal with E field)"

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - DIIS History
     - ``openmx_diis_history``
     - Integer
     - -
     - ``3``
     - 1 to 19, required
     - -
     - -
   * - Start DIIS
     - ``openmx_start_diis``
     - Integer
     - -
     - ``5``
     - at least 1, required
     - -
     - -
   * - Mixing Type
     - ``openmx_mixing_type``
     - Selection
     - -
     - ``rmm-diisk``
     - required
     - Simple (``Simple``) / RMM-DIISK (``rmm-diisk``)
     - -
   * - Initial Mixing Weight
     - ``openmx_init_weight``
     - Number
     - -
     - ``0.3``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Min Mixing Weight
     - ``openmx_min_weight``
     - Number
     - -
     - ``0.001``
     - 0.0 to 1.0, in steps of 0.001, required
     - -
     - -
   * - Max Mixing Weight
     - ``openmx_max_weight``
     - Number
     - -
     - ``0.4``
     - 0.0 to 1.0, in steps of 0.1, required
     - -
     - -
   * - Mixing History
     - ``openmx_mix_history``
     - Integer
     - -
     - ``30``
     - at least 1, required
     - -
     - -
   * - Start Pulay Mixing
     - ``openmx_start_pulay``
     - Integer
     - -
     - ``6``
     - at least 1, required
     - -
     - -
   * - Eigenvalue Solver
     - ``openmx_solver``
     - Selection
     - -
     - ``band``
     - required
     - Band (``band``) / Cluster (``cluster``)
     - -


++++++++++++++++++++++++++++
Exchange Coupling Parameters
++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Number of Poles
     - ``jx_npoles``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - JX k-grid (k1)
     - ``jx_nkgrid_k1``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - JX k-grid (k2)
     - ``jx_nkgrid_k2``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - JX k-grid (k3)
     - ``jx_nkgrid_k3``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - Max Cell ID (c1)
     - ``jx_max_cel_id_c1``
     - Integer
     - -
     - ``2``
     - at least 0, required
     - -
     - -
   * - Max Cell ID (c2)
     - ``jx_max_cel_id_c2``
     - Integer
     - -
     - ``2``
     - at least 0, required
     - -
     - -
   * - Max Cell ID (c3)
     - ``jx_max_cel_id_c3``
     - Integer
     - -
     - ``2``
     - at least 0, required
     - -
     - -



####
Psi4
####

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin Multiplicity
     - ``spin``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``) / Non-collinear magnetic (``noncollinear``)
     - -
   * - Reference
     - ``reference``
     - Selection
     - -
     - ``RHF``
     - required
     - RHF (Restricted, closed-shell only) (``RHF``) / UHF (Unrestricted) (``UHF``) / ROHF (Restricted open-shell) (``ROHF``)
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Method
     - ``exchange_correlation``
     - Selection
     - -
     - ``b3lyp``
     - required
     - HF (``hf``) / B3LYP (``b3lyp``) / PBE (``pbe``) / M06-2X (``m06-2x``) / ωB97X-D3BJ (``wb97x-d3bj``) / CAM-B3LYP (``cam-b3lyp``) / MP2 (``mp2``)
     - -
   * - Basis Set
     - ``basis_set``
     - Selection
     - -
     - ``6-31G(d,p)``
     - required
     - STO-3G (Minimal basis, fast / low accuracy) (``STO-3G``) / 3-21G (``3-21G``) / 6-31G(d,p) (Standard) (``6-31G(d,p)``) / 6-311G(d,p) (``6-311G(d,p)``) / cc-pVDZ (``cc-pVDZ``) / cc-pVTZ (High accuracy) (``cc-pVTZ``) / aug-cc-pVDZ (with diffuse functions) (``aug-cc-pVDZ``)
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - "Method" is none of "ωB97X-D3BJ", "MP2"
   * - Dispersion Correction Type
     - ``psi4_dispersion_type``
     - Selection
     - -
     - ``d3bj``
     - -
     - D3(BJ) (Recommended) (``d3bj``) / D3(zero) (``d3zero``) / D2 (``d2``) / NL (Non-local) (``nl``)
     - "van der Waals correction" is "Enabled" and "Method" is none of "ωB97X-D3BJ", "MP2"


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin Multiplicity
     - ``spin``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``) / Non-collinear magnetic (``noncollinear``)
     - -
   * - Reference
     - ``reference``
     - Selection
     - -
     - ``RHF``
     - required
     - RHF (Restricted, closed-shell only) (``RHF``) / UHF (Unrestricted) (``UHF``) / ROHF (Restricted open-shell) (``ROHF``)
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Method
     - ``exchange_correlation``
     - Selection
     - -
     - ``b3lyp``
     - required
     - HF (``hf``) / B3LYP (``b3lyp``) / PBE (``pbe``) / M06-2X (``m06-2x``) / ωB97X-D3BJ (``wb97x-d3bj``) / CAM-B3LYP (``cam-b3lyp``) / MP2 (``mp2``)
     - -
   * - Basis Set
     - ``basis_set``
     - Selection
     - -
     - ``6-31G(d,p)``
     - required
     - STO-3G (Minimal basis, fast / low accuracy) (``STO-3G``) / 3-21G (``3-21G``) / 6-31G(d,p) (Standard) (``6-31G(d,p)``) / 6-311G(d,p) (``6-311G(d,p)``) / cc-pVDZ (``cc-pVDZ``) / cc-pVTZ (High accuracy) (``cc-pVTZ``) / aug-cc-pVDZ (with diffuse functions) (``aug-cc-pVDZ``)
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - "Method" is none of "ωB97X-D3BJ", "MP2"
   * - Dispersion Correction Type
     - ``psi4_dispersion_type``
     - Selection
     - -
     - ``d3bj``
     - -
     - D3(BJ) (Recommended) (``d3bj``) / D3(zero) (``d3zero``) / D2 (``d2``) / NL (Non-local) (``nl``)
     - "van der Waals correction" is "Enabled" and "Method" is none of "ωB97X-D3BJ", "MP2"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Convergence Criteria (G\_CONVERGENCE)
     - ``psi4_g_convergence``
     - Selection
     - -
     - ``QCHEM``
     - required
     - QCHEM (Default) (``QCHEM``) / GAU (``GAU``) / GAU\_LOOSE (Loose) (``GAU_LOOSE``) / GAU\_TIGHT (Tight) (``GAU_TIGHT``) / GAU\_VERYTIGHT (Very Tight) (``GAU_VERYTIGHT``) / TURBOMOLE (``TURBOMOLE``) / CFOUR (``CFOUR``) / MOLPRO (``MOLPRO``) / NWCHEM\_LOOSE (Loose) (``NWCHEM_LOOSE``) / INTERFRAG\_TIGHT (Intermolecular, Tight) (``INTERFRAG_TIGHT``)
     - -
   * - Max Iterations (GEOM\_MAXITER)
     - ``psi4_geom_maxiter``
     - Integer
     - -
     - ``50``
     - 1 to 1000, required
     - -
     - -


++++++++++++++++++++++++++++
Molecular Vibration Analysis
++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Temperature (K)
     - ``psi4_temperature_k``
     - Number
     - K
     - ``298.15``
     - at least 0.0
     - -
     - -
   * - Pressure (atm)
     - ``psi4_pressure_atm``
     - Number
     - atm
     - ``1.0``
     - at least 0.0
     - -
     - -



################
Quantum ESPRESSO
################

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``) / Non-collinear magnetic (``noncollinear``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LDA (``LDA``) / GGA-PBE (``GGA-PBE``) / GGA-PBEsol (``GGA-PBEsol``) / Hybrid (HSE06) (``HSE06``)
     - -
   * - Exact-exchange q-mesh (a-axis)
     - ``exx_nqx1``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - Exact-exchange q-mesh (b-axis)
     - ``exx_nqx2``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - Exact-exchange q-mesh (c-axis)
     - ``exx_nqx3``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (a-axis)
     - ``kgrid_offset_a``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (b-axis)
     - ``kgrid_offset_b``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (c-axis)
     - ``kgrid_offset_c``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``Gaussian``
     - -
     - Gaussian (``Gaussian``) / Methfessel-Paxton (``MP``) / Fermi-Dirac (``FD``) / Marzari-Vanderbilt (``MV``)
     - -
   * - Smearing Width
     - ``smearing_width``
     - Number
     - Ry
     - ``0.01``
     - 0.001 to 1000.0, required
     - -
     - -
   * - Plane-wave cutoff energy
     - ``ecut_wfc``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Density-potential cutoff energy
     - ``ecut_rho``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``bc1``
     - -
     - bc1 (vac-slab-vac) (``bc1``) / bc2 (metal-slab-metal) (``bc2``) / bc3 (vac-slab-metal) (``bc3``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Electric Field
     - ``esm_efield``
     - Number
     - Ry/a.u.
     - ``0.0``
     - -1000.0 to 1000.0, required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "bc2 (metal-slab-metal)"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Diagonalization
     - ``qe_diagonalization``
     - Selection
     - -
     - ``david``
     - required
     - Davidson (``david``) / Conjugate gradient (``cg``)
     - -


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``) / Non-collinear magnetic (``noncollinear``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LDA (``LDA``) / GGA-PBE (``GGA-PBE``) / GGA-PBEsol (``GGA-PBEsol``) / Hybrid (HSE06) (``HSE06``)
     - -
   * - Exact-exchange q-mesh (a-axis)
     - ``exx_nqx1``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - Exact-exchange q-mesh (b-axis)
     - ``exx_nqx2``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - Exact-exchange q-mesh (c-axis)
     - ``exx_nqx3``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (a-axis)
     - ``kgrid_offset_a``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (b-axis)
     - ``kgrid_offset_b``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (c-axis)
     - ``kgrid_offset_c``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``Gaussian``
     - -
     - Gaussian (``Gaussian``) / Methfessel-Paxton (``MP``) / Fermi-Dirac (``FD``) / Marzari-Vanderbilt (``MV``)
     - -
   * - Smearing Width
     - ``smearing_width``
     - Number
     - Ry
     - ``0.01``
     - 0.001 to 1000.0, required
     - -
     - -
   * - Plane-wave cutoff energy
     - ``ecut_wfc``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Density-potential cutoff energy
     - ``ecut_rho``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``bc1``
     - -
     - bc1 (vac-slab-vac) (``bc1``) / bc2 (metal-slab-metal) (``bc2``) / bc3 (vac-slab-metal) (``bc3``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Electric Field
     - ``esm_efield``
     - Number
     - Ry/a.u.
     - ``0.0``
     - -1000.0 to 1000.0, required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "bc2 (metal-slab-metal)"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number
     - eV/Å
     - ``0.05``
     - at least 1e-06
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Ion Dynamics
     - ``qe_ion_dynamics``
     - Selection
     - -
     - ``bfgs``
     - required
     - BFGS (``bfgs``) / Damped (quick-min Verlet) (``damp``) / FIRE (``fire``)
     - -
   * - Diagonalization
     - ``qe_diagonalization``
     - Selection
     - -
     - ``david``
     - required
     - Davidson (``david``) / Conjugate gradient (``cg``)
     - -


++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``) / Non-collinear magnetic (``noncollinear``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LDA (``LDA``) / GGA-PBE (``GGA-PBE``) / GGA-PBEsol (``GGA-PBEsol``) / Hybrid (HSE06) (``HSE06``)
     - -
   * - Exact-exchange q-mesh (a-axis)
     - ``exx_nqx1``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - Exact-exchange q-mesh (b-axis)
     - ``exx_nqx2``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - Exact-exchange q-mesh (c-axis)
     - ``exx_nqx3``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - "Exchange-Correlation Functional" is "Hybrid (HSE06)"
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (a-axis)
     - ``kgrid_offset_a``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (b-axis)
     - ``kgrid_offset_b``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (c-axis)
     - ``kgrid_offset_c``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``Gaussian``
     - -
     - Gaussian (``Gaussian``) / Methfessel-Paxton (``MP``) / Fermi-Dirac (``FD``) / Marzari-Vanderbilt (``MV``)
     - -
   * - Smearing Width
     - ``smearing_width``
     - Number
     - Ry
     - ``0.01``
     - 0.001 to 1000.0, required
     - -
     - -
   * - Plane-wave cutoff energy
     - ``ecut_wfc``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Density-potential cutoff energy
     - ``ecut_rho``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``bc1``
     - -
     - bc1 (vac-slab-vac) (``bc1``) / bc2 (metal-slab-metal) (``bc2``) / bc3 (vac-slab-metal) (``bc3``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Electric Field
     - ``esm_efield``
     - Number
     - Ry/a.u.
     - ``0.0``
     - -1000.0 to 1000.0, required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "bc2 (metal-slab-metal)"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number
     - eV/Å
     - ``0.05``
     - at least 1e-06
     - -
     - -
   * - Stress Convergence Threshold
     - ``opt_pressure_convergence``
     - Number
     - GPa
     - ``0.5``
     - at least 0.0001
     - -
     - -
   * - Target Pressure
     - ``opt_target_pressure``
     - Number
     - GPa
     - ``0.0``
     - -
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Ion Dynamics
     - ``qe_ion_dynamics``
     - Selection
     - -
     - ``bfgs``
     - required
     - BFGS (``bfgs``) / Damped (Beeman) (``damp``)
     - -
   * - Diagonalization
     - ``qe_diagonalization``
     - Selection
     - -
     - ``david``
     - required
     - Davidson (``david``) / Conjugate gradient (``cg``)
     - -


+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

This calculation has no items to enter in "Create Job".

++++++++++++++
Effective Mass
++++++++++++++

This calculation has no items to enter in "Create Job".

+++++++++++++++++++++++
Electrostatic Potential
+++++++++++++++++++++++

This calculation has no items to enter in "Create Job".

+++++++++++++++++
Density of States
+++++++++++++++++

This calculation has no items to enter in "Create Job".

+++++++++++++++++++++++++++
Projected Density of States
+++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - PDOS Energy Minimum
     - ``pdos_emin``
     - Number
     - eV
     - ``-20.0``
     - required
     - -
     - -
   * - PDOS Energy Maximum
     - ``pdos_emax``
     - Number
     - eV
     - ``20.0``
     - required
     - -
     - -
   * - PDOS Energy Spacing
     - ``pdos_delta_e``
     - Number
     - eV
     - ``0.01``
     - at least 1e-12, required
     - -
     - -


+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``) / Non-collinear magnetic (``noncollinear``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LDA (``LDA``) / GGA-PBE (``GGA-PBE``) / GGA-PBEsol (``GGA-PBEsol``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid offset (a-axis)
     - ``kgrid_offset_a``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid offset (b-axis)
     - ``kgrid_offset_b``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid offset (c-axis)
     - ``kgrid_offset_c``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``Gaussian``
     - -
     - Gaussian (``Gaussian``) / Methfessel-Paxton (``MP``) / Fermi-Dirac (``FD``) / Marzari-Vanderbilt (``MV``)
     - -
   * - Smearing Width
     - ``smearing_width``
     - Number
     - Ry
     - ``0.01``
     - 0.001 to 1000.0, required
     - -
     - -
   * - Plane-wave cutoff energy
     - ``ecut_wfc``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Density-potential cutoff energy
     - ``ecut_rho``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``bc1``
     - -
     - bc1 (vac-slab-vac) (``bc1``) / bc2 (metal-slab-metal) (``bc2``) / bc3 (vac-slab-metal) (``bc3``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Electric Field
     - ``esm_efield``
     - Number
     - Ry/a.u.
     - ``0.0``
     - -1000.0 to 1000.0, required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "bc2 (metal-slab-metal)"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - NEB Images
     - ``num_images``
     - Integer
     - -
     - ``5``
     - 3 to 20, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold
     - ``scf_convergence``
     - Number (exponential notation)
     - Ry
     - ``1e-05``
     - at least 1e-12
     - -
     - -
   * - Climbing Image NEB
     - ``climb_image``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Spring Constant
     - ``spring_constant``
     - Number
     - eV/Å²
     - ``0.5``
     - at least 0.01
     - -
     - -
   * - Max Path Optimization Steps
     - ``nstep_path``
     - Integer
     - -
     - ``50``
     - 1 to 500
     - -
     - -
   * - Path Convergence Threshold
     - ``path_thr``
     - Number
     - eV/Å
     - ``0.05``
     - 0.005 to 0.1
     - -
     - -


++++++
Phonon
++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - q-point Grid (a)
     - ``nq1``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - q-point Grid (b)
     - ``nq2``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - q-point Grid (c)
     - ``nq3``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - Phonon Convergence Threshold
     - ``tr2_ph``
     - Number (exponential notation)
     - -
     - ``1e-14``
     - required
     - -
     - -
   * - Recover from Previous Run
     - ``recover``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -


++++++++++++++++++++++++++++++++++++
X-ray Absorption Spectrum (XSpectra)
++++++++++++++++++++++++++++++++++++

For XSpectra, also see the notes on Quantum ESPRESSO in :doc:`specifications`.

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Calculation Type
     - ``xas_calc_type``
     - Selection
     - -
     - ``xanes_dipole``
     - required
     - XANES Dipole (``xanes_dipole``) / XANES Quadrupole (``xanes_quadrupole``)
     - -
   * - X-ray Absorption Edge
     - ``xas_edge``
     - Selection
     - -
     - ``K``
     - required
     - K-edge (``K``) / L1-edge (``L1``) / L2-edge (``L2``) / L3-edge (``L3``)
     - -
   * - X-ray k vector (x)
     - ``xkvec_x``
     - Number
     - -
     - ``0.0``
     - required
     - -
     - -
   * - X-ray k vector (y)
     - ``xkvec_y``
     - Number
     - -
     - ``0.0``
     - required
     - -
     - -
   * - X-ray k vector (z)
     - ``xkvec_z``
     - Number
     - -
     - ``1.0``
     - required
     - -
     - -
   * - X-ray epsilon (x)
     - ``xepsilon_x``
     - Number
     - -
     - ``1.0``
     - required
     - -
     - -
   * - X-ray epsilon (y)
     - ``xepsilon_y``
     - Number
     - -
     - ``0.0``
     - required
     - -
     - -
   * - X-ray epsilon (z)
     - ``xepsilon_z``
     - Number
     - -
     - ``0.0``
     - required
     - -
     - -
   * - Energy Min
     - ``xemin``
     - Number
     - eV
     - ``-10.0``
     - -
     - -
     - -
   * - Energy Max
     - ``xemax``
     - Number
     - eV
     - ``30.0``
     - -
     - -
     - -
   * - Lorentzian Broadening
     - ``xgamma``
     - Number
     - eV
     - ``0.8``
     - at least 0.001
     - -
     - -
   * - Lanczos Steps
     - ``xniter``
     - Integer
     - -
     - ``2000``
     - at least 100
     - -
     - -
   * - Cut Occupied States
     - ``cut_occ_states``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - r\_paw (dipole)
     - ``r_paw_d``
     - Number
     - -
     - ``2.0``
     - at least 0.1
     - -
     - -
   * - r\_paw (quadrupole)
     - ``r_paw_q``
     - Number
     - -
     - ``2.0``
     - at least 0.1
     - -
     - "Calculation Type" is "XANES Quadrupole"


+++++++++++++++++++++++++++++++++
SCF for X-ray Absorption Spectrum
+++++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (``wospin``) / Collinear magnetic (``collinear``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA-PBE``
     - required
     - LDA (``LDA``) / GGA-PBE (``GGA-PBE``) / GGA-PBEsol (``GGA-PBEsol``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (a-axis)
     - ``kgrid_offset_a``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (b-axis)
     - ``kgrid_offset_b``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid offset (c-axis)
     - ``kgrid_offset_c``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``Gaussian``
     - -
     - Gaussian (``Gaussian``) / Methfessel-Paxton (``MP``) / Fermi-Dirac (``FD``) / Marzari-Vanderbilt (``MV``)
     - -
   * - Smearing Width
     - ``smearing_width``
     - Number
     - Ry
     - ``0.01``
     - 0.001 to 1000.0, required
     - -
     - -
   * - Plane-wave cutoff energy
     - ``ecut_wfc``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Density-potential cutoff energy
     - ``ecut_rho``
     - Number
     - Ry
     - ``0.0``
     - 0.0 to 1000.0, required
     - -
     - -
   * - Effective Screening Medium
     - ``esm``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - ESM Boundary Condition
     - ``esm_bc``
     - Selection
     - -
     - ``bc1``
     - -
     - bc1 (vac-slab-vac) (``bc1``) / bc2 (metal-slab-metal) (``bc2``) / bc3 (vac-slab-metal) (``bc3``)
     - "Effective Screening Medium" is "Enabled"
   * - ESM Electric Field
     - ``esm_efield``
     - Number
     - Ry/a.u.
     - ``0.0``
     - -1000.0 to 1000.0, required
     - -
     - "Effective Screening Medium" is "Enabled" and "ESM Boundary Condition" is "bc2 (metal-slab-metal)"

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Absorber Atom Index
     - ``absorber_atom_index``
     - Integer
     - -
     - ``1``
     - at least 1, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``100``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
     - ``1e-06``
     - at least 0.0
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Diagonalization
     - ``qe_diagonalization``
     - Selection
     - -
     - ``david``
     - required
     - Davidson (``david``) / Conjugate gradient (``cg``)
     - -


++++++++++++++++++++++++++++++++++++
Fixed-Potential Electronic Structure
++++++++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - NSCF k-grid (a-axis)
     - ``qe_dos_kgrid_a``
     - Integer
     - -
     - ``16``
     - at least 1, required
     - -
     - "exchange\_correlation" is not "HSE06"
   * - NSCF k-grid (b-axis)
     - ``qe_dos_kgrid_b``
     - Integer
     - -
     - ``16``
     - at least 1, required
     - -
     - "exchange\_correlation" is not "HSE06"
   * - NSCF k-grid (c-axis)
     - ``qe_dos_kgrid_c``
     - Integer
     - -
     - ``16``
     - at least 1, required
     - -
     - "exchange\_correlation" is not "HSE06"
   * - NSCF k-grid offset (a-axis)
     - ``qe_dos_kgrid_offset_a``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - "exchange\_correlation" is not "HSE06"
   * - NSCF k-grid offset (b-axis)
     - ``qe_dos_kgrid_offset_b``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - "exchange\_correlation" is not "HSE06"
   * - NSCF k-grid offset (c-axis)
     - ``qe_dos_kgrid_offset_c``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - "exchange\_correlation" is not "HSE06"


+++++++++++++++++++++++++++++++++++++++++++
Fixed-Potential Electronic Structure (Band)
+++++++++++++++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Band Calculation Path
     - ``band_kpath``
     - Path specification
     - -
     - ``{"method": "k-auto", "points": [{"label": "Γ", "x": 0.0, "y": 0.0, "z": 0.0, "division": 20}, {"label": "Γ", "x": 1.0, "y": 0.0, "z": 0.0, "division": 20}]}``
     - -
     - -
     - -


+++++++++++++++++++++
Force Constants (q2r)
+++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Acoustic Sum Rule
     - ``zasr``
     - Selection
     - -
     - ``simple``
     - -
     - No (``no``) / Simple (``simple``) / Crystal (``crystal``) / One-dim (``one-dim``) / Zero-dim (``zero-dim``)
     - -


+++++++++++++++++++++++++++++++
Phonon Band Dispersion (matdyn)
+++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Phonon Dispersion Path
     - ``q_kpath``
     - Path specification
     - -
     - ``{"method": "k-auto", "points": [{"label": "Γ", "x": 0.0, "y": 0.0, "z": 0.0, "division": 20}, {"label": "Γ", "x": 1.0, "y": 0.0, "z": 0.0, "division": 20}]}``
     - -
     - -
     - -


+++++++++++++++++++
Phonon DOS (matdyn)
+++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - q-point Grid (a)
     - ``matdyn_nk1``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - q-point Grid (b)
     - ``matdyn_nk2``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - q-point Grid (c)
     - ``matdyn_nk3``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -



#######
RadonPy
#######

+++++++++++++++++++++++++++++++++++++++
QM Geometry Optimization & RESP Charges
+++++++++++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - SMILES (Monomer Repeat Unit)
     - ``radonpy_smiles``
     - Text
     - -
     - -
     - required
     - -
     - -
   * - QM Method
     - ``exchange_correlation``
     - Selection
     - -
     - ``wb97m-d3bj``
     - required
     - ωB97M-D3BJ (Recommended) (``wb97m-d3bj``) / B3LYP-D3BJ (``b3lyp-d3bj``) / HF (Fast) (``hf``) / CAM-B3LYP (``cam-b3lyp``)
     - -


++++++++++++++++++++++++
Polymer Equilibration MD
++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Target Number of Atoms
     - ``radonpy_n_atoms``
     - Integer
     - -
     - ``1000``
     - at least 100, required
     - -
     - -
   * - Classical Force Field Type
     - ``classical_ff_type``
     - Selection
     - -
     - ``GAFF2``
     - required
     - GAFF2 (Recommended) (``GAFF2``) / GAFF2\_mod (``GAFF2_mod``) / GAFF (``GAFF``)
     - -
   * - Number of Polymer Chains
     - ``radonpy_n_chains``
     - Integer
     - -
     - ``10``
     - at least 1, required
     - -
     - -
   * - Polymer Type
     - ``radonpy_polymer_type``
     - Selection
     - -
     - ``homo``
     - required
     - Homopolymer (``homo``)
     - -
   * - Tacticity
     - ``radonpy_tacticity``
     - Selection
     - -
     - ``atactic``
     - required
     - Atactic (``atactic``) / Isotactic (``isotactic``) / Syndiotactic (``syndiotactic``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Temperature
     - ``temperature``
     - Number
     - K
     - ``300.0``
     - at least 0.0, required
     - -
     - -
   * - Pressure
     - ``radonpy_pressure``
     - Number
     - atm
     - ``1.0``
     - at least 0.0, required
     - -
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Equilibration Protocol
     - ``radonpy_eq_protocol``
     - Selection
     - -
     - ``EQ21step``
     - required
     - EQ21step (Larsen compression, reproducible) (``EQ21step``) / Annealing (``Annealing``)
     - -
   * - Random Seed
     - ``radonpy_random_seed``
     - Integer
     - -
     - ``42``
     - at least 0, required
     - -
     - -


++++++++++++++++++++
Solubility Parameter
++++++++++++++++++++

This calculation has no items to enter in "Create Job".

++++++++++++++++++++++++++++
Glass Transition Temperature
++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Temperature Step
     - ``radonpy_tg_temp_step``
     - Number
     - K
     - ``20.0``
     - 1.0 to 35.0, required
     - -
     - -


++++++++++++++++++++
Thermal Conductivity
++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - NEMD Steps
     - ``radonpy_tc_nemd_steps``
     - Integer
     - -
     - ``5000000``
     - at least 100000, required
     - -
     - -
   * - Cell Replication (Heat Flux Axis)
     - ``radonpy_tc_n_replicate``
     - Integer
     - -
     - ``3``
     - at least 1, required
     - -
     - -
   * - Heat Flux Axis
     - ``radonpy_tc_axis``
     - Selection
     - -
     - ``x``
     - required
     - X axis (``x``) / Y axis (``y``) / Z axis (``z``)
     - -


+++++++++++++++++++++++++++++++++++++++
Young's Modulus (Mechanical Properties)
+++++++++++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Strain Rate
     - ``radonpy_elong_strain_rate``
     - Number
     - ε/fs
     - ``5e-06``
     - 1e-07 to 1e-05, required
     - -
     - -
   * - Deformation Axis
     - ``radonpy_elong_deform_axis``
     - Selection
     - -
     - ``x``
     - required
     - X axis (``x``) / Y axis (``y``) / Z axis (``z``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Maximum Strain
     - ``radonpy_elong_max_strain``
     - Number
     - -
     - ``0.5``
     - 0.01 to 2.0, required
     - -
     - -


+++++++++++++++++++++++++++
Complex Dielectric Constant
+++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - AC Electric Field Frequency
     - ``radonpy_dielectric_freq``
     - Number (exponential notation)
     - Hz
     - ``1000000000.0``
     - at least 1.0, required
     - -
     - -
   * - Electric Field Amplitude
     - ``radonpy_dielectric_amplitude``
     - Number
     - V/Å
     - ``0.01``
     - at least 0.0001, required
     - -
     - -



#####
RSDFT
#####

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA_PBE96``
     - required
     - LDA (PZ81) (``LDA_PZ81``) / GGA-PBE (PBE96) (``GGA_PBE96``) / Hybrid (HSE06) (``HYB_HSE06``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - r-grid (a-axis)
     - ``rgrid_a``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (b-axis)
     - ``rgrid_b``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (c-axis)
     - ``rgrid_c``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``mp``
     - -
     - Methfessel-Paxton (``mp``) / Fermi-Dirac (``fd``)
     - -
   * - Electronic Temperature (EKBT)
     - ``smearing_width``
     - Number
     - eV
     - ``0.03``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Methfessel-Paxton Order (KINTEG)
     - ``smearing_order``
     - Integer
     - -
     - ``0``
     - at most 5
     - -
     - "Electronic occupation number smearing" is "Methfessel-Paxton"
   * - Pseudopotential Set
     - ``pseudopotential_set``
     - Selection
     - -
     - ``FHI``
     - required
     - FHI (Fritz-Haber Institute) (``FHI``) / ONCVPSP (Optimized Norm-Conserving) (``ONCVPSP``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Initial Spin Difference (NDSPIN)
     - ``rsdft_dspin``
     - Number
     - -
     - ``0``
     - 0 to 10, required
     - -
     - "Spin" is "Spin-Polarized (Non-degenerate)"
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``300``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Potential)
     - ``scf_convergence_pot``
     - Number (exponential notation)
     - Hartree^2
     - ``1e-15``
     - at least 0.0
     - -
     - -
   * - Convergence Criterion
     - ``rsdft_conv``
     - Selection
     - -
     - ``pot``
     - required
     - Squared Potential Difference (SCFCONV) (``pot``) / Total Energy Difference (ETOTCONV) (``etot``)
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Orbital Occupancy Output Control (OC)
     - ``rsdft_ioctrl``
     - Integer
     - -
     - ``2``
     - at least -1, required
     - -
     - -


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA_PBE96``
     - required
     - LDA (PZ81) (``LDA_PZ81``) / GGA-PBE (PBE96) (``GGA_PBE96``) / Hybrid (HSE06) (``HYB_HSE06``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - r-grid (a-axis)
     - ``rgrid_a``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (b-axis)
     - ``rgrid_b``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (c-axis)
     - ``rgrid_c``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``mp``
     - -
     - Methfessel-Paxton (``mp``) / Fermi-Dirac (``fd``)
     - -
   * - Electronic Temperature (EKBT)
     - ``smearing_width``
     - Number
     - eV
     - ``0.03``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Methfessel-Paxton Order (KINTEG)
     - ``smearing_order``
     - Integer
     - -
     - ``0``
     - at most 5
     - -
     - "Electronic occupation number smearing" is "Methfessel-Paxton"
   * - Pseudopotential Set
     - ``pseudopotential_set``
     - Selection
     - -
     - ``FHI``
     - required
     - FHI (Fritz-Haber Institute) (``FHI``) / ONCVPSP (Optimized Norm-Conserving) (``ONCVPSP``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number (exponential notation)
     - eV/Å
     - ``0.0257``
     - at least 1e-06
     - -
     - -
   * - Initial Spin Difference (NDSPIN)
     - ``rsdft_dspin``
     - Number
     - -
     - ``0``
     - 0 to 10, required
     - -
     - "Spin" is "Spin-Polarized (Non-degenerate)"
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``300``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Potential)
     - ``scf_convergence_pot``
     - Number (exponential notation)
     - Hartree^2
     - ``1e-15``
     - at least 0.0
     - -
     - -
   * - Convergence Criterion
     - ``rsdft_conv``
     - Selection
     - -
     - ``pot``
     - required
     - Squared Potential Difference (SCFCONV) (``pot``) / Total Energy Difference (ETOTCONV) (``etot``)
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Orbital Occupancy Output Control (OC)
     - ``rsdft_ioctrl``
     - Integer
     - -
     - ``2``
     - at least -1, required
     - -
     - -


++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA_PBE96``
     - required
     - LDA (PZ81) (``LDA_PZ81``) / GGA-PBE (PBE96) (``GGA_PBE96``) / Hybrid (HSE06) (``HYB_HSE06``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``4``
     - at least 1, required
     - -
     - -
   * - r-grid (a-axis)
     - ``rgrid_a``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (b-axis)
     - ``rgrid_b``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (c-axis)
     - ``rgrid_c``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``mp``
     - -
     - Methfessel-Paxton (``mp``) / Fermi-Dirac (``fd``)
     - -
   * - Electronic Temperature (EKBT)
     - ``smearing_width``
     - Number
     - eV
     - ``0.03``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Methfessel-Paxton Order (KINTEG)
     - ``smearing_order``
     - Integer
     - -
     - ``0``
     - at most 5
     - -
     - "Electronic occupation number smearing" is "Methfessel-Paxton"
   * - Pseudopotential Set
     - ``pseudopotential_set``
     - Selection
     - -
     - ``FHI``
     - required
     - FHI (Fritz-Haber Institute) (``FHI``) / ONCVPSP (Optimized Norm-Conserving) (``ONCVPSP``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Max Optimization Steps
     - ``opt_max_steps``
     - Integer
     - -
     - ``100``
     - 1 to 2000, required
     - -
     - -
   * - Force Convergence Threshold
     - ``opt_force_convergence``
     - Number (exponential notation)
     - eV/Å
     - ``0.0257``
     - at least 1e-06
     - -
     - -
   * - Initial Spin Difference (NDSPIN)
     - ``rsdft_dspin``
     - Number
     - -
     - ``0``
     - 0 to 10, required
     - -
     - "Spin" is "Spin-Polarized (Non-degenerate)"
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``300``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Potential)
     - ``scf_convergence_pot``
     - Number (exponential notation)
     - Hartree^2
     - ``1e-15``
     - at least 0.0
     - -
     - -
   * - Convergence Criterion
     - ``rsdft_conv``
     - Selection
     - -
     - ``pot``
     - required
     - Squared Potential Difference (SCFCONV) (``pot``) / Total Energy Difference (ETOTCONV) (``etot``)
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Orbital Occupancy Output Control (OC)
     - ``rsdft_ioctrl``
     - Integer
     - -
     - ``2``
     - at least -1, required
     - -
     - -


+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA_PBE96``
     - required
     - LDA (PZ81) (``LDA_PZ81``) / GGA-PBE (PBE96) (``GGA_PBE96``) / Hybrid (HSE06) (``HYB_HSE06``)
     - -
   * - SCF k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - r-grid (a-axis)
     - ``rgrid_a``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (b-axis)
     - ``rgrid_b``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (c-axis)
     - ``rgrid_c``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``mp``
     - -
     - Methfessel-Paxton (``mp``) / Fermi-Dirac (``fd``)
     - -
   * - Electronic Temperature (EKBT)
     - ``smearing_width``
     - Number
     - eV
     - ``0.03``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Methfessel-Paxton Order (KINTEG)
     - ``smearing_order``
     - Integer
     - -
     - ``0``
     - at most 5
     - -
     - "Electronic occupation number smearing" is "Methfessel-Paxton"
   * - Pseudopotential Set
     - ``pseudopotential_set``
     - Selection
     - -
     - ``FHI``
     - required
     - FHI (Fritz-Haber Institute) (``FHI``) / ONCVPSP (Optimized Norm-Conserving) (``ONCVPSP``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Band Calculation Path
     - ``band_kpath``
     - Path specification
     - -
     - ``{"method": "k-auto", "points": [{"label": "Γ", "x": 0.0, "y": 0.0, "z": 0.0, "division": 20}, {"label": "Γ", "x": 1.0, "y": 0.0, "z": 0.0, "division": 20}]}``
     - -
     - -
     - -
   * - Initial Spin Difference (NDSPIN)
     - ``rsdft_dspin``
     - Number
     - -
     - ``0``
     - 0 to 10, required
     - -
     - "Spin" is "Spin-Polarized (Non-degenerate)"
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``300``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Potential)
     - ``scf_convergence_pot``
     - Number (exponential notation)
     - Hartree^2
     - ``1e-15``
     - at least 0.0
     - -
     - -
   * - Convergence Criterion
     - ``rsdft_conv``
     - Selection
     - -
     - ``pot``
     - required
     - Squared Potential Difference (SCFCONV) (``pot``) / Total Energy Difference (ETOTCONV) (``etot``)
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Orbital Occupancy Output Control (OC)
     - ``rsdft_ioctrl``
     - Integer
     - -
     - ``2``
     - at least -1, required
     - -
     - -


+++++++++++++++++
Density of States
+++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA_PBE96``
     - required
     - LDA (PZ81) (``LDA_PZ81``) / GGA-PBE (PBE96) (``GGA_PBE96``) / Hybrid (HSE06) (``HYB_HSE06``)
     - -
   * - SCF k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - SCF k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``8``
     - at least 1, required
     - -
     - -
   * - r-grid (a-axis)
     - ``rgrid_a``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (b-axis)
     - ``rgrid_b``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (c-axis)
     - ``rgrid_c``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``mp``
     - -
     - Methfessel-Paxton (``mp``) / Fermi-Dirac (``fd``)
     - -
   * - Electronic Temperature (EKBT)
     - ``smearing_width``
     - Number
     - eV
     - ``0.03``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Methfessel-Paxton Order (KINTEG)
     - ``smearing_order``
     - Integer
     - -
     - ``0``
     - at most 5
     - -
     - "Electronic occupation number smearing" is "Methfessel-Paxton"
   * - Pseudopotential Set
     - ``pseudopotential_set``
     - Selection
     - -
     - ``FHI``
     - required
     - FHI (Fritz-Haber Institute) (``FHI``) / ONCVPSP (Optimized Norm-Conserving) (``ONCVPSP``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Initial Spin Difference (NDSPIN)
     - ``rsdft_dspin``
     - Number
     - -
     - ``0``
     - 0 to 10, required
     - -
     - "Spin" is "Spin-Polarized (Non-degenerate)"
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``300``
     - 1 to 1000
     - -
     - -
   * - SCF Convergence Threshold (Potential)
     - ``scf_convergence_pot``
     - Number (exponential notation)
     - Hartree^2
     - ``1e-15``
     - at least 0.0
     - -
     - -
   * - Convergence Criterion
     - ``rsdft_conv``
     - Selection
     - -
     - ``pot``
     - required
     - Squared Potential Difference (SCFCONV) (``pot``) / Total Energy Difference (ETOTCONV) (``etot``)
     - -

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Orbital Occupancy Output Control (OC)
     - ``rsdft_ioctrl``
     - Integer
     - -
     - ``2``
     - at least -1, required
     - -
     - -


++++++++++++++++++
Molecular Dynamics
++++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Spin
     - ``spin``
     - Selection
     - -
     - ``wospin``
     - required
     - Non-magnetic (Degenerate) (``wospin``) / Spin-Polarized (Non-degenerate) (``withspin``)
     - -
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``GGA_PBE96``
     - required
     - LDA (PZ81) (``LDA_PZ81``) / GGA-PBE (PBE96) (``GGA_PBE96``) / Hybrid (HSE06) (``HYB_HSE06``)
     - -
   * - k-grid (a-axis)
     - ``kgrid_a``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid (b-axis)
     - ``kgrid_b``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - k-grid (c-axis)
     - ``kgrid_c``
     - Integer
     - -
     - ``2``
     - at least 1, required
     - -
     - -
   * - r-grid (a-axis)
     - ``rgrid_a``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (b-axis)
     - ``rgrid_b``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - r-grid (c-axis)
     - ``rgrid_c``
     - Integer
     - -
     - ``16``
     - at least 1, in steps of 4, required
     - -
     - -
   * - Charge State
     - ``charge_state``
     - Integer
     - e
     - ``0``
     - -
     - -
     - -
   * - Using Symmetry
     - ``symmetry_use``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - van der Waals correction
     - ``vdw``
     - Enabled / Disabled
     - -
     - Disabled
     - -
     - -
     - -
   * - Electronic occupation number smearing
     - ``smearing_method``
     - Selection
     - -
     - ``mp``
     - -
     - Methfessel-Paxton (``mp``) / Fermi-Dirac (``fd``)
     - -
   * - Electronic Temperature (EKBT)
     - ``smearing_width``
     - Number
     - eV
     - ``0.03``
     - 1e-06 to 1000.0, required
     - -
     - -
   * - Methfessel-Paxton Order (KINTEG)
     - ``smearing_order``
     - Integer
     - -
     - ``0``
     - at most 5
     - -
     - "Electronic occupation number smearing" is "Methfessel-Paxton"
   * - Pseudopotential Set
     - ``pseudopotential_set``
     - Selection
     - -
     - ``FHI``
     - required
     - FHI (Fritz-Haber Institute) (``FHI``) / ONCVPSP (Optimized Norm-Conserving) (``ONCVPSP``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - MD Method
     - ``rsdft_md_method``
     - Selection
     - -
     - ``bomd``
     - required
     - BOMD (Born-Oppenheimer) (``bomd``) / CPMD (Car-Parrinello) (``cpmd``)
     - -
   * - Timestep
     - ``timestep``
     - Number
     - fs
     - ``0.5``
     - 0.001 to 10.0, required
     - -
     - -
   * - Number of Steps
     - ``num_steps``
     - Integer
     - -
     - ``2000``
     - at least 1, required
     - -
     - -
   * - Temperature
     - ``temperature``
     - Number
     - K
     - ``300.0``
     - at least 0.0, required
     - -
     - -
   * - Initial Spin Difference (NDSPIN)
     - ``rsdft_dspin``
     - Number
     - -
     - ``0``
     - 0 to 10, required
     - -
     - "Spin" is "Spin-Polarized (Non-degenerate)"
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``300``
     - 1 to 1000
     - -
     - -
   * - Ensemble
     - ``rsdft_ensemble``
     - Selection
     - -
     - ``nvt``
     - required
     - NVE (microcanonical) (``nve``) / NVT (canonical) (``nvt``)
     - -
   * - SCF Convergence Threshold (Potential)
     - ``scf_convergence_pot``
     - Number (exponential notation)
     - Hartree^2
     - ``1e-15``
     - at least 0.0
     - -
     - -
   * - Fictitious Electron Mass
     - ``rsdft_fictmass``
     - Number
     - Hartree
     - ``400.0``
     - at least 0.0, required
     - -
     - "MD Method" is "CPMD (Car-Parrinello)"
   * - Temperature Control for Ions
     - ``rsdft_tcontrol``
     - Selection
     - -
     - ``nose``
     - required
     - NHC (Nosé-Hoover Chain) (``nose``) / Berendsen (``bere``) / Velocity Scaling (``vscl``)
     - "Ensemble" is "NVT (canonical)"
   * - Convergence Criterion
     - ``rsdft_conv``
     - Selection
     - -
     - ``pot``
     - required
     - Squared Potential Difference (SCFCONV) (``pot``) / Total Energy Difference (ETOTCONV) (``etot``)
     - -
   * - NHC Thermostat Frequency
     - ``rsdft_omegan``
     - Number
     - cm⁻¹
     - ``200.0``
     - at least 0.0, required
     - -
     - "Ensemble" is "NVT (canonical)" and "Temperature Control for Ions" is "NHC (Nosé-Hoover Chain)"
   * - Range of Temperature Fluctuation
     - ``rsdft_vsclparam``
     - Number
     - K
     - ``50.0``
     - at least 0.0, required
     - -
     - "Ensemble" is "NVT (canonical)" and "Temperature Control for Ions" is "Velocity Scaling"
   * - Fictitious Kinetic Energy of Electrons
     - ``rsdft_tcontrole``
     - Selection
     - -
     - ``none``
     - required
     - No FKE control (``none``) / NHC (Nosé-Hoover Chain) (``nosee``) / Velocity Scaling (``vscle``)
     - "MD Method" is "CPMD (Car-Parrinello)"
   * - Target FKE (Hartree)
     - ``rsdft_noseeparam1``
     - Number
     - -
     - ``0.004``
     - at least 0.0, required
     - -
     - "MD Method" is "CPMD (Car-Parrinello)" and "Fictitious Kinetic Energy of Electrons" is "NHC (Nosé-Hoover Chain)"
   * - Bath Frequency (cm⁻¹)
     - ``rsdft_noseeparam2``
     - Number
     - -
     - ``1000.0``
     - at least 0.0, required
     - -
     - "MD Method" is "CPMD (Car-Parrinello)" and "Fictitious Kinetic Energy of Electrons" is "NHC (Nosé-Hoover Chain)"
   * - Target FKE (Hartree)
     - ``rsdft_vscleparam1``
     - Number
     - -
     - ``0.004``
     - at least 0.0, required
     - -
     - "MD Method" is "CPMD (Car-Parrinello)" and "Fictitious Kinetic Energy of Electrons" is "Velocity Scaling"
   * - Threshold to Apply Scaling
     - ``rsdft_vscleparam2``
     - Number
     - -
     - ``0.01``
     - at least 0.0, required
     - -
     - "MD Method" is "CPMD (Car-Parrinello)" and "Fictitious Kinetic Energy of Electrons" is "Velocity Scaling"

~~~~~~~~~~~~~~~~~~~~~
Instrument Parameters
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Orbital Occupancy Output Control (OC)
     - ``rsdft_ioctrl``
     - Integer
     - -
     - ``2``
     - at least -1, required
     - -
     - -



######
SPRKKR
######

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~~~~~~~~~~~~
Physical Model
~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Exchange-Correlation Functional
     - ``exchange_correlation``
     - Selection
     - -
     - ``VWN``
     - required
     - VWN (LDA) (``VWN``) / MJW (``MJW``) / VBH (``VBH``) / PBE (GGA) (``PBE``)
     - -

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Site Occupancy
     - ``sprkkr_site_occupancy``
     - Table (site occupancy)
     - -
     - -
     - -
     - -
     - -
   * - Calculation Mode (MODE)
     - ``sprkkr_mode``
     - Selection
     - -
     - ``FREL``
     - required
     - FREL (Fully Relativistic) (``FREL``) / SP-SREL (Scalar Relativistic Spin-Polarized) (``SP-SREL``)
     - -
   * - SCF Convergence Threshold (TOL × 10⁻⁵)
     - ``sprkkr_tol``
     - Number
     - -
     - ``1.0``
     - at least 1e-05, required
     - -
     - -
   * - Num. k-points (NKTAB)
     - ``sprkkr_nktab``
     - Integer
     - -
     - ``300``
     - at least 1, required
     - -
     - -
   * - Mixing Coefficient (MIX)
     - ``sprkkr_mix``
     - Number
     - -
     - ``0.2``
     - 0.0 to 1.0, required
     - -
     - -
   * - Number of Energy Mesh (NE)
     - ``sprkkr_ne``
     - Integer
     - -
     - ``32``
     - at least 1, required
     - -
     - -
   * - Mixing Algorithm (ALG)
     - ``sprkkr_alg``
     - Selection
     - -
     - ``BROYDEN2``
     - required
     - BROYDEN2 (``BROYDEN2``) / TCHEBY (``TCHEBY``)
     - -
   * - Minimum Energy (EMIN) [Ry]
     - ``sprkkr_emin``
     - Number
     - -
     - ``-0.2``
     - required
     - -
     - -
   * - ETA (0 = automatic)
     - ``sprkkr_eta``
     - Number
     - -
     - ``0``
     - at least 0, required
     - -
     - -
   * - Max SCF Iterations
     - ``scf_max_iter``
     - Integer
     - -
     - ``200``
     - 1 to 1000
     - -
     - -
   * - RMAX [a.u.] (used only when ETA > 0)
     - ``sprkkr_rmax``
     - Number
     - -
     - ``6.0``
     - at least 0, required
     - -
     - -
   * - GMAX [a.u.] (used only when ETA > 0)
     - ``sprkkr_gmax``
     - Number
     - -
     - ``6.0``
     - at least 0, required
     - -
     - -
   * - Broyden History (ISTBRY)
     - ``sprkkr_istbry``
     - Integer
     - -
     - ``1``
     - at least 0, required
     - -
     - -
   * - Tchebycheff Order (ITDEPT)
     - ``sprkkr_itdept``
     - Integer
     - -
     - ``40``
     - at least 0, required
     - -
     - -


++++++++++++++++++++++++++++
Exchange Coupling Parameters
++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~
Experimental Parameters
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 16 8 6 12 16 22 22

   * - Name
     - Key
     - Type
     - Unit
     - Default
     - Range / constraints
     - Options
     - Shown when
   * - Calculation Mode (MODE)
     - ``sprkkr_mode``
     - Selection
     - -
     - ``SP-SREL``
     - -
     - SP-SREL (Scalar Relativistic) (``SP-SREL``) / FREL (Fully Relativistic) (``FREL``)
     - -
   * - Number of k points (NKTAB)
     - ``sprkkr_nktab``
     - Integer
     - -
     - ``300``
     - at least 1, required
     - -
     - -
   * - Number of Energy mesh (NE)
     - ``sprkkr_ne``
     - Integer
     - -
     - ``32``
     - at least 1, required
     - -
     - -
   * - Energy minimum (EMIN)
     - ``sprkkr_emin``
     - Number
     - -
     - ``-0.2``
     - -
     - -
     - -
   * - Maximum distance from atomic site (CLURAD)
     - ``sprkkr_clurad``
     - Number
     - -
     - ``2``
     - at least 0.01, required
     - -
     - -
   * - Output couplings from all sites (for per-bond Mag MC, FREL only)
     - ``sprkkr_jxc_all_sites``
     - Selection
     - -
     - ``0``
     - -
     - No (``0``) / Yes (``1``)
     - "Calculation Mode (MODE)" is "FREL (Fully Relativistic)"
   * - k-point integration (FREL only)
     - ``sprkkr_jxc_kmeshsym``
     - Selection
     - -
     - ``2``
     - -
     - Irreducible k points (faster) (``2``) / Full BZ k points (previous) (``0``)
     - "Calculation Mode (MODE)" is "FREL (Fully Relativistic)" and "Output couplings from all sites (for per-bond Mag MC, FREL only)" is not "Yes"


