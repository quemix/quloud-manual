==============================
Input/output files and logs
==============================

.. note::

   This chapter covers Quloud Ver.7.0.4 (checked on December 23, 2026).

Use this chapter to identify Job input files, output files and calculation logs for each
engine.


------------------------------
View files
------------------------------

You can find files in two places.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Location
     - Files available
   * - "File" on the Material details screen
     - Files for the Material itself and for Jobs based on that Material.
       Use "Select Job" at the top to switch between them.
       See :doc:`jobdetail`.
   * - "Files" on the Job details screen
     - Files for the selected Job.

Click "Show" to read a text input file in full.
For an output text file larger than 2 MB (2,097,152 bytes), the viewer shows the first and
last 1 MB with a line marking the omitted text.
Click "Download" beside a file to save the entire file.

Click "Batch Download" or click "Download" for a directory to save a ZIP archive.
Check progress in your browser's downloads list. If you see "Other downloads are in progress"
or "Could not start the download", wait a while and try again.

For the calculation log, open "Log" on the Job details screen. See :doc:`runjob`.

.. note::

   **You can edit only input files for Jobs with the status "Registered".**
   Edit the input file before running the Job to use settings that the form does not offer.
   In Ver.7.0, the Material's own files are read-only.

   For a manually edited Psi4 input file, "Run Job" updates only the ``set_num_threads(...)``
   and ``set_memory(...)`` lines
   to match the threads and memory for the run. Your other edits remain in the file.

   **Saving parameters in "Edit Job" regenerates the input file and overwrites
   manual edits.** Finish editing and saving the parameters before you edit the
   input file directly.

.. note::

   **The output file list updates while the Job is running.**
   Keep "Files" open on the Job details screen to refresh the list automatically about every
   20 seconds.
   Each file awaiting transfer shows its name, size and last update time alongside
   the label "実行中" (running). This label appears in Japanese even in the English interface.
   "Show" and "Download" are unavailable until the file arrives.
   You can open the file once the calculation finishes and it appears as a regular file.

   **Automatic updates run only while you are viewing the tab.** Updates pause when you switch
   tabs or are away. Returning to the tab retrieves the latest list.
   For automatic status updates, see :doc:`runjob`.


------------------------------
Quantum ESPRESSO
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
QuloudJob.scf.in
++++++++++++++++++++++++++++++

This file specifies the SCF calculation. The example below shows the input for a Job created
with BaTiO3 as the Material.


**Single-Point SCF, Electronic Band Structure and Density of States**

::

    &control
     calculation = 'scf'
     prefix = 'QuloudJob'
     tstress = .true.
     tprnfor = .true.
     pseudo_dir = './'
     outdir = './work'
     verbosity = 'high'
    /
    &system
     nat = 5
     ntyp = 3
     ecutwfc = 52.0
     ecutrho = 575.0
     ibrav = 0
     tot_charge = 0
     occupations = 'smearing'
     smearing = 'gauss'
     degauss = 0.01
     nspin = 1
    /
    &electrons
     mixing_beta = 0.7
     conv_thr = 1e-10
     electron_maxstep = 100
    /
    ATOMIC_SPECIES
    Ba 137.327 Ba.pbe-spn-rrkjus_psl.1.0.0.UPF
    Ti 47.867 Ti.pbe-spn-rrkjus_psl.1.0.0.UPF
    O 15.999 O.pbe-nl-rrkjus_psl.1.0.0.UPF
    ATOMIC_POSITIONS {crystal}
    Ba 0.5 0.5 0.58254146
    Ti 0.0 0.0 0.1000427
    O 0.0 0.5 0.06422054
    O 0.5 0.0 0.06422054
    O 0.0 0.0 0.54897175
    CELL_PARAMETERS {angstrom}
    3.99037921 0.0 2.443402563455322e-16
    6.417019188399763e-16 3.99037921 2.443402563455322e-16
    0.0 0.0 4.10265539
    K_POINTS {automatic}
    4 4 4 0 0 0

The input parameters have the following meanings.

-   ``&control``

    -   ``calculation`` sets the calculation type. The default is ``'scf'``.
    -   ``prefix`` sets the prefix for input and output file names. The default is
        ``'QuloudJob'``.
    -   ``tstress`` enables the pressure calculation when set to ``.true.`` (the default).
    -   ``tprnfor`` enables the force calculation when set to ``.true.`` (the default).
    -   ``pseudo_dir`` specifies the directory containing the pseudopotential files.
    -   ``outdir`` specifies the directory for input, output and temporary files.
    -   ``verbosity`` controls the amount of log output. The default is ``'high'``.

-   ``&system``

    -   ``nat`` gives the total number of atoms in the model.
    -   ``ntyp`` gives the number of distinct atomic species in the model.
    -   ``ecutwfc`` sets the wavefunction energy cutoff in Ry.
    -   ``ecutrho`` sets the cutoff for charge density and potential in Ry. In the Quloud form, zero means unspecified.
        If you leave both cutoffs unspecified, Quloud uses the highest recommended value among the selected pseudopotentials.
        If you specify only ``ecutwfc``, Quloud sets ``ecutrho`` to four times that value.
    -   ``ibrav`` specifies the Bravais lattice. With the default value of ``0``, specify the
        lattice vectors explicitly in ``CELL_PARAMETERS``.
    -   ``tot_charge`` sets the total charge. Use ``0`` for a neutral model (the default),
        ``+1`` to remove one electron or ``-1`` to add one electron.
    -   ``occupations`` sets the method for counting electronic states. The default is
        ``'smearing'``.
    -   ``smearing`` specifies the smearing method. The default is ``'gauss'``.
    -   ``degauss`` sets the Gaussian smearing width in Ry. The default is ``0.01``.
    -   For ``nspin``, ``1`` (the default) means no spin polarization and ``2`` means collinear spin polarization.
        For noncollinear magnetism, Quloud sets both ``noncolin`` and ``lspinorb`` to true to include spin-orbit coupling.

-   ``&electrons``

    -   ``mixing_beta`` sets the fraction of the electron density from one SCF iteration to
        mix into the next. The default is ``0.7``.
    -   ``conv_thr`` sets the SCF convergence threshold. The calculation converges when the
        energy error falls below this value. The default is 1e-10 Ry.
    -   ``electron_maxstep`` sets the maximum number of SCF iterations. The default is
        ``100``.

-   ``ATOMIC_SPECIES`` lists the element symbol, atomic weight and pseudopotential file name.

-   ``ATOMIC_POSITIONS`` lists the atomic positions. By default, the coordinates are relative
    to the lattice vectors.

-   ``CELL_PARAMETERS`` lists the lattice vectors explicitly when ``ibrav`` is ``0``. The
    default unit is Å.

-   ``K_POINTS`` uses an automatically generated k-point grid by default. The first three
    numbers give the grid dimensions. The last three specify the grid offsets, each ``0`` (no
    offset) by default.


**Geometry Optimization**

::

    &control
     calculation = 'relax'
     prefix = 'QuloudJob'
     tstress = .true.
     tprnfor = .true.
     pseudo_dir = './'
     outdir = './work'
     verbosity = 'high'
     etot_conv_thr = 0.00001
     forc_conv_thr = 0.0001
     nstep = 50
    /
    &system
     nat = 5
     ntyp = 3
     ecutwfc = 52.0
     ecutrho = 575.0
     ibrav = 0
     tot_charge = 0
     occupations = 'smearing'
     smearing = 'gauss'
     degauss = 0.01
     nspin = 1
    /
    &electrons
     mixing_beta = 0.7
     conv_thr = 1e-10
     electron_maxstep = 100
    /
    &ions
    /
    &cell
    /
    ATOMIC_SPECIES
    Ba 137.327 Ba.pbe-spn-rrkjus_psl.1.0.0.UPF
    Ti 47.867 Ti.pbe-spn-rrkjus_psl.1.0.0.UPF
    O 15.999 O.pbe-nl-rrkjus_psl.1.0.0.UPF
    ATOMIC_POSITIONS {crystal}
    Ba 0.5 0.5 0.58254146
    Ti 0.0 0.0 0.1000427
    O 0.0 0.5 0.06422054
    O 0.5 0.0 0.06422054
    O 0.0 0.0 0.54897175
    CELL_PARAMETERS {angstrom}
    3.99037921 0.0 2.443402563455322e-16
    6.417019188399763e-16 3.99037921 2.443402563455322e-16
    0.0 0.0 4.10265539
    K_POINTS {automatic}
    4 4 4 0 0 0

Geometry optimization changes or adds the following settings.

-   ``&control``

    -   ``calculation`` sets the calculation type. The default is ``'relax'``.
    -   ``etot_conv_thr`` sets the threshold for the change in total energy between consecutive steps. This example uses 0.00001 Ry.
    -   ``forc_conv_thr`` sets the force threshold. Every force component on every atom must be smaller in magnitude than this value. This example uses 0.0001 Ry/Bohr.

    Convergence requires both the energy and force criteria to be met.

    -   ``nstep`` limits the number of optimization steps. This example uses ``50``.


**Lattice Optimization**

::

    &control
     calculation = 'vc-relax'
     prefix = 'QuloudJob'
     tstress = .true.
     tprnfor = .true.
     pseudo_dir = './'
     outdir = './work'
     verbosity = 'high'
     etot_conv_thr = 0.00001
     forc_conv_thr = 0.0001
     nstep = 50
    /
    &system
     nat = 5
     ntyp = 3
     ecutwfc = 52.0
     ecutrho = 575.0
     ibrav = 0
     tot_charge = 0
     occupations = 'smearing'
     smearing = 'gauss'
     degauss = 0.01
     nspin = 1
    /
    &electrons
     mixing_beta = 0.7
     conv_thr = 1e-10
     electron_maxstep = 100
    /
    &ions
    /
    &cell
     press = 0.0
     press_conv_thr = 0.5
    /
    ATOMIC_SPECIES
    Ba 137.327 Ba.pbe-spn-rrkjus_psl.1.0.0.UPF
    Ti 47.867 Ti.pbe-spn-rrkjus_psl.1.0.0.UPF
    O 15.999 O.pbe-nl-rrkjus_psl.1.0.0.UPF
    ATOMIC_POSITIONS {crystal}
    Ba 0.5 0.5 0.58254146
    Ti 0.0 0.0 0.1000427
    O 0.0 0.5 0.06422054
    O 0.5 0.0 0.06422054
    O 0.0 0.0 0.54897175
    CELL_PARAMETERS {angstrom}
    3.99037921 0.0 2.443402563455322e-16
    6.417019188399763e-16 3.99037921 2.443402563455322e-16
    0.0 0.0 4.10265539
    K_POINTS {automatic}
    4 4 4 0 0 0

Lattice optimization changes or adds the following settings.

-   ``&control``

    -   ``calculation`` sets the calculation type. The default is ``'vc-relax'``.
    -   ``etot_conv_thr`` sets the threshold for the change in total energy between consecutive steps. This example uses 0.00001 Ry.
    -   ``forc_conv_thr`` sets the force threshold. Every force component on every atom must be smaller in magnitude than this value. This example uses 0.0001 Ry/Bohr.
    -   ``nstep`` limits the number of optimization steps. This example uses ``50``.

-   ``&cell``

    -   ``press`` sets the target pressure on the model during lattice optimization. The
        default is 0.0 kbar.
    -   ``press_conv_thr`` sets the pressure threshold for variable-cell relaxation (``vc-relax``). This example uses 0.5 kbar.

        Convergence also requires both the ``etot_conv_thr`` and ``forc_conv_thr`` criteria to
        be met.


++++++++++++++++++++++++++++++
QuloudJob.nscf.in
++++++++++++++++++++++++++++++

This file uses the potential from the SCF calculation to calculate electronic bands or the
electronic density of states. The examples use BaTiO3 as the Material.


**Electronic Band Structure**

::

    &control
     calculation = 'bands'
     prefix = 'QuloudJob'
     tstress = .true.
     tprnfor = .true.
     pseudo_dir = './'
     outdir = './work'
     verbosity = 'high'
    /
    &system
     nat = 5
     ntyp = 3
     nosym = .true.
     ecutwfc = 52.0
     ecutrho = 575.0
     ibrav = 0
     tot_charge = 0
     occupations = 'smearing'
     smearing = 'gauss'
     degauss = 0.01
     nspin = 1
    /
    &electrons
     mixing_beta = 0.7
     conv_thr = 1e-10
     electron_maxstep = 100
    /
    ATOMIC_SPECIES
    Ba 137.327 Ba.pbe-spn-rrkjus_psl.1.0.0.UPF
    Ti 47.867 Ti.pbe-spn-rrkjus_psl.1.0.0.UPF
    O 15.999 O.pbe-nl-rrkjus_psl.1.0.0.UPF
    ATOMIC_POSITIONS {crystal}
    Ba 0.5 0.5 0.58254146
    Ti 0.0 0.0 0.1000427
    O 0.0 0.5 0.06422054
    O 0.5 0.0 0.06422054
    O 0.0 0.0 0.54897175
    CELL_PARAMETERS {angstrom}
    3.99037921 0.0 2.443402563455322e-16
    6.417019188399763e-16 3.99037921 2.443402563455322e-16
    0.0 0.0 4.10265539
    K_POINTS {crystal_b}
    12 #auto
    0.0 0.0 0.0 20 !G
    0.0 0.5 0.0 20 !X
    0.5 0.5 0.0 20 !M
    0.0 0.0 0.0 20 !G
    0.0 0.0 0.5 20 !Z
    0.0 0.5 0.5 20 !R
    0.5 0.5 0.5 20 !A
    0.0 0.0 0.5 20 !Z
    0.0 0.5 0.0 20 !X
    0.0 0.5 0.5 20 !R
    0.5 0.5 0.0 20 !M
    0.5 0.5 0.5 20 !A
    #KPT  G  0.0 0.0 0.0 /
    #KPT  A  0.5 0.5 0.5 /
    #KPT  M  0.5 0.5 0.0 /
    #KPT  R  0.0 0.5 0.5 /
    #KPT  X  0.0 0.5 0.0 /
    #KPT  Z  0.0 0.0 0.5 /

The following settings differ from ``QuloudJob.scf.in``.

-   ``&control``

    -   ``calculation`` sets the calculation type. The default is ``'bands'``.

-   ``&system``

    -   ``nosym`` disables symmetrization of both the k-points and the charge density when set
        to ``.true.`` (the default). The calculation uses the k-point list as supplied.

-   ``K_POINTS`` specifies the band path. The example follows G → X → M → G → Z → R → A → Z →
    X → R → M → A. Coordinates are relative to the reciprocal lattice vectors. The number
    after each point gives the number of samples along the segment to the next point. For
    example, ``20`` after the first G gives 20 samples along G → X.


**Density of States**

::

    &control
     calculation = 'nscf'
     prefix = 'QuloudJob'
     tstress = .true.
     tprnfor = .true.
     pseudo_dir = './'
     outdir = './work'
     verbosity = 'high'
    /
    &system
     nat = 5
     ntyp = 3
     ecutwfc = 52.0
     ecutrho = 575.0
     ibrav = 0
     tot_charge = 0
     occupations = 'tetrahedra'
     nspin = 1
    /
    &electrons
     mixing_beta = 0.7
     conv_thr = 1e-10
     electron_maxstep = 100
    /
    ATOMIC_SPECIES
    Ba 137.327 Ba.pbe-spn-rrkjus_psl.1.0.0.UPF
    Ti 47.867 Ti.pbe-spn-rrkjus_psl.1.0.0.UPF
    O 15.999 O.pbe-nl-rrkjus_psl.1.0.0.UPF
    ATOMIC_POSITIONS {crystal}
    Ba 0.5 0.5 0.58254146
    Ti 0.0 0.0 0.1000427
    O 0.0 0.5 0.06422054
    O 0.5 0.0 0.06422054
    O 0.0 0.0 0.54897175
    CELL_PARAMETERS {angstrom}
    3.99037921 0.0 2.443402563455322e-16
    6.417019188399763e-16 3.99037921 2.443402563455322e-16
    0.0 0.0 4.10265539
    K_POINTS {automatic}
    4 4 4 0 0 0

