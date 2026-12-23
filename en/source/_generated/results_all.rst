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

This calculation registers no results shown as a list of values.

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~
NEB (Reaction Path)
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of images
     - ``neb_nimages``
     - Integer
     - -
   * - Saddle point image index
     - ``neb_saddle_index``
     - Integer
     - -
   * - Activation energy (forward)
     - ``neb_barrier_ev``
     - Number
     - eV
   * - Activation energy (backward)
     - ``neb_reverse_barrier_ev``
     - Number
     - eV
   * - Reaction energy (final − initial)
     - ``neb_reaction_energy_ev``
     - Number
     - eV
   * - Converged
     - ``neb_converged``
     - Enabled / Disabled
     - -



#####
FLARE
#####

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.


#######
GROMACS
#######

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++
Classical MD
++++++++++++

This calculation registers no results shown as a list of values.


#####
HybMD
#####

+++++++++++++++++++++++++++++
Machine-Learning Potential MD
+++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++++++
Single-Point SCF
++++++++++++++++

This calculation registers no results shown as a list of values.


######
LAMMPS
######

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++
Classical MD
++++++++++++

This calculation registers no results shown as a list of values.


##########
Quloud-Mag
##########

++++++++++++++++++++
Magnetic Monte Carlo
++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++
LLG Dynamics
++++++++++++

This calculation registers no results shown as a list of values.


######
OpenMX
######

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - SCF convergence (Density)
     - ``scf_convergence_den``
     - Number (exponential notation)
     - bohr^-3
   * - SCF iterations
     - ``scf_num_iter``
     - Integer
     - -
   * - Spin magnetic moment
     - ``openmx_total_spin_moment``
     - Number
     - μB
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - Valence band maximum
     - ``vbm``
     - Number
     - Hartree
   * - Conduction band minimum
     - ``cbm``
     - Number
     - Hartree
   * - Band gap
     - ``band_gap``
     - Number
     - Hartree


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - SCF convergence (Density)
     - ``scf_convergence_den``
     - Number (exponential notation)
     - bohr^-3
   * - SCF iterations (final run)
     - ``scf_num_iter``
     - Integer
     - -
   * - Spin magnetic moment
     - ``openmx_total_spin_moment``
     - Number
     - μB
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~~~
Structure Optimization
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total force
     - ``opt_total_force``
     - Number
     - Hartree/Bohr
   * - Optimization iterations
     - ``opt_num_iter``
     - Integer
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - Valence band maximum
     - ``vbm``
     - Number
     - Hartree
   * - Conduction band minimum
     - ``cbm``
     - Number
     - Hartree
   * - Band gap
     - ``band_gap``
     - Number
     - Hartree


++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - SCF convergence (Density)
     - ``scf_convergence_den``
     - Number (exponential notation)
     - bohr^-3
   * - SCF iterations (final run)
     - ``scf_num_iter``
     - Integer
     - -
   * - Spin magnetic moment
     - ``openmx_total_spin_moment``
     - Number
     - μB
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~~~
Structure Optimization
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total force
     - ``opt_total_force``
     - Number
     - Hartree/Bohr
   * - Optimization iterations
     - ``opt_num_iter``
     - Integer
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - Valence band maximum
     - ``vbm``
     - Number
     - Hartree
   * - Conduction band minimum
     - ``cbm``
     - Number
     - Hartree
   * - Band gap
     - ``band_gap``
     - Number
     - Hartree


+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - SCF convergence (Density)
     - ``scf_convergence_den``
     - Number (exponential notation)
     - bohr^-3
   * - SCF iterations
     - ``scf_num_iter``
     - Integer
     - -
   * - Spin magnetic moment
     - ``openmx_total_spin_moment``
     - Number
     - μB
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s


++++++++++++++
Effective Mass
++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++
Density of States
+++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - SCF convergence (Density)
     - ``scf_convergence_den``
     - Number (exponential notation)
     - bohr^-3
   * - SCF iterations
     - ``scf_num_iter``
     - Integer
     - -
   * - Spin magnetic moment
     - ``openmx_total_spin_moment``
     - Number
     - μB
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - Valence band maximum
     - ``vbm``
     - Number
     - Hartree
   * - Conduction band minimum
     - ``cbm``
     - Number
     - Hartree
   * - Band gap
     - ``band_gap``
     - Number
     - Hartree


