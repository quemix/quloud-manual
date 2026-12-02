==============================
Introduction
==============================

.. note::

   This chapter covers Quloud Ver.7.0.1 (checked on October 6, 2026).

Use Quloud in your browser to run materials simulations, including first-principles
and molecular dynamics calculations, and to store and compare results. Register
an atomic structure as a Material, choose a calculation and run it as a Job,
then save the results you want to keep as a Property of the Material.

This manual explains how to use Quloud. For the theory behind a calculation or
the physical meaning of an input parameter, see the documentation for the
engine that performs the calculation.

------------------------------
How to use this manual
------------------------------

The chapters follow the order in which you typically work.

- Set up your account. See :doc:`signup`, :doc:`signin` and :doc:`invitation`.
- Find a Project, Material, Job or Property. See :doc:`dashboard`.
- Prepare an atomic structure. See :doc:`jobs_and_models_atom`, :doc:`jobdetail` and :doc:`modeling`.
- Create and run a calculation Job. See :doc:`calculation` and :doc:`runjob`.
- Review your results. See :doc:`property`, :doc:`visualization` and :doc:`files`.
- Manage your tenant and its users, and check usage. See :doc:`header`.
- Check the current specifications, limitations and engine-specific notes. See :doc:`specifications`.
- Find changes by version in :doc:`release_notes`.

--------------------------------
System requirements and language
--------------------------------

##############################
Browser
##############################

Use a browser that supports WebGL. Quloud uses WebGL for the Modeler,
the structure viewer, Brillouin zones, isosurfaces and molecular dynamics
animations.

The screenshots in this manual were taken in a Chromium-based browser with
a window width of 1440 px. At narrower widths, lists may show fewer columns.

##############################
Display language
##############################

Quloud supports Japanese and English. Japanese is the default before sign-in, but the
sign-in page can also appear in English. Some forms, including the service application,
always appear in Japanese. After you sign in, Quloud uses your account's
display language. New accounts default to English.

To change the language, open the "Account" menu in the header and choose
"Profile". Click the pencil icon ("Edit profile") and select a display
language. See :doc:`header`.

This edition uses English screen labels. Where a screen appears in Japanese,
the instructions explain the controls in English.

------------------------------
Conventions
------------------------------

- Double quotation marks identify buttons, menu items and tabs, such as "Create Job".
- Monospace type identifies file names, internal keys and code values, such as ``QuloudJob.scf.in`` and ``scf``.
- **Bold** marks details that need particular attention.
- Screenshots show examples. Tenant names, user names, point balances and dates will differ on your screen.

------------------------------
Terms
------------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Term
     - Meaning
   * - Tenant
     - The group covered by a Quloud contract. Every user belongs to a tenant.
       Each tenant has its own point balance, storage limit, contract period and set of available engines.
   * - Role
     - A user's permissions within a tenant. There are two roles, Owner and Member.
       Owners administer the tenant, invite users and monitor usage.
   * - Project
     - A collection of Materials and Jobs. You can share a Project with other users in your tenant.
   * - Material
     - The atomic structure to use in a calculation. Its type is either "Crystal" or "Molecule".
   * - Job
     - A single calculation run. A Job specifies the Material, the input parameters and the computing resources.
   * - Engine
     - The software that performs a calculation, such as Quantum ESPRESSO or OpenMX.
       The field in "Create Job" is labeled "Engine".
   * - Workflow
     - The sequence of steps a Job runs for a given engine and calculation type.
       In "Create Job", select the engine under "Engine" and the calculation type
       under "Workflow". The Ver.7.0.1 overview describes 26 calculation types,
       including single-point self-consistent field (SCF) calculations, geometry
       optimization and electronic band structure. A single Job runs all steps in sequence.
   * - Property
     - A Job result you choose to save with a Material. You can organize Properties into groups for each Material.
   * - Points
     - Units that a tenant spends to run calculations. Open "Usage information" in the header to check the balance and expiration date.

----------------------------------
Available engines and capabilities
----------------------------------

The table lists the calculation capabilities that each engine supports.

.. include:: _generated/engine_matrix.rst

When you create a calculation Job, the fields are labeled "Engine" and
"Workflow". Only combinations with a predefined workflow are available in
"Create Job". The Ver.7.0.1 overview gives a count of **48 combinations**.
See :doc:`specifications` for the current list.

A workflow can run several steps in one Job. For example, the Quantum ESPRESSO
"Electronic Band Structure" workflow runs "Single-Point SCF", then
"Fixed-Potential Electronic Structure (Band)", then "Electronic Band Structure".
A single workflow can also use more than one engine. See :doc:`calculation`
for instructions.

.. note::

   **You can select HybMD only if it is assigned to your tenant.** All tenants
   can select the other engines listed above.

.. note::

   **Psi4 requires a Material of type "Molecule".** Its workflows are unavailable
   for crystal structures.

------------------------------
Engines added in Ver.7.0
------------------------------

See :doc:`specifications` for the available workflows and their steps.
See :doc:`calculation` to create a Job.

.. list-table::
   :header-rows: 1
   :widths: 18 32 50

   * - Engine
     - Main uses
     - What to prepare
   * - GROMACS
     - Geometry optimization and classical molecular dynamics for organic molecular systems
     - Quloud generates the force field, charges and topology from the input structure.
   * - HybMD
     - Molecular dynamics with a machine-learning potential and self-consistent field calculations
     - Specify a pseudopotential file and Core Width for each element in the Material.
   * - RadonPy
     - Density, thermal, mechanical and dielectric properties of polymers
     - Register the Material from a polymer preset so that it contains the required SMILES information.
   * - Psi4
     - Electronic structure calculations, geometry optimization and vibrational analysis for molecules
     - Select a Material of type "Molecule".