The following settings differ from ``QuloudJob.scf.in``.

-   ``&control``

    -   ``calculation`` sets the calculation type. The default is ``'nscf'``.

-   ``&system``

    -   ``occupations`` sets the method for counting electronic states. The default is
        ``'tetrahedra'``.


++++++++++++++++++++++++++++++
QuloudJob.bands.in
++++++++++++++++++++++++++++++

This is the input file for an electronic band calculation (Electronic Band Structure).

::

    &bands
     outdir = './work'
     prefix='QuloudJob'
     filband='QuloudJob.bands'
    /

The input parameters have the following meanings.

-   ``&bands``

    -   ``outdir`` specifies the directory for input, output and temporary files.
    -   ``prefix`` sets the prefix for input and output file names. The default is
        ``'QuloudJob'``.
    -   ``filband`` names the file for the band calculation results. The default is
        ``'QuloudJob.bands'``.


++++++++++++++++++++++++++++++
QuloudJob.dos.in
++++++++++++++++++++++++++++++

This is the input file for an electronic density of states calculation (Density of States).

::

    &dos
     outdir = './work'
     prefix='QuloudJob'
     fildos='QuloudJob.dos'
    /

The input parameters have the following meanings.

-   ``&dos``

    -   ``outdir`` specifies the directory for input, output and temporary files.
    -   ``prefix`` sets the prefix for input and output file names. The default is
        ``'QuloudJob'``.
    -   ``fildos`` names the file for the density of states results. The default is
        ``'QuloudJob.dos'``.


++++++++++++++++++++++++++++++
neb.in
++++++++++++++++++++++++++++++

This is the input file for an energy barrier calculation with the nudged elastic band (NEB)
method.

::

    BEGIN
    BEGIN_PATH_INPUT
    Si+H1

    &PATH
    string_method = 'neb'
    restart_mode = 'from_scratch'
    nstep_path = 50
    num_of_images = 5
    opt_scheme = 'quick-min'
    CI_scheme = 'no-CI'
    first_last_opt = .false.
    minimum_image = .false.
    temp_req = 0
    ds = 1
    k_min = 0.1
    k_max = 0.1
    path_thr = 0.05
    use_masses = .false.
    use_freezing = .false.
    lfcp = .false.
    /
    END_PATH_INPUT

    BEGIN_ENGINE_INPUT
    &control
    calculation = 'scf'
    prefix = 'QuloudJob'
    tstress = .true.
    tprnfor = .true.
    pseudo_dir = './'
    outdir = './work'
    verbosity = 'high'
    /
    &system
    nat = 9
    ntyp = 2
    ecutwfc = 46.0
    ecutrho = 221.0
    ibrav = 0
    tot_charge = 0
    occupations = 'smearing'
    smearing = 'gauss'
    degauss = 0.01
    nspin = 1
    /
    &electrons
    mixing_beta = 0.7
    conv_thr = 1e-10
    electron_maxstep = 100
    /
    ATOMIC_SPECIES
    Si 28.086 Si.pbe-nl-rrkjus_psl.1.0.0.UPF
    H 1.008 H.pbe-rrkjus_psl.1.0.0.UPF
    CELL_PARAMETERS {angstrom}
    5.44370222 0.0 3.33330624961717e-16
    8.754140838076987e-16 5.44370222 3.33330624961717e-16
    0.0 0.0 5.44370222
    K_POINTS {automatic}
    1 1 1 0 0 0
    BEGIN_POSITIONS
    FIRST_IMAGE
    ATOMIC_POSITIONS {crystal}
    Si 0.5000000000000000 0.5000000000000000 0.5000000000000000
    Si 0.7500000000000000 0.2500000000000000 0.2500000000000000
    Si 0.5000000000000000 0.0000000000000000 0.0000000000000000
    Si 0.7500000000000000 0.7500000000000000 0.7500000000000000
    Si 0.0000000000000000 0.5000000000000000 0.0000000000000000
    Si 0.2500000000000000 0.2500000000000000 0.7500000000000000
    Si 0.0000000000000000 0.0000000000000000 0.5000000000000000
    Si 0.2500000000000000 0.7500000000000000 0.2500000000000000
    H 0.7277860000000000 0.5000000000000000 0.5012250000000000
    LAST_IMAGE
    ATOMIC_POSITIONS {crystal}
    Si 0.5000000000000000 0.5000000000000000 0.5000000000000000
    Si 0.7500000000000000 0.2500000000000000 0.2500000000000000
    Si 0.5000000000000000 0.0000000000000000 0.0000000000000000
    Si 0.7500000000000000 0.7500000000000000 0.7500000000000000
    Si 0.0000000000000000 0.5000000000000000 0.0000000000000000
    Si 0.2500000000000000 0.2500000000000000 0.7500000000000000
    Si 0.0000000000000000 0.0000000000000000 0.5000000000000000
    Si 0.2500000000000000 0.7500000000000000 0.2500000000000000
    H 0.2428220000000000 0.5000000000000000 0.5012250000000000
    END_POSITIONS
    END_ENGINE_INPUT
    END

    &dos
     outdir = './work'
     prefix='QuloudJob'
     fildos='QuloudJob.dos'
    /

The main input parameters are listed below.

-   BEGIN_PATH_INPUT :math:`\sim` END_PATH_INPUT

    -   ``num_of_images`` counts all images, including the initial and final structures.
        The default of five gives three intermediate images.
    -   ``nstep_path`` sets the maximum number of iterations. Set it with "Max Path Optimization Steps" in the form. The default is 50.
    -   ``path_thr`` sets the convergence threshold for the norm of the force perpendicular to the path, in eV/Å. Set it with "Path Convergence Threshold" in the form. The default is 0.05.

-   BEGIN_ENGINE_INPUT :math:`\sim` END_ENGINE_INPUT

    -   Set up the self-consistent energy and force calculations for each image, much as in
        ``QuloudJob.scf.in``.

-   BEGIN_POSITIONS :math:`\sim` END_POSITIONS

    -   ``FIRST_IMAGE`` specifies ``ATOMIC_POSITIONS`` for the initial structure.
    -   ``LAST_IMAGE`` specifies ``ATOMIC_POSITIONS`` for the final structure.


++++++++++++++++++++++++++++++
ph.in
++++++++++++++++++++++++++++++

This is the main phonon input file for ``ph.x``.

::

    &inputph
    prefix = 'QuloudJob'
    outdir = './work'
    niter_ph = 100
    tr2_ph = 1e-12
    alpha_mix(1) = 0.7
    nmix_ph = 4
    verbosity = 'default'
    reduce_io = .false.
    max_seconds = 10000000
    dftd3_hess = 'prefix.hess'
    fildyn = 'matdyn'
    epsil = .false.
    lrpa = .false.
    lnoloc = .false.
    trans = .true.
    lraman = .false.
    eth_rps = 1e-9
    eth_ns = 1e-12
    dek = 0.001
    recover = .false.
    low_directory_check = .false.
    only_init = .false.
    qplot = .false.
    q2d = .false.
    q_in_band_form = .false.
    el_ph_nsigma = 10
    el_ph_sigma = 0.02
    lshift_q = .false.
    zue = .false.
    elop = .false.
    fpol = .false.
    ldisp = .true.
    nogg = .false.
    asr = .false.
    ldiag = .false.
    lqdir = .false.
    search_sym = .true.
    nq1 = 4
    nq2 = 4
    nq3 = 4
    diagonalization = 'david'
    read_dns_bare = .false.
    ldvscf_interpolate = .false.
    start_irr = 1
    start_q = 1
    /

The main parameters are listed below.

- ``nq1``, ``nq2`` and ``nq3`` give the numbers of wavevectors sampled in the Brillouin zone
  for the phonon calculation.


++++++++++++++++++++++++++++++
q2r.in
++++++++++++++++++++++++++++++

This is the input file for ``q2r.x``, which converts phonon data from reciprocal space to real
space.

::

    &input
    fildyn = 'matdyn'
    flfrc = 'matdyn.fc'
    zasr = 'simple'
    /

Specify the input and output file names and how to treat the q = 0 point (``zasr``).


++++++++++++++++++++++++++++++
matdyn_dos.in
++++++++++++++++++++++++++++++

This file configures ``matdyn.x`` for a phonon density of states plot.

::

    &input
    flfrc = 'matdyn.fc'
    asr = 'no'
    dos = .true.
    flfrq = ''
    nk1 = 8
    nk2 = 8
    nk3 = 8
    fldos = 'matdyn.dos'
    /


++++++++++++++++++++++++++++++
matdyn_disp.in
++++++++++++++++++++++++++++++

This file configures ``matdyn.x`` for a phonon band plot.

::

    &input
    flfrc = 'matdyn.fc'
    asr = 'no'
    flfrq = 'matdyn.freq'
    flvec = 'matdyn.modes'
    q_in_band_form = .true.
    /
    2
    0 0 0 20
    0.5 0 0 20


++++++++++++++++++++++++++++++
xspectra.in
++++++++++++++++++++++++++++++

This is the input file for the X-ray absorption calculation with ``xspectra.x``.

::

    &input_xspectra
    calculation = 'xanes_dipole'
    edge = 'K'
    lplus = .false.
    lminus = .false.
    prefix = 'QuloudJob'
    outdir = './work'
    verbosity = 'high'
    xiabs = 1
    xkvec(1) = 1
    xkvec(2) = 0
    xkvec(3) = 0
    xepsilon(1) = 0
    xepsilon(2) = 0
    xepsilon(3) = 1
    xcoordcrys = .false.
    xonly_plot = .false.
    x_save_file = 'xanes.sav'
    xe0 = 10000
    xniter = 50
    xcheck_conv = 5
    xerror = 0.01
    show_status = .false.
    time_limit = 100000000
    restart_mode = 'from_scratch'
    /

    &plot
    xnepoint = 100
    xemax = 10
    xemin = 0
    cut_occ_states = .true.
    terminator = .true.
    gamma_mode = 'constant'
    xgamma = 0.1
    xanes_file = 'xanes.dat'
    /

    &pseudos
    filecore = 'Core.wfc'
    /

    &cut_occ
    cut_ierror = 1e-7
    cut_stepu = 0.01
    cut_stepl = 0.001
    cut_startt = 1
    cut_tinf = 0.000001
    cut_tsup = 100
    cut_desmooth = 0.01
    cut_nmemu = 100000
    cut_nmeml = 100000
    /

    6 6 6 0 0 0


##############################
Output files
##############################


++++++++++++++++++++++++++++++
QuloudJob.scf.out
++++++++++++++++++++++++++++++

The file contains the following output.


**Single-Point SCF, Electronic Band Structure and Density of States**

-   The input read from ``QuloudJob.scf.in``.
-   Total energy at each SCF step and its variation as the calculation converges.


**Geometry Optimization**

-   The input read from ``QuloudJob.scf.in``.
-   Total energy at each SCF step and its variation as the calculation converges.
-   Atomic coordinates, total energy and atomic forces at each geometry optimization step,
    with their variation as the calculation converges.


**Lattice Optimization**

-   The input read from ``QuloudJob.scf.in``.
-   Total energy at each SCF step and its variation as the calculation converges.
-   Lattice vectors, atomic coordinates, total energy, atomic forces and cell pressure at each
    optimization step, with their variation as the calculation converges.


++++++++++++++++++++++++++++++
QuloudJob.nscf.out
++++++++++++++++++++++++++++++

The file contains the following output.


**Electronic Band Structure**

-   The input read from ``QuloudJob.nscf.in``.
-   The energy at each k-point in the band calculation, in eV.


**Density of States**

-   The input read from ``QuloudJob.nscf.in``.
-   The energy at each k-point in the density of states calculation, in eV.


++++++++++++++++++++++++++++++
QuloudJob.bands.out
++++++++++++++++++++++++++++++

Use this file to check whether the Electronic Band Structure Job finished.


++++++++++++++++++++++++++++++
QuloudJob.bands
++++++++++++++++++++++++++++++

This file contains the electronic band calculation results.


++++++++++++++++++++++++++++++
QuloudJob.bands.gnu
++++++++++++++++++++++++++++++

This file contains the data for plotting the electronic band structure.


++++++++++++++++++++++++++++++
QuloudJob.dos.out
++++++++++++++++++++++++++++++

Use this file to check whether the Density of States Job finished.


++++++++++++++++++++++++++++++
QuloudJob.dos
++++++++++++++++++++++++++++++

This file contains the electronic density of states results.


++++++++++++++++++++++++++++++
QuloudJob.dat
++++++++++++++++++++++++++++++

For NEB, this file contains the energy profile.


++++++++++++++++++++++++++++++
QuloudJob.axsf
++++++++++++++++++++++++++++++

For NEB, this file contains the trajectory of the changing structure in XCrySDen format.


++++++++++++++++++++++++++++++
matdyn.freq.gp
++++++++++++++++++++++++++++++

This file contains the data for plotting the phonon bands.


++++++++++++++++++++++++++++++
matdyn.dos
++++++++++++++++++++++++++++++

This file contains the data for plotting the phonon density of states.


++++++++++++++++++++++++++++++
xanes.dat
++++++++++++++++++++++++++++++

This file contains the X-Spectra calculation results.


##############################
Log
##############################

Quantum ESPRESSO writes very little to the log. To follow the calculation, check the
``.out`` files, such as ``QuloudJob.scf.out``.


------------------------------
OpenMX
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
openmx.in
++++++++++++++++++++++++++++++

The following example shows a file created for a Job with BaTiO3 as its Material.


**Single-Point SCF**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 

The input parameters have the following meanings.

-   File Name

    -   ``System.CurrrentDirectory`` specifies the output directory. The default is ``./``.
    -   ``System.Name`` specifies the output file name. The default is ``QuloudJob``.
    -   ``DATA.PATH`` specifies the path to the VPS and PAO directories. The default is
        ``/usr/local/rsdft/DFT_DATA19``.

-   Definition of Atomic Species

    -   ``Species.Number`` specifies the number of atomic species in the model.
    -   ``Definition.of.Atomic.Species`` defines the atomic species used in the model.

        Begin the block with ``<Definition.of.Atomic.Species`` and end it with
        ``Definition.of.Atomic.Species>``.

        Column 1 names the species. Use this name when specifying coordinates in
        ``Atoms.SpeciesAndCoordinates``.

        Column 2 gives the pseudoatomic basis file name without its extension and specifies
        the numbers of primitive and contracted basis functions. Place the file in
        ``DFT_DATA19/PAO``. In the Ba example, ``Ba10.0`` in ``Ba10.0-s3p2d2`` is the file
        name. The shorthand ``s3`` stands for ``s3>3``. Three primitive s orbitals yield three
        optimized orbitals without contraction. Likewise, ``p2`` and ``d2`` stand for ``p2>2``
        and ``d2>2``. The full specification is ``Ba10.0-s3>3p2>2d2>2``.

        Column 3 gives the pseudopotential file name without its extension. Place this file in
        ``DFT_DATA19/VPS``.