++++++++++++++++++
Molecular Dynamics
++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total energy (final MD step)
     - ``total_energy``
     - Number
     - Hartree
   * - SCF convergence (Density)
     - ``scf_convergence_den``
     - Number (exponential notation)
     - bohr^-3
   * - SCF iterations (final MD step)
     - ``scf_num_iter``
     - Integer
     - -
   * - Spin magnetic moment
     - ``openmx_total_spin_moment``
     - Number
     - μB
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s


+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~
NEB (Reaction Path)
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of images
     - ``neb_nimages``
     - Integer
     - -
   * - Saddle point image index
     - ``neb_saddle_index``
     - Integer
     - -
   * - Activation energy (barrier)
     - ``neb_barrier_ev``
     - Number
     - eV


++++++++++++++++++++++++++++
Exchange Coupling Parameters
++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.


####
Psi4
####

++++++++++++++++
Single-Point SCF
++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++++++++++++++++++
Molecular Vibration Analysis
++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.


################
Quantum ESPRESSO
################

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Ry
   * - Smearing contribution (−TS)
     - ``smearing_contribution``
     - Number (exponential notation)
     - Ry
   * - Internal energy U (F+TS)
     - ``internal_energy``
     - Number
     - Ry
   * - SCF convergence (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
   * - SCF iterations
     - ``scf_num_iter``
     - Integer
     - -
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~~~
Structure Optimization
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total force
     - ``opt_total_force``
     - Number
     - Ry/Bohr

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Number of k points
     - ``num_k_points``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - eV
   * - Valence band maximum
     - ``vbm``
     - Number
     - eV
   * - Conduction band minimum
     - ``cbm``
     - Number
     - eV
   * - Band gap
     - ``band_gap``
     - Number
     - eV

~~~~~~~~~~~~~~~~~
Stress / Pressure
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Pressure
     - ``pressure``
     - Number
     - kbar
   * - Stress tensor
     - ``stress_tensor``
     - Number
     - kbar


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Ry
   * - Smearing contribution (−TS)
     - ``smearing_contribution``
     - Number (exponential notation)
     - Ry
   * - Internal energy U (F+TS)
     - ``internal_energy``
     - Number
     - Ry
   * - SCF convergence (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
   * - SCF iterations (final run)
     - ``scf_num_iter``
     - Integer
     - -
   * - SCF runs
     - ``scf_cycle_count``
     - Integer
     - -
   * - Total SCF iterations
     - ``scf_total_num_iter``
     - Integer
     - -
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~~~
Structure Optimization
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total force
     - ``opt_total_force``
     - Number
     - Ry/Bohr
   * - Energy error
     - ``opt_energy_error``
     - Number (exponential notation)
     - Ry
   * - Gradient error
     - ``opt_gradient_error``
     - Number (exponential notation)
     - Ry/Bohr
   * - Optimization iterations
     - ``opt_num_iter``
     - Integer
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Number of k points
     - ``num_k_points``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - eV
   * - Valence band maximum
     - ``vbm``
     - Number
     - eV
   * - Conduction band minimum
     - ``cbm``
     - Number
     - eV
   * - Band gap
     - ``band_gap``
     - Number
     - eV

~~~~~~~~~~~~~~~~~
Stress / Pressure
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Pressure
     - ``pressure``
     - Number
     - kbar
   * - Stress tensor
     - ``stress_tensor``
     - Number
     - kbar


++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Ry
   * - Smearing contribution (−TS)
     - ``smearing_contribution``
     - Number (exponential notation)
     - Ry
   * - Internal energy U (F+TS)
     - ``internal_energy``
     - Number
     - Ry
   * - SCF convergence (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
   * - SCF iterations (final run)
     - ``scf_num_iter``
     - Integer
     - -
   * - SCF runs
     - ``scf_cycle_count``
     - Integer
     - -
   * - Total SCF iterations
     - ``scf_total_num_iter``
     - Integer
     - -
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~~~
Structure Optimization
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total force
     - ``opt_total_force``
     - Number
     - Ry/Bohr
   * - Energy error
     - ``opt_energy_error``
     - Number (exponential notation)
     - Ry
   * - Gradient error
     - ``opt_gradient_error``
     - Number (exponential notation)
     - Ry/Bohr
   * - Optimization iterations
     - ``opt_num_iter``
     - Integer
     - -

~~~~~~~~~~~~~~~~~~~~
Lattice Optimization
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Cell parameters matrix
     - ``cell_parameters_matrix``
     - Number
     - Angstrom
   * - Volume
     - ``volume``
     - Number
     - Ang^3
   * - Density
     - ``lattice_density``
     - Number
     - g/cm^3
   * - Enthalpy
     - ``lattice_enthalpy``
     - Number
     - Ry
   * - Cell gradient error
     - ``lattice_gradient_error``
     - Number (exponential notation)
     - kbar

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Number of k points
     - ``num_k_points``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - eV
   * - Valence band maximum
     - ``vbm``
     - Number
     - eV
   * - Conduction band minimum
     - ``cbm``
     - Number
     - eV
   * - Band gap
     - ``band_gap``
     - Number
     - eV

~~~~~~~~~~~~~~~~~
Stress / Pressure
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Pressure
     - ``pressure``
     - Number
     - kbar
   * - Stress tensor
     - ``stress_tensor``
     - Number
     - kbar


+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

~~~~~
Bands
~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Bands Elapsed Time
     - ``bands_elapsed_time``
     - Number
     - s


++++++++++++++
Effective Mass
++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++++
Electrostatic Potential
+++++++++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++
Density of States
+++++++++++++++++

~~~
DOS
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - DOS Elapsed Time
     - ``dos_elapsed_time``
     - Number
     - s


+++++++++++++++++++++++++++
Projected Density of States
+++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++++++
NEB (Nudged Elastic Band)
+++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~
NEB (Reaction Path)
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Activation energy (forward)
     - ``neb_activation_energy_forward``
     - Number
     - eV
   * - Activation energy (backward)
     - ``neb_activation_energy_backward``
     - Number
     - eV
   * - Path length
     - ``neb_path_length``
     - Number
     - Bohr
   * - Inter-image distance
     - ``neb_inter_image_distance``
     - Number
     - Bohr
   * - Climbing image
     - ``neb_climbing_image``
     - Integer
     - -
   * - Path optimization iterations
     - ``neb_num_iterations``
     - Integer
     - -
   * - NEB elapsed time
     - ``neb_elapsed_time``
     - Number
     - s


++++++
Phonon
++++++

~~~~~~~~~~~~~
Phonon (DFPT)
~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of q-points
     - ``phonon_num_q_points``
     - Integer
     - -
   * - Phonon elapsed time
     - ``phonon_elapsed_time``
     - Number
     - s


++++++++++++++++++++++++++++++++++++
X-ray Absorption Spectrum (XSpectra)
++++++++++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++++++++++++++
SCF for X-ray Absorption Spectrum
+++++++++++++++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Ry
   * - Smearing contribution (−TS)
     - ``smearing_contribution``
     - Number (exponential notation)
     - Ry
   * - Internal energy U (F+TS)
     - ``internal_energy``
     - Number
     - Ry
   * - SCF convergence (Energy)
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Ry
   * - SCF iterations
     - ``scf_num_iter``
     - Integer
     - -
   * - SCF Elapsed Time
     - ``scf_elapsed_time``
     - Number
     - s

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Number of k points
     - ``num_k_points``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - eV
   * - Valence band maximum
     - ``vbm``
     - Number
     - eV
   * - Conduction band minimum
     - ``cbm``
     - Number
     - eV
   * - Band gap
     - ``band_gap``
     - Number
     - eV


++++++++++++++++++++++++++++++++++++
Fixed-Potential Electronic Structure
++++++++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Number of k points
     - ``num_k_points``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - eV
   * - Valence band maximum
     - ``vbm``
     - Number
     - eV
   * - Conduction band minimum
     - ``cbm``
     - Number
     - eV
   * - Band gap
     - ``band_gap``
     - Number
     - eV
   * - NSCF Elapsed Time
     - ``nscf_elapsed_time``
     - Number
     - s


+++++++++++++++++++++++++++++++++++++++++++
Fixed-Potential Electronic Structure (Band)
+++++++++++++++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Number of electrons
     - ``num_electrons``
     - Number
     - -
   * - Number of Kohn-Sham states
     - ``num_kohn_sham_states``
     - Integer
     - -
   * - Number of k points
     - ``num_k_points``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - eV
   * - Valence band maximum
     - ``vbm``
     - Number
     - eV
   * - Conduction band minimum
     - ``cbm``
     - Number
     - eV
   * - Band gap
     - ``band_gap``
     - Number
     - eV
   * - NSCF Elapsed Time
     - ``nscf_elapsed_time``
     - Number
     - s


+++++++++++++++++++++
Force Constants (q2r)
+++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~
Force Constants (q2r)
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - q-space grid points
     - ``q2r_num_q_points``
     - Integer
     - -
   * - q2r elapsed time
     - ``q2r_elapsed_time``
     - Number
     - s


+++++++++++++++++++++++++++++++
Phonon Band Dispersion (matdyn)
+++++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~
Phonon Band Structure
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - matdyn elapsed time
     - ``matdyn_elapsed_time``
     - Number
     - s


+++++++++++++++++++
Phonon DOS (matdyn)
+++++++++++++++++++

~~~~~~~~~~~~~~~~~~~~~~~~
Phonon Density of States
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - matdyn elapsed time
     - ``matdyn_elapsed_time``
     - Number
     - s



#######
RadonPy
#######

+++++++++++++++++++++++++++++++++++++++
QM Geometry Optimization & RESP Charges
+++++++++++++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++++++++++++++
Polymer Equilibration MD
++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++++++++++
Solubility Parameter
++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++++++++++++++++++
Glass Transition Temperature
++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

++++++++++++++++++++
Thermal Conductivity
++++++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++++++++++++++++++++
Young's Modulus (Mechanical Properties)
+++++++++++++++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.

+++++++++++++++++++++++++++
Complex Dielectric Constant
+++++++++++++++++++++++++++

This calculation registers no results shown as a list of values.


#####
RSDFT
#####

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - Error of Total Energy
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Hartree
   * - Exit status
     - ``rsdft_exit_status``
     - Text
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - HOMO-LUMO gap
     - ``rsdft_homo_lumo_gap``
     - Number
     - Hartree
   * - Spin up electrons
     - ``rsdft_spin_up``
     - Number
     - -
   * - Spin down electrons
     - ``rsdft_spin_down``
     - Number
     - -
   * - Spin difference
     - ``rsdft_spin_difference``
     - Number
     - -

~~~~~~~~~~~~~~~~~~~~
Energy Decomposition
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Kinetic Energy
     - ``rsdft_kinetic_energy``
     - Number
     - Hartree
   * - Hartree Energy
     - ``rsdft_hartree_energy``
     - Number
     - Hartree
   * - Exchange-Correlation Energy
     - ``rsdft_xc_energy``
     - Number
     - Hartree
   * - Ewald Energy
     - ``rsdft_ewald_energy``
     - Number
     - Hartree
   * - Local Pseudopotential Energy
     - ``rsdft_local_pp_energy``
     - Number
     - Hartree
   * - Nonlocal Pseudopotential Energy
     - ``rsdft_nonlocal_pp_energy``
     - Number
     - Hartree
   * - Dispersion Energy
     - ``rsdft_vdw_energy``
     - Number
     - Hartree


+++++++++++++++++++++
Geometry Optimization
+++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - Error of Total Energy
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Hartree
   * - Exit status
     - ``rsdft_exit_status``
     - Text
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - HOMO-LUMO gap
     - ``rsdft_homo_lumo_gap``
     - Number
     - Hartree
   * - Spin up electrons
     - ``rsdft_spin_up``
     - Number
     - -
   * - Spin down electrons
     - ``rsdft_spin_down``
     - Number
     - -
   * - Spin difference
     - ``rsdft_spin_difference``
     - Number
     - -

~~~~~~~~~~~~~~~~~~~~
Energy Decomposition
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Kinetic Energy
     - ``rsdft_kinetic_energy``
     - Number
     - Hartree
   * - Hartree Energy
     - ``rsdft_hartree_energy``
     - Number
     - Hartree
   * - Exchange-Correlation Energy
     - ``rsdft_xc_energy``
     - Number
     - Hartree
   * - Ewald Energy
     - ``rsdft_ewald_energy``
     - Number
     - Hartree
   * - Local Pseudopotential Energy
     - ``rsdft_local_pp_energy``
     - Number
     - Hartree
   * - Nonlocal Pseudopotential Energy
     - ``rsdft_nonlocal_pp_energy``
     - Number
     - Hartree
   * - Dispersion Energy
     - ``rsdft_vdw_energy``
     - Number
     - Hartree


++++++++++++++++++++
Lattice Optimization
++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - Error of Total Energy
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Hartree
   * - Exit status
     - ``rsdft_exit_status``
     - Text
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - HOMO-LUMO gap
     - ``rsdft_homo_lumo_gap``
     - Number
     - Hartree
   * - Spin up electrons
     - ``rsdft_spin_up``
     - Number
     - -
   * - Spin down electrons
     - ``rsdft_spin_down``
     - Number
     - -
   * - Spin difference
     - ``rsdft_spin_difference``
     - Number
     - -

~~~~~~~~~~~~~~~~~~~~
Energy Decomposition
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Kinetic Energy
     - ``rsdft_kinetic_energy``
     - Number
     - Hartree
   * - Hartree Energy
     - ``rsdft_hartree_energy``
     - Number
     - Hartree
   * - Exchange-Correlation Energy
     - ``rsdft_xc_energy``
     - Number
     - Hartree
   * - Ewald Energy
     - ``rsdft_ewald_energy``
     - Number
     - Hartree
   * - Local Pseudopotential Energy
     - ``rsdft_local_pp_energy``
     - Number
     - Hartree
   * - Nonlocal Pseudopotential Energy
     - ``rsdft_nonlocal_pp_energy``
     - Number
     - Hartree
   * - Dispersion Energy
     - ``rsdft_vdw_energy``
     - Number
     - Hartree


+++++++++++++++++++++++++
Electronic Band Structure
+++++++++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - Error of Total Energy
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Hartree
   * - Exit status
     - ``rsdft_exit_status``
     - Text
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - HOMO-LUMO gap
     - ``rsdft_homo_lumo_gap``
     - Number
     - Hartree
   * - Band gap
     - ``band_gap``
     - Number
     - Hartree
   * - Spin up electrons
     - ``rsdft_spin_up``
     - Number
     - -
   * - Spin down electrons
     - ``rsdft_spin_down``
     - Number
     - -
   * - Spin difference
     - ``rsdft_spin_difference``
     - Number
     - -

~~~~~~~~~~~~~~~~~~~~
Energy Decomposition
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Kinetic Energy
     - ``rsdft_kinetic_energy``
     - Number
     - Hartree
   * - Hartree Energy
     - ``rsdft_hartree_energy``
     - Number
     - Hartree
   * - Exchange-Correlation Energy
     - ``rsdft_xc_energy``
     - Number
     - Hartree
   * - Ewald Energy
     - ``rsdft_ewald_energy``
     - Number
     - Hartree
   * - Local Pseudopotential Energy
     - ``rsdft_local_pp_energy``
     - Number
     - Hartree
   * - Nonlocal Pseudopotential Energy
     - ``rsdft_nonlocal_pp_energy``
     - Number
     - Hartree
   * - Dispersion Energy
     - ``rsdft_vdw_energy``
     - Number
     - Hartree


+++++++++++++++++
Density of States
+++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - Error of Total Energy
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Hartree
   * - Exit status
     - ``rsdft_exit_status``
     - Text
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - HOMO-LUMO gap
     - ``rsdft_homo_lumo_gap``
     - Number
     - Hartree
   * - Band gap
     - ``band_gap``
     - Number
     - Hartree
   * - Spin up electrons
     - ``rsdft_spin_up``
     - Number
     - -
   * - Spin down electrons
     - ``rsdft_spin_down``
     - Number
     - -
   * - Spin difference
     - ``rsdft_spin_difference``
     - Number
     - -

~~~~~~~~~~~~~~~~~~~~
Energy Decomposition
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Kinetic Energy
     - ``rsdft_kinetic_energy``
     - Number
     - Hartree
   * - Hartree Energy
     - ``rsdft_hartree_energy``
     - Number
     - Hartree
   * - Exchange-Correlation Energy
     - ``rsdft_xc_energy``
     - Number
     - Hartree
   * - Ewald Energy
     - ``rsdft_ewald_energy``
     - Number
     - Hartree
   * - Local Pseudopotential Energy
     - ``rsdft_local_pp_energy``
     - Number
     - Hartree
   * - Nonlocal Pseudopotential Energy
     - ``rsdft_nonlocal_pp_energy``
     - Number
     - Hartree
   * - Dispersion Energy
     - ``rsdft_vdw_energy``
     - Number
     - Hartree


++++++++++++++++++
Molecular Dynamics
++++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Hartree
   * - Error of Total Energy
     - ``scf_convergence_ene``
     - Number (exponential notation)
     - Hartree
   * - Exit status
     - ``rsdft_exit_status``
     - Text
     - -

~~~~~~~~~~~~~~~~~~~~
Electronic Structure
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Hartree
   * - HOMO-LUMO gap
     - ``rsdft_homo_lumo_gap``
     - Number
     - Hartree
   * - Spin up electrons
     - ``rsdft_spin_up``
     - Number
     - -
   * - Spin down electrons
     - ``rsdft_spin_down``
     - Number
     - -
   * - Spin difference
     - ``rsdft_spin_difference``
     - Number
     - -

~~~~~~~~~~~~~~~~~~~~
Energy Decomposition
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Kinetic Energy
     - ``rsdft_kinetic_energy``
     - Number
     - Hartree
   * - Hartree Energy
     - ``rsdft_hartree_energy``
     - Number
     - Hartree
   * - Exchange-Correlation Energy
     - ``rsdft_xc_energy``
     - Number
     - Hartree
   * - Ewald Energy
     - ``rsdft_ewald_energy``
     - Number
     - Hartree
   * - Local Pseudopotential Energy
     - ``rsdft_local_pp_energy``
     - Number
     - Hartree
   * - Nonlocal Pseudopotential Energy
     - ``rsdft_nonlocal_pp_energy``
     - Number
     - Hartree
   * - Dispersion Energy
     - ``rsdft_vdw_energy``
     - Number
     - Hartree

~~~~~~~~~~~~~~~~~~
Molecular Dynamics
~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total MD time
     - ``rsdft_total_md_time``
     - Number
     - fs



######
SPRKKR
######

++++++++++++++++
Single-Point SCF
++++++++++++++++

~~~
SCF
~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Total Energy
     - ``total_energy``
     - Number
     - Ry
   * - SCF iterations
     - ``scf_num_iter``
     - Integer
     - -
   * - Fermi Energy
     - ``fermi_energy``
     - Number
     - Ry
   * - Spin magnetic moment
     - ``sprkkr_mu_spn``
     - Number
     - μB
   * - Orbital magnetic moment
     - ``sprkkr_mu_orb``
     - Number
     - μB


++++++++++++++++++++++++++++
Exchange Coupling Parameters
++++++++++++++++++++++++++++

~~~~~~~~~~~~~~~~~
Exchange coupling
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 30 18 18

   * - Name
     - Key
     - Type
     - Unit
   * - Curie temperature (mean-field approximation)
     - ``sprkkr_curie_temperature``
     - Number
     - K
   * - k points used for tau\_ij (full BZ)
     - ``sprkkr_tauij_nktab``
     - Integer
     - -