-   Atoms

    -   ``Atoms.Number`` specifies the total number of atoms in the model.
    -   ``Atoms.SpeciesAndCoordinates.Unit`` specifies the coordinate units. The default,
        ``FRAC``, gives fractional coordinates relative to the lattice vectors a, b and c in
        ``Atoms.UnitVectors``. Use values from 0.0 to 1.0. OpenMX adjusts out-of-range
        coordinates after reading the input.
    -   ``Atoms.SpeciesAndCoordinates`` specifies atomic coordinates and the electron
        population for each spin.

        Begin the block with ``<Atoms.SpeciesAndCoordinates`` and end it with
        ``Atoms.SpeciesAndCoordinates>``.

        Column 1 gives the sequential number identifying the atom.

        Column 2 gives the species name from column 1 of ``Definition.of.Atomic.Species``.

        Columns 3–5 give the x, y and z coordinates. With ``Atoms.SpeciesAndCoordinates.Unit``
        set to ``FRAC``, these are fractions along a, b and c. Specify values from 0.0 to 1.0.
        OpenMX adjusts values outside this range when it reads the file.

        Columns 6 and 7 set the initial spin-up and spin-down electron populations for each
        atom. Their sum must equal the atom's valence electron count. With LSDA-CA, LSDA-PW or
        GGA-PBE in a spin-polarized calculation, these columns set the initial spin of each
        atom, allowing calculations of ferromagnetic or antiferromagnetic states, for example.
        For valence electron counts, see Tables 1 and 2 in the `OpenMX Ver.3.9 user manual (in Japanese)
        <https://www.openmx-square.org/openmx_man3.9jp/openmx3.9_jp.pdf>`__.

    -   ``Atoms.UnitVectors.Unit`` sets the units for the lattice vectors. The default is
        ``Ang`` (ångströms, Å).

    -   ``Atoms.UnitVectors`` specifies the lattice vectors a, b and c.

        Begin the block with ``<Atoms.UnitVectors`` and end it with ``Atoms.UnitVectors>``.

        Rows 1–3 give a, b and c, respectively.

-   SCF or Electronic System

    -   ``scf.XcType`` sets the exchange-correlation potential. Quloud offers ``LSDA-CA``, the
        Ceperley–Alder local spin density functional, and ``LSDA-PW``, the Perdew–Wang local
        spin density functional obtained by setting the density gradient to zero in its GGA
        form. The third option and default is ``GGA-PBE``, the GGA functional proposed by
        Perdew and colleagues.
    -   ``scf.SpinPolarization`` takes ``ON`` for spin-polarized calculations or ``OFF`` (the
        default) for non-spin-polarized calculations. Use ``OFF`` for LDA in ``scf.XcType``.
        For non-collinear DFT, use ``NC``. See the "Non-collinear DFT" chapter in the `OpenMX
        Ver.3.9 user manual (in Japanese)
        <https://www.openmx-square.org/openmx_man3.9jp/openmx3.9_jp.pdf>`__.
    -   ``scf.ElectronicTemperature`` sets the electronic temperature in K. The default is 300
        K.
    -   ``scf.energycutoff`` sets the cutoff energy in Ry that determines the integration grid
        spacing. OpenMX uses this grid for matrix elements of the difference-density Coulomb
        and exchange-correlation potentials and to solve the Poisson equation by fast Fourier
        transform (FFT).
    -   ``scf.maxIter`` sets the maximum number of SCF iterations. The loop ends at this limit
        even if it has not converged. The default is ``100``.
    -   ``scf.EigenvalueSolver`` selects the eigensolver. The default is ``Band`` (band
        calculation).
    -   ``scf.Kgrid`` sets the dimensions of the uniform k-space mesh that discretizes the
        first Brillouin zone when ``scf.EigenvalueSolver`` is ``Band``. Enter the three counts
        as ``n1 n2 n3``.
    -   ``scf.criterion`` sets the SCF convergence criterion in Hartree. Iteration stops when
        ``dUele < scf.criterion``, where ``dUele`` is the absolute difference in band energy
        between successive iterations. The default is ``1e-10``.
    -   ``scf.system.charge`` sets the amount of hole or electron doping. Positive values add
        holes and negative values add electrons. The default is ``0``.
    -   ``scf.Mixing.Type`` selects the mixing method for generating the electron density (or
        density matrix) for the next SCF iteration. Quloud offers simple mixing (``Simple``)
        and ``RMM-DIISK`` (the default). RMM-DIISK starts with Kerker mixing to achieve
        partial convergence, then switches at the step set by ``scf.Mixing.StartPulay``.
    -   ``scf.Init.Mixing.Weight`` sets the initial density mixing weight. For RMM-DIISK, this
        is the weight for the initial Kerker mixing. The value must be greater than 0 and less
        than 1. The default is ``0.3``.
    -   ``scf.Min.Mixing.Weight`` sets the lower mixing-weight limit for simple and Kerker
        mixing. The default is ``0.001``.
    -   ``scf.Max.Mixing.Weight`` sets the upper mixing-weight limit for simple and Kerker
        mixing. The default is ``0.4``.
    -   ``scf.Mixing.History`` sets how many previous SCF steps RMM-DIISK uses to estimate the
        input density (Hamiltonian) for the next iteration. For example, with a history of 3,
        iteration 6 uses the densities (Hamiltonians) from iterations 5, 4 and 3. The default
        is ``30``.
    -   ``scf.Mixing.StartPulay`` sets the SCF step at which RMM-DIISK starts. Earlier steps
        use Kerker mixing. The default is ``6``.
    -   ``scf.Electric.Field`` applies a uniform external electric field with a sawtooth
        profile. The following setting applies 1.0 GV/m (10⁹ V/m) along the a axis.

        ::

            scf.Electric.Field 1.0 0.0 0.0 # default=0.0 0.0 0.0 (GV/m)

        The sign of the field is defined for its action on an electron. The default is ``0 0
        0``.


**Geometry Optimization**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 
    ### 
    ### Opt
    ###
    MD.Type RF
    MD.maxIter 100
    MD.Opt.criterion 0.00029947
    MD.Opt.StartDIIS 5
    MD.Opt.DIIS.History 3

Geometry optimization adds the following settings.

-   Opt

    -   ``MD.Type`` selects the geometry optimization method. Quloud offers ``Opt`` (steepest
        descent), ``DIIS`` (direct inversion in the iterative subspace), ``BFGS``
        (Broyden–Fletcher–Goldfarb–Shanno), ``RF`` (rational function) and ``EF`` (eigenvector
        following). The default is ``RF``.
    -   ``MD.maxIter`` sets the maximum number of geometry optimization iterations. The
        default is ``100``.
    -   ``MD.Opt.criterion`` sets the geometry convergence threshold. Optimization ends when
        the largest absolute force on an atom falls below this value. The default is
        0.00029947 Hartree/Bohr ("Force Convergence Threshold" of 0.0154 eV/Å in the form).
    -   ``MD.Opt.StartDIIS`` sets the step at which DIIS, BFGS, RF or EF geometry optimization
        begins. Earlier steps use steepest descent. The default is ``5``.
    -   ``MD.Opt.DIIS.History`` sets the number of previous steps used for geometry
        optimization. The default is ``3``.


**Lattice Optimization**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 
    level.of.stdout                   1
    level.of.fileout                  1
    ### 
    ### Lattice Opt
    ###
    MD.Type RFC5
    MD.maxIter 100
    MD.Opt.criterion 0.00029947
    MD.Opt.StartDIIS 5
    MD.Opt.DIIS.History 3

Lattice optimization adds the following settings.

-   Lattice Opt

    -   ``MD.Type`` selects the lattice optimization method. Quloud offers the following
        options.

            -   ``OptC1`` holds the atomic coordinates fixed and optimizes the lattice vectors
                without constraints, using steepest descent.
            -   ``OptC2`` holds the fractional atomic coordinates and initial cell angles fixed.
                Steepest descent optimizes the three lattice vector lengths independently.
            -   ``OptC3`` holds the fractional atomic coordinates and initial cell angles fixed.
                Steepest descent optimizes the lattice vector lengths subject to ``|a1| = |a2| =
                |a3|``.
            -   ``OptC4`` holds the atomic coordinates and initial cell angles fixed. Steepest
                descent optimizes the lattice vector lengths subject to ``|a1| = |a2| ≠
                |a3|``.
            -   ``OptC5`` uses steepest descent to optimize the atomic coordinates and lattice
                vectors together without constraints.
            -   ``RFC5`` optimizes the atomic coordinates and lattice vectors together without
                constraints, using RF, DIIS and BFGS.

        The default is ``RFC5``.

    -   ``MD.maxIter`` sets the maximum number of lattice optimization iterations. The default
        is ``100``.
    -   ``MD.Opt.criterion`` sets the lattice convergence threshold. Optimization ends when
        the largest absolute force on an atom falls below this value. The default is
        0.00029947 Hartree/Bohr ("Force Convergence Threshold" of 0.0154 eV/Å in the form).
    -   ``MD.Opt.StartDIIS`` sets the step at which RF, DIIS or BFGS lattice optimization
        begins. Earlier steps use steepest descent. The default is ``5``.
    -   ``MD.Opt.DIIS.History`` sets the number of previous steps used for lattice
        optimization. The default is ``3``.


**Electronic Band Structure**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 
    ### 
    ### Band
    ###
    Band.dispersion on
    Band.Nkpath 11 #auto
    <Band.kpath
      20 0.0 0.0 0.0   0.0 0.5 0.0 G X
      20 0.0 0.5 0.0   0.5 0.5 0.0 X M
      20 0.5 0.5 0.0   0.0 0.0 0.0 M G
      20 0.0 0.0 0.0   0.0 0.0 0.5 G Z
      20 0.0 0.0 0.5   0.0 0.5 0.5 Z R
      20 0.0 0.5 0.5   0.5 0.5 0.5 R A
      20 0.5 0.5 0.5   0.0 0.0 0.5 A Z
      20 0.0 0.0 0.5   0.0 0.5 0.0 Z X
      20 0.0 0.5 0.0   0.0 0.5 0.5 X R
      20 0.0 0.5 0.5   0.5 0.5 0.0 R M
      20 0.5 0.5 0.0   0.5 0.5 0.5 M A
    Band.kpath>
    #KPT  G  0.0 0.0 0.0 /
    #KPT  A  0.5 0.5 0.5 /
    #KPT  M  0.5 0.5 0.0 /
    #KPT  R  0.0 0.5 0.5 /
    #KPT  X  0.0 0.5 0.0 /
    #KPT  Z  0.0 0.0 0.5 /
    #KPTLABEL   G X M G Z R A Z X R M A  /

An electronic band structure calculation adds the following settings.

-   Band

    -   ``Band.dispersion`` must be ``ON`` to evaluate the band dispersion.
    -   ``Band.Nkpath`` sets the number of path segments for the band dispersion.
    -   ``Band.kpath`` defines the band dispersion path.

        Begin the block with ``<Band.kpath`` and end it with ``Band.kpath>``. Supply one row
        per segment, matching ``Band.Nkpath``.

        Column 1 gives the number of grid points along the segment at which to calculate
        eigenvalues.

        The next two triples, (n1, n2, n3) and (n1′, n2′, n3′), give the starting and ending
        k-points in the first Brillouin zone. Their coordinates are relative to the reciprocal
        lattice vectors computed from ``Atoms.UnitVectors``.

        The last two letter labels name the starting and ending k-points.


**Density of States**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 
    ### 
    ### DOS
    ###
    Dos.fileout on
    Dos.Erange -20 20
    Dos.Kgrid 4 4 4 

An electronic density of states calculation adds the following settings.

-   DOS

    -   ``Dos.fileout`` must be ``ON`` to evaluate the density of states.
    -   ``Dos.Erange`` sets the energy range in eV for the density of states calculation. The
        default is −20 to 20 eV.
    -   ``Dos.Kgrid`` sets the grid dimensions (n1, n2, n3) for sampling the first Brillouin
        zone in the density of states calculation.


**NEB (Nudged Elastic Band)**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    <NEB.Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    NEB.Atoms.SpeciesAndCoordinates>
    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 
    MD.Type NEB
    MD.NEB.Number.Images 3
    MD.NEB.Spring.Const 0.5
    MD.maxIter 100
    MD.Opt.criterion 0.00029947
    MD.Opt.StartDIIS 5
    MD.Opt.DIIS.History 3

An NEB energy barrier calculation adds the following settings.

-   Atoms

    -   ``NEB.Atoms.SpeciesAndCoordinates`` specifies atomic coordinates and spin populations
        for the product. Use the same format as ``Atoms.SpeciesAndCoordinates`` for the
        reactant.

-   Parameters at the end of the file

    -   ``MD.Type`` must be ``NEB`` for an NEB calculation.
    -   ``MD.NEB.Number.Images`` counts only the intermediate images. Quloud's default of five images includes both
        endpoints, so Quloud writes ``3`` to the OpenMX input file.
    -   ``MD.NEB.Spring.Const`` sets the spring constant. The default is ``0.5``.
    -   ``MD.maxIter`` sets the maximum number of energy path optimization iterations. The
        default is ``100``.
    -   ``MD.Opt.criterion`` sets the energy path convergence threshold. Optimization ends
        when the largest absolute force on an atom falls below this value. The default is
        0.00029947 Hartree/Bohr ("Force Convergence Threshold" of 0.0154 eV/Å in the form).
    -   ``MD.Opt.StartDIIS`` sets the step at which hybrid optimization (DIIS + BFGS) starts
        for the energy path. Earlier steps use steepest descent. The default is ``5``.
    -   ``MD.Opt.DIIS.History`` sets the number of previous steps used for energy path
        optimization. The default is ``3``.


**First-Principles MD**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 
    MD.Type NVT_NH
    MD.maxIter 2000
    MD.TimeStep 1
    NH.Mass.HeatBath 20
    <MD.TempControl
      1
      1000 300
    MD.TempControl>
    <MD.InitVelocity
    MD.InitVelocity>

First-principles MD adds the following settings.

-   Parameters at the end of the file

    -   ``MD.Type`` selects the molecular dynamics method. The default is ``NVT_NH`` (NVT
        ensemble MD using the Nosé–Hoover method).
    -   ``MD.maxIter`` sets the maximum number of MD iterations. The default is ``2000``.
    -   ``MD.TimeStep`` sets the time step in fs. The default is 1 fs.
    -   ``NH.Mass.HeatBath`` sets the heat bath mass when ``MD.Type`` is ``NVT_NH``. Its
        dimensions are length squared times mass. Length is in Bohr and mass in unified atomic
        mass units (u), with the principal isotope of carbon assigned a mass of 12.0 u. The
        default is 20 Bohr²·u.
    -   ``MD.TempControl`` sets the temperature of atomic motion for NVT molecular dynamics.
        For ``NVT_NH``, specify it as follows.

        Begin the block with ``<MD.TempControl`` and end it with ``MD.TempControl>``.

        The first number gives the number of temperature rows that follow. The example has one
        row.

        In each subsequent row, give the MD step number in column 1 and the temperature in
        column 2. OpenMX interpolates temperatures linearly between the specified steps.

    -   ``MD.InitVelocity`` can set an initial velocity for each atom in an MD simulation.
        Quloud leaves initial velocities unspecified by default.


**Exchange Coupling Parameters**

::

    #
    #    File Name
    #

    System.CurrrentDirectory ./
    System.Name QuloudJob
    DATA.PATH /usr/local/rsdft/DFT_DATA19

    #
    # Definition of Atomic Species
    #

    Species.Number 3
    <Definition.of.Atomic.Species
     Ba Ba10.0-s3p2d2 Ba_PBE19
     O O6.0-s2p2d1 O_PBE19
     Ti Ti7.0-s3p2d1 Ti_PBE19
    Definition.of.Atomic.Species>

    #
    # Atoms
    #

    Atoms.Number 5
    Atoms.SpeciesAndCoordinates.Unit FRAC
    <Atoms.SpeciesAndCoordinates
     1 Ba 0.5 0.5 0.58254146 5.0 5.0
     2 Ti 0.0 0.0 0.1000427 6.0 6.0
     3 O 0.0 0.5 0.06422054 3.0 3.0
     4 O 0.5 0.0 0.06422054 3.0 3.0
     5 O 0.0 0.0 0.54897175 3.0 3.0
    Atoms.SpeciesAndCoordinates>
    Atoms.UnitVectors.Unit Ang
    <Atoms.UnitVectors
     3.99037921 0.0 2.443402563455322e-16
     6.417019188399763e-16 3.99037921 2.443402563455322e-16
     0.0 0.0 4.10265539
    Atoms.UnitVectors>

    #atomic.orbital Standard 
    ###
    ### SCF or Electronic System
    ###

    scf.XcType GGA-PBE 
    scf.SpinPolarization off 
    scf.ElectronicTemperature  300 
    scf.energycutoff 224.94602771541878 
    # scf.Ngrid 36 36 36 
    scf.maxIter 100 
    scf.EigenvalueSolver band 
    scf.Kgrid 4 4 4 
    scf.criterion 1e-10 
    scf.system.charge 0 
    scf.Mixing.Type rmm-diisk 
    scf.Init.Mixing.Weight 0.3 
    scf.Min.Mixing.Weight 0.001 
    scf.Max.Mixing.Weight 0.4 
    scf.Mixing.History 30 
    scf.Mixing.StartPulay 6 
    scf.Electric.Field 0 0 0 
    HS.fileout  on

An exchange coupling calculation adds the following setting.

-   Parameters at the end of the file

    -   ``HS.fileout`` must be ``ON`` to generate the SCF output file (``scfout``). The
        exchange coupling calculation uses those SCF results.


++++++++++++++++++++++++++++++
jx.config
++++++++++++++++++++++++++++++

This file configures the calculation of exchange coupling parameters.

::

    Flag.PeriodicSum off
    Num.Poles 60
    Num.Kgrid 4 4 4
    Num.ij.pairs 1870
    Bunch.ij.pairs 1870
    <ijpairs.cellid
      1 1 -2 -2 -2
      1 1 -2 -2 -1
      1 1 -2 -2 0
        ...
        ...
      5 5 2 2 0
      5 5 2 2 1
      5 5 2 2 2
    ijpairs.cellid>

The input parameters have the following meanings.

-   ``Flag.PeriodicSum`` sets how the calculation evaluates exchange coupling in bulk systems.
    For the formulas for ``on`` and ``off``, see "Exchange Coupling Parameters" in the `OpenMX
    Ver.3.9 user manual (in Japanese) <https://www.openmx-square.org/openmx_man3.9jp/openmx3.9_jp.pdf>`__.
    For clusters, both settings use the same formula.
-   ``Num.Poles`` sets the number of poles Nₚ in the finite-pole approximation to the Fermi
    function when ``Flag.PeriodicSum`` is ``off``. More poles improve accuracy, but
    calculation time grows in proportion to the number of poles.
-   ``Num.Kgrid`` sets the k-point counts for sampling the first Brillouin zone in bulk
    systems. Use at least as many k-points as in the SCF calculation. Cluster calculations
    consider only the gamma point and ignore this setting.
-   ``Num.ij.pairs`` sets the number of exchange coupling constants J to calculate. It must
    equal the number of rows between ``<ijpairs.cellid`` and ``ijpairs.cellid>``.
-   ``Bunch.ij.pairs`` can reduce memory use when the default requires too much memory to run.
    Set it to at most ``Num.ij.pairs``. Smaller values use less memory but tend to increase
    calculation time.
-   ``ijpairs.cellid`` specifies sites i and j and the cell vector R for the coupling J
    between i in cell 0 and j in cell R. The vector R = l₁a₁ + l₂a₂ + l₃a₃ uses the unit cell
    vectors a₁, a₂ and a₃ from the OpenMX input. Enter the columns in the order i, j, l₁, l₂,
    l₃. In the example, each l ranges from −2 to 2, so the calculation considers sites up to
    two sites away.


##############################
Output files
##############################


++++++++++++++++++++++++++++++
QuloudJob.out
++++++++++++++++++++++++++++++

This file records the SCF and geometry optimization histories, Mulliken charges, total energy
and dipole moment.


++++++++++++++++++++++++++++++
QuloudJob.xyz
++++++++++++++++++++++++++++++

This file contains the final geometry from MD or geometry optimization.


++++++++++++++++++++++++++++++
QuloudJob.bulk.xyz
++++++++++++++++++++++++++++++

With ``scf.EigenvalueSolver=Band``, this file contains atomic coordinates including atoms in
replicated cells.


++++++++++++++++++++++++++++++
QuloudJob.md
++++++++++++++++++++++++++++++

This file contains the atomic coordinates at each MD step.


++++++++++++++++++++++++++++++
QuloudJob.md2
++++++++++++++++++++++++++++++

This file contains the atomic coordinates at the last MD step.


++++++++++++++++++++++++++++++
QuloudJob.cif
++++++++++++++++++++++++++++++

This file contains the initial atomic coordinates in CIF format.


++++++++++++++++++++++++++++++
QuloudJob.ene
++++++++++++++++++++++++++++++

This file records calculated values at each MD step.


++++++++++++++++++++++++++++++
QuloudJob.tden.cube
++++++++++++++++++++++++++++++

This file contains the total electron density in Gaussian cube format.


++++++++++++++++++++++++++++++
QuloudJob.sden.cube
++++++++++++++++++++++++++++++

Spin-polarized calculations with LSDA-CA, LSDA-PW or GGA-PBE write the spin electron density
in Gaussian cube format.


++++++++++++++++++++++++++++++
QuloudJob.dden.cube
++++++++++++++++++++++++++++++

This Gaussian cube file contains the difference in electron density relative to the
superposition of the isolated constituent atoms' densities.


++++++++++++++++++++++++++++++
QuloudJob.v0.cube
++++++++++++++++++++++++++++++

This Gaussian cube file contains the spin-up Kohn–Sham potential excluding the nonlocal
potential.


++++++++++++++++++++++++++++++
QuloudJob.v1.cube
++++++++++++++++++++++++++++++

For a spin-polarized calculation, this Gaussian cube file contains the spin-down Kohn–Sham
potential excluding the nonlocal potential.


++++++++++++++++++++++++++++++
QuloudJob.vhart.cube
++++++++++++++++++++++++++++++

This Gaussian cube file contains the difference Hartree potential arising from the difference
in electron density.


++++++++++++++++++++++++++++++
QuloudJob.Band
++++++++++++++++++++++++++++++

For Electronic Band Structure, OpenMX writes the band dispersion to this file when
``scf.EigenvalueSolver=Band``, ``Band.dispersion`` is on and ``Band.Nkpath`` is greater than zero.


++++++++++++++++++++++++++++++
QuloudJob.Dos.val
++++++++++++++++++++++++++++++

For Density of States with ``Dos.fileout=ON``, this file contains eigenvalues for calculating the
density of states.


++++++++++++++++++++++++++++++
QuloudJob.Dos.vec
++++++++++++++++++++++++++++++

For Density of States with ``Dos.fileout=ON``, this file contains eigenvectors for calculating the
density of states.


++++++++++++++++++++++++++++++
jx.log
++++++++++++++++++++++++++++++

This file contains the results of the exchange coupling calculation.


##############################
Log
##############################

The log reports progress for SCF, geometry optimization and MD calculations. Exchange coupling
calculations write very little to it.


------------------------------
RSDFT
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
rsdft.in
++++++++++++++++++++++++++++++


**Single-Point SCF**

::

    XCTYPE GGA_PBE96 /
    PSSET FHI /
    NGRID 36 36 36 /
    KGRID 4 4 4 /
    EKBT 0.001102471005012568 /
    DITER 300 /
    SCFCONV 1e-15 /
    MPVER  0 /
    KINTEG 0 /
    NSWEEP 10 /
    SWSCF 1 /
    OC 2 /

The input parameters have the following meanings.

-   ``XCTYPE`` sets the exchange-correlation functional. The default is ``GGA_PBE96``.
-   ``PSSET`` sets the pseudopotential type. The default is ``FHI``.
-   ``NGRID`` sets the number of real-space grid divisions along each lattice vector.
-   ``KGRID`` sets the number of k-space grid divisions along each reciprocal lattice vector.
-   ``EKBT`` sets the smearing width in Hartree atomic units for Brillouin zone integration
    with the Methfessel–Paxton method. The default is ``0.001102471005012568``.
-   ``DITER`` sets the maximum number of SCF iterations. The default is ``300``.
-   ``SCFCONV`` sets the SCF convergence criterion. The default is ``1e-15``. For the quantity
    tested, see "3.5.1 Parameter list" in the `RSDFT user guide
    <https://www.rsdft.jp/documents/UserGuide1.5-jp.pdf>`__.
-   ``MPVER`` sets the smearing method. Use ``-1`` for the Fermi–Dirac distribution or ``0``
    (the default) for Methfessel–Paxton.
-   ``KINTEG`` sets the order of the Hermite polynomial expansion of the delta function for
    Methfessel–Paxton Brillouin zone integration. The default is ``0``.
-   ``NSWEEP`` limits the number of sweep iterations. A sweep is an SCF-like calculation with
    the initial potential held fixed to obtain suitable wavefunctions. The default is ``10``.
-   ``SWSCF`` specifies whether to run SCF using the initial atomic coordinates read from
    ``rsdft.atom``. The default is ``1`` (enabled).
-   ``OC`` controls the output of wavefunctions, density and potential. The default is ``2``
    (write density and potential only).


**Geometry Optimization**

::

    XCTYPE GGA_PBE96 /
    PSSET FHI /
    NGRID 36 36 36 /
    KGRID 4 4 4 /
    EKBT 0.001102471005012568 /
    DITER 300 /
    SCFCONV 1e-15 /
    MPVER  0 /
    KINTEG 0 /
    NSWEEP 10 /
    SWSCF 1 /
    SWOPT 7 /
    ATOMOPT1 100 0.000499865 /
    OC 2 /

Geometry optimization adds the following settings.

-   ``SWOPT`` selects the geometry optimization algorithm.
-   ``ATOMOPT1`` controls conjugate-gradient geometry optimization. The first number limits CG
    iterations. The second sets the force convergence criterion in Hartree/Bohr.


**Lattice Optimization**

::

    XCTYPE GGA_PBE96 /
    PSSET FHI /
    NGRID 36 36 36 /
    KGRID 4 4 4 /
    EKBT 0.001102471005012568 /
    DITER 300 /
    SCFCONV 1e-15 /
    MPVER  0 /
    KINTEG 0 /
    NSWEEP 10 /
    SWSCF 1 /
    SWOPT 7 /
    ATOMOPT1 100 0.000499865 /
    SWOPTLAT 1 /
    OC 2 /

Lattice optimization adds the following settings.

-   ``SWOPT`` selects the geometry optimization algorithm.
-   ``ATOMOPT1`` controls conjugate-gradient geometry optimization. The first number limits CG
    iterations. The second sets the force convergence criterion in Hartree/Bohr.
-   ``SWOPTLAT`` sets the lattice optimization constraints automatically from the atomic
    structure, for example whether to keep lattice vector lengths equal along different
    directions.


**Electronic Band Structure**

::

    XCTYPE GGA_PBE96 /
    PSSET FHI /
    NGRID 36 36 36 /
    KGRID 4 4 4 /
    EKBT 0.001102471005012568 /
    DITER 300 /
    SCFCONV 1e-15 /
    MPVER  0 /
    KINTEG 0 /
    NSWEEP 10 /
    SWSCF 1 /
    SWBAND 1  /

    KPT  G  0.0 0.0 0.0 /
    KPT  A  0.5 0.5 0.5 /
    KPT  M  0.5 0.5 0.0 /
    KPT  R  0.0 0.5 0.5 /
    KPT  X  0.0 0.5 0.0 /
    KPT  Z  0.0 0.0 0.5 /
    KPTLABEL   G X M G Z R A Z X R M A  /
    OC 2 /

An electronic band structure calculation adds the following settings.

-   ``SWBAND`` controls whether to run the band calculation. The default is ``1`` (enabled).
-   ``KPT`` specifies the k-points on the band path. Enter the label in column 1 and the
    coordinates in columns 2–4.
-   ``KPTLABEL`` defines the band path using the labels from ``KPT``.

    Use ``KPTDIVNUM`` to set the spacing along each segment. The following example divides
    each segment into five intervals.

    ::

        KPTDIVNUM 5 5 5 5 5 5 5 5 5 5 5


**Density of States**

::

    XCTYPE GGA_PBE96 /
    PSSET FHI /
    NGRID 36 36 36 /
    KGRID 4 4 4 /
    EKBT 0.001102471005012568 /
    DITER 300 /
    SCFCONV 1e-15 /
    MPVER  0 /
    KINTEG 0 /
    NSWEEP 10 /
    SWSCF 1 /
    SWDOS 1 /
    OC 2 /

An electronic density of states calculation adds the following settings.

-   ``SWDOS`` must be ``1`` to run a density of states calculation.


**First-Principles MD**

::

    XCTYPE GGA_PBE96 /
    PSSET FHI /
    NGRID 36 36 36 /
    KGRID 4 4 4 /
    EKBT 0.001102471005012568 /
    DITER 300 /
    SCFCONV 1e-15 /
    MPVER  0 /
    KINTEG 0 /
    NSWEEP 10 /
    SWSCF 1 /
    SWOPT 3 /
    MDSTEP 2000 /
    MDDT 0.5 /
    MDTEMP 300 /
    MDNHC 200 /
    OC 2 /

First-principles MD changes or adds the following settings.

-   ``SWOPT`` must be ``3`` for molecular dynamics.
-   ``MDSTEP`` sets the number of MD steps. The default is ``2000``.
-   ``MDDT`` sets the duration of one MD step. The default is 0.5 fs.
-   ``MDTEMP`` sets the MD temperature. The default is 300 K.
-   ``MDNHC`` sets the thermostat frequency for Nosé–Hoover chain temperature
    control in MD. The default is 200 cm⁻¹.


++++++++++++++++++++++++++++++
rsdft.atom
++++++++++++++++++++++++++++++

This file supplies the model's atomic structure in CIF format. The example shows the file for
a Job created with BaTiO3 as the Material.

::

    #kpts  4 4 4
    #ecut 200.00000000000003 212.80243269568317
    #n1 33.945197074108506 36
    #n2 33.945197074108506 36
    #n3 34.90030355804292 36
    #ecut_omx 200.00000000000003 212.80243269568317
    #m1 33.945197074108506 36
    #m2 33.945197074108506 36
    #m3 34.90030355804292 36
    # generated using pymatgen
    data_BaTiO3
    _symmetry_space_group_name_H-M   'P 1'
    _cell_length_a   3.99037921
    _cell_length_b   3.99037921
    _cell_length_c   4.10265539
    _cell_angle_alpha   90.00000000
    _cell_angle_beta   90.00000000
    _cell_angle_gamma   90.00000000
    _symmetry_Int_Tables_number   1
    _chemical_formula_structural   BaTiO3
    _chemical_formula_sum   'Ba1 Ti1 O3'
    _cell_volume   65.32709969
    _cell_formula_units_Z   1
    loop_
     _symmetry_equiv_pos_site_id
     _symmetry_equiv_pos_as_xyz
      1  'x, y, z'
    loop_
     _atom_site_type_symbol
     _atom_site_label
     _atom_site_symmetry_multiplicity
     _atom_site_fract_x
     _atom_site_fract_y
     _atom_site_fract_z
     _atom_site_occupancy
      Ba  Ba0  1  0.50000000  0.50000000  0.58254146  1.0
      Ti  Ti1  1  0.00000000  0.00000000  0.10004270  1.0
      O  O2  1  0.00000000  0.50000000  0.06422054  1.0
      O  O3  1  0.50000000  0.00000000  0.06422054  1.0
      O  O4  1  0.00000000  0.00000000  0.54897175  1.0


##############################
Output files
##############################


++++++++++++++++++++++++++++++
scfconv.csv
++++++++++++++++++++++++++++++

This file records the SCF history.


++++++++++++++++++++++++++++++
optconv.csv
++++++++++++++++++++++++++++++

This file records the geometry optimization history.


++++++++++++++++++++++++++++++
band.json
++++++++++++++++++++++++++++++

For Electronic Band Structure, this file contains the data for the band plot. Entries such as
``Band #1`` give energies in Hartree atomic units. The plot's vertical axis shows these
energies after subtracting the Fermi energy (``efermi``) on line 3 of the file.


++++++++++++++++++++++++++++++
dos.json
++++++++++++++++++++++++++++++

For Density of States, this file contains the electronic density of states results. The ``x`` field
gives the horizontal-axis energies in Hartree atomic units.


++++++++++++++++++++++++++++++
info.dat
++++++++++++++++++++++++++++++

First-principles MD writes the following data at each step.

-   Born-Oppenheimer MD

    -   Elapsed time
    -   Total energy
    -   Change in total energy
    -   Total energy (DFT)
    -   Kinetic energy
    -   Heat bath energy
    -   Temperature
    -   Sum of the eigenvalues of the Kohn–Sham equations


-   Car-Parrinello MD

    -   Elapsed time
    -   Total energy
    -   Change in total energy
    -   Total energy (DFT)
    -   Kinetic energy
    -   Fictitious kinetic energy
    -   Heat bath energy
    -   Temperature
    -   Sum of the eigenvalues of the Kohn–Sham equations
    -   Electronic heat bath energy


++++++++++++++++++++++++++++++
TRAJECTORY.cif
++++++++++++++++++++++++++++++

This file contains the Material structure at each first-principles MD step.


++++++++++++++++++++++++++++++
rsdft.atom.out.cif
++++++++++++++++++++++++++++++

This file contains the final Material structure from geometry optimization.


##############################
Log
##############################

The log reports progress for SCF, geometry optimization, electronic band, electronic density
of states and MD calculations.


------------------------------
LAMMPS
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
QuloudJob.lmp
++++++++++++++++++++++++++++++

This file supplies the atomic structure. The example shows the file for a Job created with
BaTiO3 as the Material.

::

    Generated by pymatgen.io.lammps.data.LammpsData

    5  atoms

    3  atom types

    0.000000 3.990379  xlo xhi
    0.000000 3.990379  ylo yhi
    0.000000 4.102655  zlo zhi

    Masses

    1  137.3270
    2   47.8670
    3   15.9994

    Atoms

    1  1 1.995190 1.995190 2.389967
    2  2 0.000000 0.000000 0.410441
    3  3 0.000000 1.995190 0.263475
    4  3 1.995190 0.000000 0.263475
    5  3 0.000000 0.000000 2.252242

Line 2 gives the total number of atoms and line 3 gives the number of atomic species.

The box dimensions start on line 4. For BaTiO3, the box is rectangular. Set each minimum x, y
and z coordinate to 0 and each maximum to the corresponding lattice vector length. The
primitive cell of diamond-structure Si requires a tilted box. Its dimensions are as follows.

    -   a = 3.84 Å
    -   b = 3.84 Å
    -   c = 3.84 Å
    -   α (angle between b and c) = 60°
    -   β (angle between a and c) = 60°
    -   γ (angle between a and b) = 60°

The input file expresses this cell as follows.

::

    0.000000 3.849278  xlo xhi
    0.000000 3.333574  ylo yhi
    0.000000 3.142923  zlo zhi
    1.924639 1.924639 1.111190  xy xz yz

The box dimensions and tilt factors satisfy the following relations.

    -   **a** = (*x*\ :sub:`hi`\ - *x*\ :sub:`lo`\, 0, 0)
    -   **b** = (*xy*, *y*\ :sub:`hi`\ - *y*\ :sub:`lo`\, 0)
    -   **c** = (*xz*, *yz*, *z*\ :sub:`hi`\ - *z*\ :sub:`lo`\)

For details, see the `LAMMPS documentation for create_box
<https://docs.lammps.org/create_box.html>`__.

The ``Masses`` section lists each atom type number and the corresponding atomic weight. In the example, 1 is Ba, 2 is Ti and 3 is O.

The ``Atoms`` section uses the type numbers from ``Masses`` and gives the coordinates of each
atom.


++++++++++++++++++++++++++++++
in.QuloudJob
++++++++++++++++++++++++++++++

This file configures geometry optimization or MD. The example shows the input for a Job
created with BaTiO3 as the Material.


**Geometry Optimization**

::

    #Generated by Quloud
    units metal
    boundary p p p
    atom_style atomic
    read_data QuloudJob.lmp
    replicate 1 1 1
    pair_style chgnet ../../../../../../../../CHGNET
    pair_coeff * * 0.3.0 Ba Ti O
    thermo_style custom step etotal temp density vol press
    thermo 10
    dump 1 all atom 50 QuloudJob.lammpstrj
    fix 1 all box/relax aniso 0.0 vmax 0.001
    minimize 1e-15 0.000001 1000 10000
    write_data QuloudJob.out.lmp

The input parameters have the following meanings.

-   ``units`` selects the unit system. The ``metal`` setting uses the following units.

    -   Molar mass in g/mol (numerically equal to the atomic weight)
    -   Distance in Å
    -   Time in ps
    -   Energy in eV
    -   Velocity in Å/ps
    -   Force in eV/Å
    -   Torque in eV
    -   Temperature in K
    -   Pressure in bar
    -   Viscosity in poise (1 poise = 0.1 Pa·s)
    -   Charge in elementary charges (+1 for a proton, −1 for an electron)
    -   Electric dipole moment in units of charge × Å
    -   Electric field in V/Å
    -   Density in g/cmᵈ, where d is 1 for linear density, 2 for areal density and 3 for
        volume density

-   ``boundary`` specifies the boundary conditions along x, y and z. The default is ``p``
    (periodic).
-   ``atom_style`` specifies which atomic attributes to include, such as charge or angular
    momentum. The default is the basic ``atomic`` style.
-   ``read_data`` names the input data file. The default is ``QuloudJob.lmp``, described
    above.
-   ``replicate`` sets the size of the simulation model. For example, ``2 2 2`` doubles it in
    x, y and z and gives eight times as many atoms. The default is ``1 1 1`` (original size).
-   ``pair_style`` sets the interatomic potential. The default is CHGNet.
-   ``pair_coeff`` specifies the pretrained model version when CHGNet is selected in
    ``pair_style``. The default is ``0.3.0``.
-   ``thermo_style`` selects the thermodynamic output and its format. The example outputs the
    time step, total energy (potential plus kinetic energy), temperature, mass density, volume
    and pressure.
-   ``thermo`` sets the thermodynamic output interval. The example writes data every 10 steps.
-   ``dump`` configures snapshots. The example writes one to ``QuloudJob.lammpstrj`` every 50
    steps.
-   ``fix`` sets the geometry optimization constraints. The example also optimizes cell shape
    and size. It applies anisotropic external pressure with a target of 0.0 and allows a
    maximum fractional volume change of 0.001 per iteration.
-   ``minimize`` sets the geometry optimization stopping criteria. In the example,
    optimization ends when any of the following occurs.

    -   The relative energy change falls below 1e-15.
    -   The force magnitude falls below 0.000001 eV/Å.
    -   The number of optimization iterations reaches 1000.
    -   The number of force evaluations reaches 10000.

-   ``write_data`` names the output data file in text format. The default is
    ``QuloudJob.out.lmp``.


**Classical MD**

::

    #Generated by Quloud
    units metal
    boundary p p p
    atom_style atomic
    read_data QuloudJob.lmp
    replicate 1 1 1
    pair_style chgnet ../../../../../../../../CHGNET
    pair_coeff * * 0.3.0 Ba Ti O
    thermo_style custom step etotal temp density vol press
    thermo 10
    dump 1 all atom 50 QuloudJob.lammpstrj
    velocity all create 300 345678 dist gaussian
    timestep 0.001
    fix 1 all nvt temp 300 300 0.1
    run 3000
    unfix 1
    fix 2 all nvt temp 300 300 0.1
    run 3000
    run 10000
    write_data QuloudJob.out.lmp

Classical MD changes or adds the following settings.

-   ``velocity`` sets the temperature and velocity distribution. The example uses 300 K and a
    Gaussian distribution.
-   ``timestep`` sets the MD time step. The example uses 0.001 ps.
-   ``fix`` configures the MD method and temperature or pressure control. The example uses the
    NVT ensemble, with initial and final temperatures of 300 K and a temperature damping
    parameter of 0.1 ps.
-   ``run`` sets the number of MD steps. The example runs 3000 steps.
-   ``unfix`` ends the MD conditions applied by a ``fix`` command. Here ``unfix 1`` ends the
    simulation under ``fix 1``.

    The example then sets new conditions with ``fix 2`` and runs for 3000 steps, followed by
    10000 steps.


##############################
Output files
##############################

See `Input and output files registered by Quloud`_ at the end of this chapter for this engine's output files.

##############################
Log
##############################

Open "Log" on the Job details screen to view the log. See :doc:`runjob`.

------------------------------
FLARE
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
QuloudJob.yaml
++++++++++++++++++++++++++++++

This file combines settings for on-the-fly machine learning, MD and first-principles
calculations. The example shows the input for a Job created with BaTiO3 as the Material.

::

    dft_calc:
      kwargs:
        command: mpirun -np 1 pw.x -in espresso.pwi > espresso.pwo
        input_data:
          control:
            calculation: scf
            outdir: ./work
            prefix: QuloudJob
            pseudo_dir: ./
            tprnfor: true
            tstress: true
            verbosity: high
          electrons:
            conv_thr: 1.0e-10
            electron_maxstep: 100
            mixing_beta: 0.7
          system:
            degauss: 0.01
            ecutrho: 0
            ecutwfc: 0
            ibrav: 0
            nat: 5
            nspin: 1
            ntyp: 3
            occupations: smearing
            smearing: gauss
            tot_charge: 0
        koffset:
        - 0
        - 0
        - 0
        kpts:
        - 4
        - 4
        - 4
        pseudopotentials:
          Ba: Ba.pbe-spn-rrkjus_psl.1.0.0.UPF
          O: O.pbe-nl-rrkjus_psl.1.0.0.UPF
          Ti: Ti.pbe-spn-rrkjus_psl.1.0.0.UPF
      name: Espresso
    flare_calc:
      cutoff: 5
      descriptors:
      - cutoff_function: quadratic
        lmax: 3
        name: B2
        nmax: 5
        radial_basis: chebyshev
      energy_noise: 0.01
      forces_noise: 0.05
      gp: SGP_Wrapper
      kernels:
      - name: NormalizedDotProduct
        power: 2
        sigma: 2
      max_iterations: 20
      species:
      - 56
      - 22
      - 8
      stress_noise: 0.005
      use_mapping: true
      variance_type: local
    otf:
      dt: 0.001
      force_only: true
      initial_velocity: 800
      max_atoms_added: -1
      md_engine: Langevin
      md_kwargs:
        friction: 0.101805057
        temperature_K: 800
      mode: fresh
      number_of_steps: 2000
      output_name: myotf
      std_tolerance_factor: -0.04
      store_dft_output:
      - - espresso.pwo
      - ./dft_res
      train_hyps:
      - 10
      - inf
      update_style: threshold
      update_threshold: 0.02
      wandb_log: null
      write_model: 4
    supercell:
      file: rsdft.atom
      format: cif
      jitter: 0.0
      replicate:
      - 1
      - 1
      - 1

The input parameters have the following meanings.

-   ``dft_calc``

    -   ``kwargs``

        -   ``command`` gives the command to execute when the Job runs.
        -   ``input_data`` sets first-principles parameters in the same form as a Quantum
            ESPRESSO input file.
        -   ``koffset`` sets the k-point grid offset.
        -   ``kpts`` sets the number of k-points along each grid direction.
        -   ``pseudopotentials`` specifies the pseudopotential files.

    -   ``name`` specifies the ASE calculator for first-principles calculations. The example
        uses ``Espresso`` for Quantum ESPRESSO.

-   ``flare_calc``

    -   ``cutoff`` sets the atomic neighborhood cutoff in Å. Interactions at or beyond this
        distance are ignored.
    -   ``descriptors``

        -   ``cutoff_function`` sets the functional form used to define an atomic
            neighborhood.
        -   ``lmax`` sets the maximum angular momentum for the spherical harmonics that
            describe angular information.
        -   ``name`` names the descriptor.
        -   ``nmax`` sets the number of radial functions.
        -   ``radial_basis`` sets the form of the radial basis functions.

    -   ``energy_noise`` sets the noise level for the probability distribution of energy.
    -   ``forces_noise`` sets the noise level for the probability distribution of forces.
    -   ``gp`` selects the type of Gaussian process.
    -   ``kernels``

        -   ``name`` selects the kernel function.
        -   ``power`` sets the exponent of ``NormalizedDotProduct``. The value must be at most
            2.
        -   ``sigma`` sets the variance.

    -   ``max_iterations`` sets the maximum number of hyperparameter optimization iterations.
    -   ``species`` lists atomic numbers. In this example, Ba is 56, Ti is 22 and O is 8.
    -   ``stress_noise`` sets the noise level for the probability distribution of stress.
    -   ``use_mapping`` writes a coefficients file for LAMMPS when set to ``true``.
    -   ``variance_type`` uses the local energy variance to estimate error when set to
        ``local``.

-   ``otf``

    -   ``dt`` sets the MD time step in ps.
    -   ``force_only`` trains on forces alone when set to ``True``. Set it to ``False`` to
        include energy and stress.
    -   ``initial_velocity`` sets the initial velocity through a temperature in K.
    -   ``max_atoms_added`` limits the number of atoms added to the Gaussian process model
        after a DFT calculation. Use ``-1`` for no limit.
    -   ``md_engine`` selects either ``Langevin`` or ``NPT``.
    -   ``md_kwargs``

        -   ``friction`` sets the friction parameter for Langevin dynamics.
        -   ``temperature_K`` sets the temperature in K.

    -   ``mode`` takes ``fresh`` for a new run or ``restart`` to resume. For a restart, the
        input directory must contain
        ``myotf_checkpt.json`` and the files named by its ``atoms``, ``flare_calc`` and
        ``dft_xyz`` entries.
        Copy these from the previous Job's output. The DFT calculation uses the Quantum
        ESPRESSO settings for the current Job.
    -   ``number_of_steps`` sets the cumulative MD step count. When restarting, enter a
        value greater than the number of steps completed by the previous Job.
    -   ``output_name`` sets the output file name.
    -   ``std_tolerance_factor`` determines when FLARE calls DFT. A call is triggered if the force uncertainty for any atom exceeds the threshold. A negative value sets the threshold to its absolute value.
    -   ``store_dft_output`` specifies the parameters for saving DFT output.
    -   ``train_hyps`` schedules hyperparameter optimization at the specified DFT
        calculations.
    -   With ``update_style`` set to ``threshold``, FLARE uses each atom's uncertainty to select atomic environments for training after a DFT calculation.
    -   ``update_threshold`` sets the uncertainty threshold for adding an atomic environment to the training set in this mode.
    -   ``wandb_log`` can upload log data to a remote WandB server. Quloud does not use this
        feature.
    -   ``write_model`` controls the amount written to logs and files. The recommended value
        is ``4``.

-   ``supercell``

    -   ``file`` names the atomic structure file. This example reads ``rsdft.atom``.
    -   ``format`` sets the structure file format. Use ``cif`` for the example ``rsdft.atom``
        file.
    -   ``jitter`` sets the magnitude of random displacements in Å. Small displacements are
        recommended when starting from a perfect crystal. The Quloud default is 0.0 Å.
    -   ``replicate`` sets the simulation model size. For example, three entries of ``2`` on
        successive lines double the model along x, y and z, giving eight times as many atoms.
        The default is 1 in each direction (original size).


##############################
Output files
##############################

See `Input and output files registered by Quloud`_ at the end of this chapter for this engine's output files.

##############################
Log
##############################

Open "Log" on the Job details screen to view the log. See :doc:`runjob`.

------------------------------
ASE
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
ase.in
++++++++++++++++++++++++++++++


**OPT**

::

    {"mode":"opt","opt":{"fmax":0.05,"ntime":100,"latopt":true},"provider":"7net","model_name":"7net-mf-ompa"}

The input parameters have the following meanings.

-   ``mode`` selects the calculation mode, ``opt`` or ``md``.
-   ``opt``

    -   ``fmax`` sets the force convergence threshold for geometry optimization in eV/Å.
    -   ``ntime`` sets the number of geometry optimization steps.
    -   ``latopt`` enables lattice optimization when set to ``true``.

-   ``provider`` selects the machine-learning potential provider, SevenNet or fairchem.
-   ``model_name`` gives the name of the machine-learning potential model.

**MD**

::

    {"mode":"md","md":{"dtime":0.001,"ntime":2000,"ensemble":"nvt","temperature":300},"provider":"7net","model_name":"7net-mf-ompa"}

The input parameters have the following meanings.

-   ``mode`` selects the calculation mode, ``opt`` or ``md``.
-   ``md``

    -   ``dtime`` sets the MD time step in ps.
    -   ``ntime`` sets the number of MD steps.
    -   ``ensemble`` selects the MD ensemble.
    -   ``temperature`` sets the MD temperature.

-   ``provider`` selects the machine-learning potential provider, SevenNet or fairchem.
-   ``model_name`` gives the name of the machine-learning potential model.


##############################
Output files
##############################


++++++++++++++++++++++++++++++
neb_summary.json
++++++++++++++++++++++++++++++

This file contains the energy profile for an NEB calculation.


++++++++++++++++++++++++++++++
QuloudJob.traj
++++++++++++++++++++++++++++++

This file contains the structural trajectory for an NEB calculation.


##############################
Log
##############################

Open "Log" on the Job details screen to view the log. See :doc:`runjob`.

------------------------------
SPRKKR
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
occupation.dat
++++++++++++++++++++++++++++++

Single-Point SCF uses this file to identify the species at each site in the model and
their fractional occupancies.

::

    {"Ba":1}
    {"Ti":1}
    {"O":1}
    {"O":1}
    {"O":1}


++++++++++++++++++++++++++++++
QuloudJob.pot
++++++++++++++++++++++++++++++

Quloud generates the starting ``QuloudJob.pot`` for Single-Point SCF from the
Material. When you create an Exchange Coupling Parameters Job, select the
preceding SCF Job. Quloud copies its ``QuloudJob.pot_new`` to the new Job
as ``QuloudJob.pot``.


**Single-Point SCF**

The following example shows a starting potential generated by Quloud.

::

    *******************************************************************************
    HEADER      	SPR-KKR potential file, created at 2025-10-24 13:18:50.728285
    *******************************************************************************
    TITLE       	Created by ASE-SPR-KKR wrapper
    SYSTEM      	System: BaTiO3
    PACKAGE     	SPR-KKR
    FORMAT      	 7 (21.05.2007)
    *******************************************************************************
    GLOBAL SYSTEM PARAMETER
    NQ          	5
    NT          	4
    NM          	4
    IREL        	3
    *******************************************************************************
    SCF-INFO
    INFO        	NONE
    SCFSTATUS   	START
    FULLPOT     	F
    BREITINT    	F
    NONMAG      	F
    ORBPOL      	NONE
    EXTFIELD    	F
    BLCOUPL     	F
    BEXT        	0.0
    SEMICORE    	F
    LLOYD       	F
    SCF-ITER    	0
    SCF-MIX     	0.2
    SCF-TOL     	1e-05
    RMSAVV      	999999.0
    RMSAVB      	999999.0
    EF          	999999.0
    VMTZ        	0.7
    *******************************************************************************
    LATTICE
    SYSDIM      	3D
    SYSTYPE     	BULK
    BRAVAIS     	 8 tetragonal primitive 4/mmm D_4h
    ALAT        	7.540723845133523
    A(1)             1.00000000000000       0.00000000000000       0.00000000000000
    A(2)             0.00000000000000       1.00000000000000       0.00000000000000
    A(3)             0.00000000000000       0.00000000000000       1.02813671936708
    *******************************************************************************
    SITES
    CARTESIAN   	T
    BASSCALE    	1.0 1.0 1.0
       IQ                QBAS(X)                QBAS(Y)                QBAS(Z)
        1       0.50000000000000       0.50000000000000       0.59893226557971
        2       0.00000000000000       0.00000000000000       0.10285757337462
        3       0.00000000000000       0.50000000000000       0.06602749531158
        4       0.50000000000000       0.00000000000000       0.06602749531158
        5       0.00000000000000       0.00000000000000       0.56441801407020
    *******************************************************************************
    OCCUPATION
    IQ              IREFQ              IMQ              NOQ        ITOQ CONC
    1                   1                1                1            1 1.0
    2                   2                2                1            2 1.0
    3                   3                3                1            3 1.0
    4                   3                3                1            3 1.0
    5                   4                4                1            4 1.0
    *******************************************************************************
    REFERENCE SYSTEM
    NREF        	4
    IREF                   VREF                 RMTREF
    1                       4.0                    0.0
    2                       4.0                    0.0
    3                       4.0                    0.0
    4                       4.0                    0.0
    *******************************************************************************
    MAGNETISATION DIRECTION
    KMROT       	0
    QMVEC       	0.0 0.0 0.0
    IQ                   MTET_Q                 MPHI_Q
    1                       0.0                    0.0
    2                       0.0                    0.0
    3                       0.0                    0.0
    4                       0.0                    0.0
    5                       0.0                    0.0
    *******************************************************************************
    MESH INFORMATION
    MESH-TYPE   	EXPONENTIAL
       IM             R(1)               DX             JRMT              RMT             JRWS              RWS
        1            1e-06             0.02                0              0.0              721              0.0
        2            1e-06             0.02                0              0.0              721              0.0
        3            1e-06             0.02                0              0.0              721              0.0
        4            1e-06             0.02                0              0.0              721              0.0
    *******************************************************************************
    TYPES
    IT                TXT               ZT            NCORT            NVALT      NSEMCORSHLT
    1                  Ba               56               54                2                0
    2                  Ti               22               18                4                0
    3                   O                8                2                6                0
    4                   O                8                2                6                0

The input parameters have the following meanings.

-   ``HEADER`` gives the file type and creation time.
-   ``TITLE`` identifies the source of the file.
-   ``SYSTEM`` names the system.
-   ``PACKAGE`` identifies the file format and its package.
-   ``FORMAT`` gives the file format version.
-   GLOBAL SYSTEM PARAMETER

    -   ``NQ`` sets the total number of lattice sites.
    -   ``NT`` sets the total number of atom types.
    -   ``NM`` sets the total number of radial meshes.
    -   ``IREL`` identifies the relativistic treatment used to obtain the SCF potential in
        this file.

        -   ``2`` for a scalar-relativistic (``SP-SREL``) potential.
        -   ``3`` for a fully relativistic (``FREL``) potential.

        The initial value is ``3``.

-   SCF-INFO

    -   ``INFO`` contains supplementary information, if available.
    -   ``SCFSTATUS`` gives the SCF status. The initial value is ``START`` because the
        calculation has yet to run.
    -   ``FULLPOT`` indicates whether the calculation used a full potential. The default is
        ``F`` (off).
    -   ``BREITINT`` indicates whether the calculation included the Breit interaction. The
        default is ``F`` (off).
    -   ``NONMAG`` indicates whether the calculation was nonmagnetic. The default is ``F``
        (magnetic).
    -   ``ORBPOL`` indicates whether the calculation included an orbital polarization
        correction. The default is ``NONE``.
    -   ``EXTFIELD`` indicates whether an external magnetic field was applied. The default is
        ``F`` (no field).
    -   ``BEXT`` gives the magnitude of the external magnetic field. The default is ``0.0``.
    -   ``SEMICORE`` indicates whether semicore states received special treatment. The default
        is ``F`` (no special treatment).
    -   ``LLOYD`` indicates whether the calculation used the Lloyd formula. The default is
        ``F`` (off).
    -   ``SCF-ITER`` gives the SCF iteration count so far. It is ``0`` before the calculation
        starts.
    -   ``SCF-MIX`` gives the charge/potential mixing ratio for SCF. The default is ``0.2``.
    -   ``SCF-TOL`` gives the SCF convergence threshold. The default is ``1e-05``.
    -   ``RMSAVV`` gives the root mean square (RMS) error of the potential function V at the
        final iteration of the preceding SCF calculation. Before the error has been evaluated,
        an extremely large dummy value means "undetermined".
    -   ``RMSAVB`` gives the RMS error of the spin-dependent effective magnetic field B at the
        final iteration of the preceding SCF calculation. An extremely large dummy value means
        the error has yet to be evaluated.

        For the definitions of V and B, see section 1.2 of the `SPRKKR user manual
        <https://www.ebert.cup.uni-muenchen.de/index.php/en/repository/SPRKKR/SPRKKR-8.6-Manual/lang,en-gb/>`__.

    -   ``EF`` gives the Fermi level. Before it has been calculated, an extremely large dummy
        value means "undetermined".
    -   ``VMTZ`` gives the position of the new potential-energy zero (muffin-tin zero)
        relative to the original potential reference. The default is ``0.7``.

-   LATTICE

    -   ``SYSDIM`` sets the dimensionality. Use ``3D`` for this three-dimensional model.
    -   ``SYSTYPE`` sets the system type. Use ``BULK`` for this bulk system.
    -   ``BRAVAIS`` identifies the Bravais lattice by number and name. For the corresponding
        numbers, see Table II of the `xband user manual
        <https://www.ebert.cup.uni-muenchen.de/index.php/en/repository/SPRKKR/xband-manual/lang,en-gb/>`__.
    -   ``ALAT`` sets the lattice length scale in Bohr.

        First enter the reference length in ``ALAT`` (7.540723845133523 Bohr here). For
        ``A(1)``, ``A(2)`` and ``A(3)``, enter each component of the three lattice vectors as
        a fraction of that length. The first component of ``A(1)`` is 7.540723845133523 Bohr ×
        1 = 7.540723845133523 Bohr ≈ 3.99 Å. The third component of ``A(3)`` is
        7.540723845133523 Bohr × 1.02813671936708 = 7.75289507579 Bohr ≈ 4.10 Å.

-   SITES

    -   ``CARTESIAN`` takes ``T`` for Cartesian coordinates (the default) and ``F`` for
        fractional coordinates relative to the lattice vectors.
    -   ``BASSCALE`` sets additional scale factors for ``QBAS(X)``, ``QBAS(Y)`` and
        ``QBAS(Z)``. For example, ``2.0 3.0 4.0`` multiplies the respective components by 2, 3
        and 4. The default is ``1.0 1.0 1.0``.
    -   ``IQ`` identifies the lattice site by number.
    -   ``QBAS(X)`` gives the x component of each lattice site position.
    -   ``QBAS(Y)`` gives the y component of each lattice site position.
    -   ``QBAS(Z)`` gives the z component of each lattice site position.

-   OCCUPATION

    -   ``IQ`` identifies the lattice site by number.
    -   ``IREFQ`` identifies the reference system for this lattice site.
    -   ``IMQ`` identifies the radial mesh for this lattice site.
    -   ``NOQ`` gives the number of components at the site. Use ``1`` for single occupancy.
    -   ``ITOQ`` gives the atom type number of the component.
    -   ``CONC`` gives its concentration. Use ``1.0`` for 100%.

-   REFERENCE SYSTEM

    -   ``NREF`` gives the total number of reference systems.
    -   ``IREF`` identifies the reference system by number.

-   MAGNETISATION DIRECTION

    -   ``KMROT`` controls rotation of the magnetization direction.
    -   ``QMVEC`` is the wavevector that sets the period and direction of the spatial rotation
        of the magnetization in the crystal.
    -   ``IQ`` identifies the lattice site by number.
    -   ``MTET_Q`` gives the polar angle θ of the magnetization direction for a zero ``QMVEC``
        vector.
    -   ``MPHI_Q`` gives the azimuthal angle φ of the magnetization direction for a zero
        ``QMVEC`` vector.

-   MESH INFORMATION

    -   ``MESH-TYPE`` sets the radial mesh type. The default is ``EXPONENTIAL``.
    -   ``IM`` identifies the radial mesh by number.
    -   ``R(1)`` gives the innermost radial mesh point, very close to the origin.
    -   ``DX`` gives the logarithmic mesh spacing.
    -   ``JRMT`` identifies the mesh point at the muffin-tin radius.
    -   ``RMT`` gives the muffin-tin radius.
    -   ``JRWS`` identifies the mesh point at the Wigner–Seitz radius.
    -   ``RWS`` gives the Wigner–Seitz radius.

-   TYPES

    -   ``IT`` identifies the atom type by number.
    -   ``TXT`` gives the element symbol.
    -   ``ZT`` gives the atomic number.
    -   ``NCORT`` gives the number of core electrons.
    -   ``NVALT`` gives the number of valence electrons.
    -   ``NSEMCORSHLT`` gives the number of shells treated as semicore.


**Exchange Coupling Parameters**

Quloud uses the potential from the selected SCF Job without modifying its contents.

::

    *******************************************************************************
    HEADER    'SPR-KKR dataset created by KKRSCF    '
    *******************************************************************************
    TITLE     'DOS for SCF-start'
    SYSTEM    System:
    PACKAGE   SPR-KKR   
    FORMAT     9 (18.01.2019)
    *******************************************************************************
    GLOBAL SYSTEM PARAMETER
    NQ                 5
    NT                 4
    NM                 4
    IREL               3
    NSPIN              1
    *******************************************************************************
    SCF-INFO  
    INFO      'SPR-KKR-ASA'
    SCFSTATUS 'CONVERGED '
    FULLPOT   F
    BREITINT  F
    NONMAG    F
    ORBPOL    NONE      
    EXTFIELD  F
    BLCOUPL   F
    BEXT        0.00000000000000E+00
    SEMICORE  F
    LLOYD     F
    NE                32         0
    IBZINT             2
    NKTAB            552
    TETDEPPOT F
    XC-POT    VWN       
    SCF-ALG   BROYDEN2  
    SCF-ITER          19
    SCF-MIX     2.00000000000000E-01
    SCF-TOL     1.00000000000000E-05
    RMSAVV      7.26126299506257E-06
    RMSAVB      4.14572487291295E-14
    EF          7.70078753718801E-01
    VMTZ       -7.41852774518500E-01
    *******************************************************************************
    LATTICE   
    SYSDIM    '3D        '
    SYSTYPE   'BULK                          '
    BRAVAIS            8     tetragonal  primitive      4/mmm  D_4h
    ALAT        7.54072384513352E+00
    A(1)        1.00000000000000E+00  0.00000000000000E+00  0.00000000000000E+00
    A(2)        0.00000000000000E+00  1.00000000000000E+00  0.00000000000000E+00
    A(3)        0.00000000000000E+00  0.00000000000000E+00  1.02813671936708E+00
    *******************************************************************************
    SITES     
    CARTESIAN T
    BASSCALE    1.00000000000000E+00  1.00000000000000E+00  1.00000000000000E+00
            IQ        QBAS(X)               QBAS(Y)               QBAS(Z)
            1  5.00000000000000E-01  5.00000000000000E-01  5.98932265579710E-01
            2  1.00000000000000E+00  1.00000000000000E+00  1.02857573374620E-01
            3  1.00000000000000E+00  5.00000000000000E-01  6.60274953115800E-02
            4  5.00000000000000E-01  1.00000000000000E+00  6.60274953115800E-02
            5  1.00000000000000E+00  1.00000000000000E+00  5.64418014070200E-01
    *******************************************************************************
    OCCUPATION
            IQ     IREFQ       IMQ       NOQ  ITOQ  CONC
            1         1         1         1     1 1.00000
            2         2         2         1     2 1.00000
            3         3         3         1     3 1.00000
            4         3         3         1     3 1.00000
            5         4         4         1     4 1.00000
    *******************************************************************************
    REFERENCE SYSTEM FOR TIGHT BINDING MODE
    NREF               4
        IREF       VREF                  RMTREF
            1  4.00000000000000E+00  0.00000000000000E+00
            2  4.00000000000000E+00  0.00000000000000E+00
            3  4.00000000000000E+00  0.00000000000000E+00
            4  4.00000000000000E+00  0.00000000000000E+00
    *******************************************************************************
    HOST MADELUNG POTENTIAL
            IQ      VLMMAD
    NLMTOP-POT         4
            1   1 -7.38780209222572E-01
            1   2  0.00000000000000E+00
            1   3  0.00000000000000E+00
            1   4  0.00000000000000E+00
            2   1  2.67827727693005E+00
            2   2  0.00000000000000E+00
            2   3  0.00000000000000E+00
            2   4  0.00000000000000E+00
            3   1 -1.21710003949274E+00
            3   2  0.00000000000000E+00
            3   3  0.00000000000000E+00
            3   4  0.00000000000000E+00
            4   1 -1.21710003949274E+00
            4   2  0.00000000000000E+00
            4   3  0.00000000000000E+00
            4   4  0.00000000000000E+00
            5   1 -6.11415601463066E-01
            5   2  0.00000000000000E+00
            5   3  0.00000000000000E+00
            5   4  0.00000000000000E+00
    *******************************************************************************
    CHARGE MOMENTS
            IQ      CMNTQ 
    NLMTOP-CHR         4
            1   1  1.30544191044029E-01
            1   2 -1.43264855429539E-19
            1   3  7.82179087843899E-02
            1   4  5.84276265521740E-19
            2   1 -3.27632716349814E-01
            2   2 -1.98986331766841E-20
            2   3  1.05455980839858E-01
            2   4 -6.37231864968248E-20
            3   1  8.89458533030423E-02
            3   2  2.27507558209204E-23
            3   3  4.64470194726833E-03
            3   4  5.43716151224347E-20
            4   1  8.89458533030423E-02
            4   2  5.43716151224347E-20
            4   3  4.64470194726833E-03
            4   4 -2.27507558209204E-23
            5   1  1.91968186997027E-02
            5   2  2.44079477578207E-20
            5   3 -1.44113920770928E-02
            5   4  1.12734559057116E-21
    *******************************************************************************
    MAGNETISATION DIRECTION
    KMROT              0
    QMVEC       0.00000000000000E+00  0.00000000000000E+00  0.00000000000000E+00
            IQ       MTET_Q                MPHI_Q                MGAM_Q
            1  0.00000000000000E+00  0.00000000000000E+00
            2  0.00000000000000E+00  0.00000000000000E+00
            3  0.00000000000000E+00  0.00000000000000E+00
            4  0.00000000000000E+00  0.00000000000000E+00
            5  0.00000000000000E+00  0.00000000000000E+00
            IT       MTET_T                MPHI_T                MGAM_T
            1  0.00000000000000E+00  0.00000000000000E+00  0.00000000000000E+00
            2  0.00000000000000E+00  0.00000000000000E+00  0.00000000000000E+00
            3  0.00000000000000E+00  0.00000000000000E+00  0.00000000000000E+00
            4  0.00000000000000E+00  0.00000000000000E+00  0.00000000000000E+00
    *******************************************************************************
    MESH INFORMATION
    MESH-TYPE EXPONENTIAL 
    IM       R(1)                  DX              JRMT       RMT             JRWS       RWS
        1  1.00000000000000E-06  2.11226382337071E-02  710  3.19258073545723E+00  721  4.02606297956194E+00
        2  1.00000000000000E-06  2.04358001179938E-02  709  1.94703198558424E+00  721  2.45534069354115E+00
        3  1.00000000000000E-06  2.02042400622768E-02  709  1.64803375598263E+00  721  2.07828344647323E+00
        4  1.00000000000000E-06  2.01040588486880E-02  709  1.53334625274198E+00  721  1.93365464949797E+00
    *******************************************************************************
    TYPES
    IT     TXT_T            ZT     NCORT     NVALT    NSEMCORSHLT
        1     Ba              56        48         8            0
        2     Ti              22        18         4            0
        3     O_1              8         2         6            0
        4     O_2              8         2         6            0
    *******************************************************************************
    POTENTIAL
    TYPE               1
    -1.11999469477566E+08 -1.09658544071915E+08 -1.07366546619534E+08 -1.05122454471514E+08 -1.02925266353452E+08
    -1.00774001918701E+08 -9.86677013109542E+07 -9.66054247359731E+07 -9.45862520422699E+07 -9.26092823105519E+07
    -9.06736334517462E+07 -8.87784418134277E+07 -8.69228617944718E+07 -8.51060654677632E+07 -8.33272422107886E+07
        ...
        ...
    1.23420077058742E-14  1.24703973885994E-14  1.25242460681231E-14  1.24855259732370E-14  1.23250831736239E-14
    1.21662656107035E-14  1.18797166271472E-14  1.15316639465576E-14  1.10606941225236E-14  1.06432370020484E-14
    1.00887584255439E-14  9.56576191802020E-15  9.05961729473247E-15  8.58832306904877E-15  8.05352886577341E-15
    7.52030090613412E-15
    ===============================================================================
    TYPE               2
    -4.39998563820181E+07 -4.31098065844003E+07 -4.22377610738086E+07 -4.13833556522457E+07 -4.05462334888585E+07
    -3.97260449709125E+07 -3.89224475577811E+07 -3.81351056378879E+07 -3.73636903885433E+07 -3.66078796386158E+07
    -3.58673577339821E+07 -3.51418154056979E+07 -3.44309496408361E+07 -3.37344635559378E+07 -3.30520662730228E+07
        ...
        ...
    1.03608469501841E-13  1.02684543969764E-13  1.01319851117324E-13  9.94317101570969E-14  9.70275818791722E-14
    9.41467233944479E-14  9.07762331834141E-14  8.70347613287822E-14  8.28061024469178E-14  7.84317298408356E-14
    7.37498385033811E-14  6.89116535350524E-14  6.39652189190809E-14  5.89883412755714E-14  5.40471354982090E-14
    4.91594744774126E-14
    ===============================================================================
    TYPE               3
    -1.59999681213153E+07 -1.56799440875867E+07 -1.53663210152309E+07 -1.50589708754056E+07 -1.47577682000378E+07
    -1.44625900306043E+07 -1.41733158679369E+07 -1.38898276230322E+07 -1.36120095688438E+07 -1.33397482930403E+07
    -1.30729326517072E+07 -1.28114537239753E+07 -1.25552047675563E+07 -1.23040811751681E+07 -1.20579804318314E+07
        ...
        ...
    7.56126405771841E-15  8.03124316556877E-15  8.63713875411746E-15  9.30195913027950E-15  1.00088839585291E-14
    1.08316496867109E-14  1.17703571327370E-14  1.27922728275666E-14  1.39060705283880E-14  1.52019211798420E-14
    1.65864707183789E-14  1.81297978609719E-14  1.98593872920532E-14  2.17569727539044E-14  2.38917825272278E-14
    2.61547011067024E-14
    ===============================================================================
    TYPE               4
    -1.59999681242798E+07 -1.56815150082609E+07 -1.53694001664237E+07 -1.50634974460705E+07 -1.47636832053612E+07
    -1.44698362633387E+07 -1.41818378509494E+07 -1.38995715630379E+07 -1.36229233112982E+07 -1.33517812781599E+07
    -1.30860358715938E+07 -1.28255796808157E+07 -1.25703074328726E+07 -1.23201159500928E+07 -1.20749041083829E+07
        ...
        ...
    4.56648259705269E-15  5.11014492473585E-15  5.66290707785817E-15  6.32089385567594E-15  6.87701110687314E-15
    7.73619847543746E-15  8.50834430753839E-15  9.45644287397971E-15  1.04611574363904E-14  1.15285224064725E-14
    1.27080431267601E-14  1.39939478804894E-14  1.54455805360826E-14  1.70488927943798E-14  1.87215485512092E-14
    2.05705891348374E-14
    ===============================================================================
    *******************************************************************************
    CHARGE
    TYPE               1
    9.09915773446004E+06  9.06563630338208E+06  9.03223790302782E+06  8.99896207372312E+06  8.96580835848412E+06
    8.93277629979895E+06  8.89986544245292E+06  8.86707533327950E+06  8.83440552015420E+06  8.80185555285638E+06
    8.76942498257043E+06  8.73711336200057E+06  8.70492024536020E+06  8.67284518836969E+06  8.64088774823712E+06
        ...
        ...
    -2.37625857226148E-14 -2.30332555200751E-14 -2.23524974030677E-14 -2.16560181720625E-14 -2.09173632839180E-14
    -2.02554697254343E-14 -1.96508218702764E-14 -1.90590758695970E-14 -1.84358878838547E-14 -1.77686812068813E-14
    -1.72785247081236E-14 -1.65888750213643E-14 -1.61505434651370E-14 -1.56925879807993E-14 -1.51973225858114E-14
    -1.48396155991761E-14
    ===============================================================================
    TYPE               2
    1.18713170857022E+05  1.18650144596237E+05  1.18587149577196E+05  1.18524185739508E+05  1.18461253044032E+05
    1.18398351405853E+05  1.18335480764440E+05  1.18272641064585E+05  1.18209832221802E+05  1.18147054187318E+05
    1.18084306881051E+05  1.18021590251093E+05  1.17958904211054E+05  1.17896248708729E+05  1.17833623657333E+05
        ...
        ...
    -4.64674143355363E-13 -4.40716980435499E-13 -4.17563089065838E-13 -3.94981805821850E-13 -3.73095429342592E-13
    -3.51901927271298E-13 -3.31065224703324E-13 -3.11067494049394E-13 -2.91546964818058E-13 -2.72739939392025E-13
    -2.54504062567452E-13 -2.36601650722412E-13 -2.19502624681335E-13 -2.02846026921645E-13 -1.86739979965459E-13
    -1.70976751162668E-13
    ===============================================================================
    TYPE               3
    4.01780428333377E+03  4.01752610141834E+03  4.01724791135457E+03  4.01696971264700E+03  4.01669150558502E+03
    4.01641328873491E+03  4.01613506193621E+03  4.01585682412184E+03  4.01557857498118E+03  4.01530031401882E+03
    4.01502204037641E+03  4.01474375370139E+03  4.01446545304958E+03  4.01418713816837E+03  4.01390880794248E+03
        ...
        ...
    -4.38491115603422E-14 -4.48634997446923E-14 -4.63308659666804E-14 -4.77724263865018E-14 -4.94303914140138E-14
    -5.13164433474401E-14 -5.33218096179980E-14 -5.55554796947589E-14 -5.81068189423232E-14 -6.06317016379958E-14
    -6.34879145137479E-14 -6.66650492816115E-14 -6.97354966266269E-14 -7.33730882532258E-14 -7.69068114662477E-14
    -8.07483378874411E-14
    ===============================================================================
    TYPE               4
    4.01698893605441E+03  4.01671218342760E+03  4.01643542284545E+03  4.01615865473202E+03  4.01588187826486E+03
    4.01560509231119E+03  4.01532829647505E+03  4.01505149027259E+03  4.01477467303141E+03  4.01449784420744E+03
    4.01422100297871E+03  4.01394414911958E+03  4.01366728162217E+03  4.01339040005025E+03  4.01311350353734E+03
        ...
        ...
    -2.99238228286046E-14 -3.21696429083602E-14 -3.45592289801610E-14 -3.68811601380678E-14 -3.94966925612787E-14
    -4.19931784952292E-14 -4.46893730805895E-14 -4.73745615527670E-14 -5.04532051670474E-14 -5.33302397992902E-14
    -5.66665407541314E-14 -5.98406432828421E-14 -6.31678333728126E-14 -6.67465566226183E-14 -7.01630814576350E-14
    -7.41546653865533E-14
    ===============================================================================
    *******************************************************************************
    MOMENTS        QEL  NOS  SPN  ORB  HFI
    TYPE               1
    5.64627671082587E+01  8.46276710825868E+00 -4.76079904146277E-13 -4.84814332112910E-14 -2.25251178415955E-05
    ===============================================================================
    TYPE               2
    2.08385722604463E+01  2.83857226044627E+00 -5.05649283918066E-12 -1.11210621370234E-12  1.58436534205542E-05
    ===============================================================================
    TYPE               3
    8.31530484041811E+00  6.31530484041811E+00 -1.85539356157092E-13  4.00077588740545E-14 -7.02160193567428E-06
    ===============================================================================
    TYPE               4
    8.06805095045885E+00  6.06805095045884E+00 -7.30312145062514E-14  7.19267633188792E-13 -6.41694377374235E-06
    ===============================================================================

The SCF calculation changes or adds the following settings.

-   GLOBAL SYSTEM PARAMETER

    -   ``NSPIN`` contains internal information on the spin representation.

-   SCF-INFO

    -   ``INFO`` is ``SPR-KKR-ASA`` because the potential was obtained with the atomic sphere
        approximation (ASA).
    -   ``SCFSTATUS`` is ``CONVERGED`` because SCF has converged.
    -   ``NE`` gives the number of energy mesh points used in SCF.
    -   ``IBZINT`` is an internal code identifying the integration method in the irreducible
        Brillouin zone.
    -   ``NKTAB`` gives the number of k-points actually used in Brillouin zone integration
        with the special points method.
    -   ``TETDEPPOT`` is an internal flag for the tetrahedron method. Here it is ``F``
        (disabled).
    -   ``XC-POT`` identifies the exchange-correlation potential used in SCF. Here it is
        ``VWN``, the Vosko–Wilk–Nusair LSDA potential.
    -   ``SCF-ALG`` identifies the mixing and convergence algorithm used in SCF. Here it is
        ``BROYDEN2`` (Broyden's second method).
    -   ``SCF-ITER`` now gives the actual iteration count at convergence.
    -   ``RMSAVV`` now gives the actual convergence error in place of the dummy value.
    -   ``RMSAVB`` now gives the actual convergence error in place of the dummy value.
    -   ``EF`` now gives the calculated Fermi level in place of the dummy value.
    -   ``VMTZ`` now gives the converged value in place of the default.

-   HOST MADELUNG POTENTIAL

    -   ``IQ`` identifies the lattice site by number.
    -   ``VLMMAD`` contains the multipole expansion coefficients for the Madelung potential at
        the lattice site.
    -   ``NLMTOP-POT`` sets the upper limit on multipole components in the expansion of the
        Madelung potential. The example stores four components for each lattice site.

    Each data row has the following format.

    ::

        IQ   n   value

    Read the columns from left to right.

        -   Column 1 (``IQ``) gives the lattice site number.
        -   Column 2 (``n``) gives the sequential number of the multipole component.
        -   Column 3 (``value``) gives the coefficient of that component.


-   CHARGE MOMENTS

    -   ``IQ`` identifies the lattice site by number.
    -   ``CMNTQ`` contains the multipole expansion coefficients for the charge distribution at
        the lattice site.
    -   ``NLMTOP-CHR`` sets the upper limit on multipole components in the expansion of the
        charge distribution. The example stores four components for each lattice site.

    Each data row has the following format.

    ::

        IQ   n   value

    Read the columns from left to right.

        -   Column 1 (``IQ``) gives the lattice site number.
        -   Column 2 (``n``) gives the sequential number of the multipole component.
        -   Column 3 (``value``) gives the coefficient of that component.


-   MAGNETISATION DIRECTION

    -   ``IT`` identifies the atom type by number.
    -   ``MTET_T`` gives the polar magnetization angle θ for each atom type when the ``QMVEC``
        vector is zero.
    -   ``MPHI_T`` gives the azimuthal magnetization angle φ for each atom type when the
        ``QMVEC`` vector is zero.
    -   ``MGAM_T`` gives the third rotation angle γ relative to the local coordinate system
        for each atom type.

-   MESH INFORMATION

    -   ``DX`` now gives the actual logarithmic mesh spacing.
    -   ``JRMT`` now gives the mesh point number for the actual muffin-tin radius.
    -   ``RMT`` now gives the actual muffin-tin radius.
    -   ``JRWS`` now gives the mesh point number for the actual Wigner–Seitz radius.
    -   ``RWS`` now gives the actual Wigner–Seitz radius.

-   TYPES

    -   ``NCORT`` changes from the initial estimate of 54 Ba core electrons to 48 after
        classification in the calculation.
    -   ``NVALT`` changes from the initial estimate of 2 Ba valence electrons to 8 after
        classification in the calculation.

-   POTENTIAL

    This section stores the calculated radial potential V(r) at each mesh point for each atom
    type.

-   CHARGE

    This section stores the calculated radial charge density at each mesh point for each atom
    type.

-   MOMENTS

    This section stores real-valued quantities obtained by integrating the electronic states
    after SCF.

    -   ``QEL`` gives the total number of electrons belonging to each atom type.
    -   ``NOS`` gives the valence-state occupation for each atom type.
    -   ``SPN`` gives the spin magnetic moment for each atom type.
    -   ``ORB`` gives the orbital magnetic moment for each atom type.
    -   ``HFI`` gives a quantity related to the hyperfine field for each atom type.


++++++++++++++++++++++++++++++
QuloudJob_SCF.inp
++++++++++++++++++++++++++++++

This is the input file for Single-Point SCF.

::

    CONTROL
        DATASET=QuloudJob
        ADSI=SCF
        POTFIL=QuloudJob.pot
        KRWS=1
        PRINT=0

    MODE
        FREL

    TAU
        BZINT=POINTS
        NKTAB=300

    ENERGY
        GRID={5}
        NE={32}
        ImE=0
        EMIN=-0.2

    STRCONST
        ETA=1.6
        RMAX=6
        GMAX=6

    SCF
        NITER=200
        MIX=0.2
        VXC=VWN
        ALG=BROYDEN2
        TOL=1e-05
        ISTBRY=1
        ITDEPT=40

    TASK
        SCF

The input parameters have the following meanings.

-   CONTROL

    -   ``DATASET`` names the dataset. This string forms the base of the output file name.
    -   ``ADSI`` appends a suffix to the output file name set by ``DATASET``. This dataset
        uses ``SCF`` for the SCF calculation.
    -   ``POTFIL`` names the potential file to use.
    -   ``PRINT`` sets the output verbosity.

-   MODE

    Select the calculation mode. The default is ``FREL`` (fully relativistic).

-   TAU

    -   ``BZINT`` sets the Brillouin zone integration mode. The default is ``POINTS`` (special
        points method).
    -   ``NKTAB`` sets the number of k-points for the special points method.

-   ENERGY

    -   ``NE`` sets the number of energy mesh points.
    -   ``ImE`` sets the imaginary part of the energy.
    -   ``EMIN`` sets the real part of the minimum energy.

-   STRCONST

    -   ``ETA`` sets the Ewald parameter.
    -   ``RMAX`` sets the real-space convergence radius.
    -   ``GMAX`` sets the reciprocal-space convergence radius.

-   SCF

    -   ``NITER`` sets the maximum number of SCF iterations.
    -   ``MIX`` sets the SCF mixing parameter.
    -   ``VXC`` sets the exchange-correlation potential. The default is ``VWN``
        (Vosko–Wilk–Nusair).
    -   ``ALG`` sets the SCF algorithm. The default is ``BROYDEN2`` (Broyden's second method).
    -   ``TOL`` sets the SCF convergence threshold.
    -   ``ISTBRY`` sets how many SCF iterations to complete before applying the Broyden
        method.
    -   ``ITDEPT`` sets the Broyden iteration depth, the maximum number of previous SCF
        iterations used to construct the next mixing update. The default is ``40``.

-   TASK

    Set the task to ``SCF`` for an SCF calculation.


++++++++++++++++++++++++++++++
QuloudJob_JXC.inp
++++++++++++++++++++++++++++++

This is the input file for Exchange Coupling Parameters.

::

    CONTROL
        DATASET=QuloudJob
        ADSI=JXC
        POTFIL=QuloudJob.pot
        PRINT=0

    MODE
        SP-SREL

    TAU
        BZINT=POINTS
        NKTAB=300

    ENERGY
        GRID={5}
        NE={32}
        EMIN=-0.2

    TASK
        JXC
        CLURAD=2

The input parameters have the following meanings.

-   CONTROL

    -   ``DATASET`` names the dataset. This string forms the base of the output file name.
    -   ``ADSI`` appends a suffix to the output file name set by ``DATASET``. This dataset
        uses ``JXC`` for the exchange coupling calculation.
    -   ``POTFIL`` names the potential file to use.
    -   ``PRINT`` sets the output verbosity.

-   MODE

    Select the calculation mode. The default is ``SP-SREL`` (scalar-relativistic).

-   TAU

    -   ``BZINT`` sets the Brillouin zone integration mode. The default is ``POINTS`` (special
        points method).
    -   ``NKTAB`` sets the number of k-points for the special points method.

-   ENERGY

    -   ``NE`` sets the number of energy mesh points.
    -   ``EMIN`` sets the real part of the minimum energy.

-   TASK

    Set the task to ``JXC`` to calculate exchange coupling parameters.

    -   ``CLURAD`` sets the cluster radius for the exchange coupling calculation. It limits
        how far from a site to evaluate neighboring-site interactions. Enter a value relative
        to ``ALAT`` in the potential file. The default, ``2``, gives a radius of 2 × ALAT.


##############################
Output files
##############################

See `Input and output files registered by Quloud`_ at the end of this chapter for this engine's output files.

##############################
Log
##############################

Open "Log" on the Job details screen to view the log. See :doc:`runjob`.

------------------------------
Quloud-Mag
------------------------------


##############################
Input files
##############################


++++++++++++++++++++++++++++++
control.in
++++++++++++++++++++++++++++++


**Magnetic Monte Carlo**

::

    0 0

The left value selects the initial state. Use ``0`` for Searching Equilibrium, ``1`` for
Random Start or ``2`` to follow the ``heis.in`` input file.

The right value selects the algorithm. Use ``0`` for Metropolis or ``1`` for Heat Bath.


**LLG Dynamics**

::

    1 0
    1E-9 1E-13 1E-7

Line 1 has the same format as for Monte Carlo.

On line 2, enter the simulation time, time step and thermalization time from left to right,
all in seconds.


++++++++++++++++++++++++++++++
heis.in
++++++++++++++++++++++++++++++

Magnetic Monte Carlo

::

    3.990377622196221 3.990377622196221 4.102653757520632 90 90 90
    10 10 10
    4
    1
    0 -5.24561337357568e-13 100
    1
    0 0 100
    1
    0 0 100
    1
    0 0 100
    5
    0.5 0.5 0.582541460000001
    0 1
    1 1 0.10004269999999515
    1 1
    1 0.5 0.06422
    2 1
    0.5 1 0.06422
    2 1
    1 1 0.54897
    3 1
    2
    16 12
    0 0 0 0
    0.00000000 0.00000000 -0.00000000 -0.00000000 -0.00000000 0.00000000 0.0 0.0 0.0 0.0 0.0 0.0 
    0 0 1 0
    0.00000000 0.00000000 0.00000000 -0.00000000 -0.00000000 -0.00000000 0.0 0.0 0.0 0.0 0.0 0.0 
    0 0 2 0
    -0.00000000 -0.00000000 -0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 0.00000000 
    0 0 3 0
    0.00000000 0.00000000 0.00000000 0.00000000 0.00000000 0.00000000 0.0 0.0 0.0 0.0 0.0 0.0 
    1 0 0 0
    0.00000000 0.00000000 -0.00000000 -0.00000000 -0.00000000 -0.00000000 0.0 0.0 0.0 0.0 0.0 0.0 
    1 0 1 0
    0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 0.0 0.0 0.0 0.0 0.0 0.0 
    1 0 2 0
    0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 0.0 0.0 
    1 0 3 0
    0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 -0.00000000 0.0 0.0 
    2 0 0 0
    -0.00000000 -0.00000000 -0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 
    2 0 1 0
    0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 0.0 0.0 
    2 0 2 0
    -0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 -0.00000000 0.00000000 0.0 0.0 
    2 0 3 0
    -0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 
    3 0 0 0
    -0.00000000 -0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 0.0 0.0 0.0 0.0 0.0 0.0 
    3 0 1 0
    0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 -0.00000000 0.0 0.0 
    3 0 2 0
    -0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 -0.00000000 0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 0.00000000 
    3 0 3 0
    0.00000000 -0.00000000 0.00000000 0.00000000 0.00000000 0.00000000 0.0 0.0 0.0 0.0 0.0 0.0 
    0 1200 100
    10000 10000 1
    0 0.1 1
    0 0 1
    0 0 0
    0 0 0
    0
    1 1 
    0 0 0 0
    0 0 0 0 0 0

Read the input file as follows.

Line 1 sets the unit cell size and shape. Enter the lattice vector lengths in Å, followed by
the angles between them in degrees.

Line 2 sets the simulation model size. For example, ``2 2 2`` repeats the unit cell from line
1 twice along x, y and z, giving eight times the original size. The default is ``10 10 10``.

Line 3 gives the total number of atomic site types.

Line 4 gives the number of species that can occupy site type 1. Starting at line 5, enter one
row for each species. The example has just one. The first value is ``1`` for magnetic or ``0``
for nonmagnetic. The middle value gives the magnetic moment in Bohr magnetons (μ\ :sub:`B`), and the
last value gives the concentration in percent.
In the example, lines 6–7 describe site type 2, lines 8–9 site type 3 and lines 10–11 site
type 4.

Line 12 gives the total number of atoms in the unit cell.

Line 13 gives the fractional coordinates of atom 1. On line 14, the left value gives the site
type (numbered from 0). The right value gives the initial spin type, ``1`` for FM or ``-1``
for AFM.
Lines 15–16 describe atom 2, lines 17–18 atom 3, lines 19–20 atom 4 and lines 21–22 atom 5.

Line 23 sets the interaction cutoff radius in unit cells. A cutoff of n includes (2n + 1) ×
(2n + 1) × (2n + 1) unit cells.

On line 24, the left value gives the number of Jᵢⱼ interaction types. The right value gives
the number of nearest-neighbor atoms for each interaction type.

Line 25 specifies an interacting pair by site type and species. The left ``0 0`` means species
1 at site type 1. The right ``0 0`` has the same meaning for the second atom. Line 26 gives
Jᵢⱼ for the interaction between the two atoms.
Lines 27–28 give the interaction for the second pair, lines 29–30 for the third, and so on
through lines 55–56 for the sixteenth pair.

Line 57 sets the simulation temperatures in K. The values from left to right are the minimum,
maximum and increment ΔT.

Line 58 sets the Monte Carlo parameters. From left to right, enter the number of measurements,
the number of Monte Carlo steps to equilibrium and the number of replica samples.

Line 59 sets the magnetic field parameters in tesla. From left to right, enter the minimum
field, maximum field and increment ΔH.

Line 60 gives the x, y and z components of the field direction. Quloud writes the direction
you enter in the form as a unit vector.
For example, (10, 0, 0) becomes (1, 0, 0). Line 59 determines the field strength. You cannot
create the Job if all three direction components are zero.

Line 61 sets the uniaxial magnetic anisotropy parameters. Line 62 sets the cubic magnetic
anisotropy parameters.

On line 63, enter ``0`` to omit the Dzyaloshinskii–Moriya interaction (DMI) or ``1`` to
include it.

On line 64, the left value gives the number of Dᵢⱼ interaction types. The right value gives
the total number of pairs for each interaction type.

Line 65 identifies the Dᵢⱼ pair by site type and species in the same way as for Jᵢⱼ.

On line 66, the first three values give the direction of the pair. The last three are the DMI
vector components.


++++++++++++++++++++++++++++++
omp.in
++++++++++++++++++++++++++++++

Magnetic Monte Carlo, LLG Dynamics

::

    1 1 1
    0

Line 1 gives the number of OpenMP lattice divisions along x, y and z.

On line 2, enter ``0`` to disable OpenMP lattice division or ``1`` to enable it.


++++++++++++++++++++++++++++++
boundary.in
++++++++++++++++++++++++++++++

Magnetic Monte Carlo

::

    1 1 1

Set the boundary conditions along x, y and z. Use ``1`` for periodic or ``0`` for free
boundaries.


++++++++++++++++++++++++++++++
structure.in
++++++++++++++++++++++++++++++

LLG Dynamics

::

    50 50 50 10E-9 10E-9 10E-9
    1
    296 99999 100000
    0.47398E+6
    0.7779475927
    0
    8.3845E-12
    0 0 0
    0 0 0
    0.002847469702
    1
    0.1 500E+6
    0 0 1

Read the input file as follows.

Line 1 gives the number of grid points and the size of the spatial domain in meters along each
direction.

The leftmost value on line 3 gives the temperature in K.

Line 4 sets the saturation magnetization at 0 K in A/m.

Line 5 sets the normalized magnetization at finite temperature.

Line 7 sets the exchange stiffness at 0 K in J/m.

Line 8 sets the uniaxial anisotropy parameter at 0 K.

Line 9 sets the cubic anisotropy parameter at 0 K.

Line 10 sets the Gilbert damping constant.

Line 12 sets the magnetic field strength in A/m and the frequency in Hz.

Line 13 sets the field direction.


##############################
Output files
##############################

See `Input and output files registered by Quloud`_ at the end of this chapter for this engine's output files.

##############################
Log
##############################

Quloud-Mag writes very little to the log. Check the output files to follow the calculation.

Magnetic Monte Carlo writes the results of each finished set (one temperature, one magnetic
field and one sample) to ``heis_progress.log``. Quloud-Mag uses this file to continue a Job
that stopped partway. See "Notes on Quloud-Mag" in :doc:`specifications`.


-------------------------------------------
Input and output files registered by Quloud
-------------------------------------------

The tables below list the files Quloud handles for each engine and workflow combination.
They also cover Psi4, HybMD, GROMACS and RadonPy,
which have no separate sections above.

The "Role" column identifies how each file is used.

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Role
     - Meaning
   * - Input
     - Input passed to the engine.
   * - Main output
     - The main results of the calculation.
   * - Auxiliary output
     - Values or data that supplement the main output.
   * - Trajectory
     - Structures over time or along a path.
   * - Structure
     - An atomic structure.
   * - Log
     - The engine's execution log.

.. note::

   The tables omit files used only for internal transfers, such as ``parameters.json``
   and ``sysinfo.json``. The SPRKKR tables list ``rsdft.atom`` with the role "Structure".
   RSDFT uses this file for its input structure, but the RSDFT tables omit it.

   A dash (``-``) under "Contents" means no description is available.
   Use the file name and role to identify the file.

.. include:: _generated/artifacts_all.rst
