.. _jobdetail-section:

==============================
Material details screen
==============================

.. note::

   This chapter covers Quloud Ver.7.0.3 (checked on December 1, 2026).

------------------------------
Overview
------------------------------

To open the details for one Material, click its name in your Project's
"Materials" list or on the "Materials" tab of the home screen. Use the menu
on the left to switch between four panes.

.. figure:: images/v70/jobdetail_rail_expanded.png
   :alt: The expanded menu shows Property selected, followed by Job, Material and File. Delete appears separately at the bottom.

   Left menu with item names visible

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Menu item
     - What it opens
   * - "Property"
     - The initial structure and the Properties saved with this Material. This pane opens by default.
   * - "Job"
     - The list of Jobs created from this Material, with links to their details.
   * - "Material"
     - The source of this Material and other Materials derived from it.
   * - "File"
     - Input and output files.
   * - "Delete"
     - The confirmation dialog for deleting the Material.

.. note::

   The left menu shows only icons. **Hover over an icon to see its name.**

------------------------------
Property
------------------------------

The "Property" pane shows the Material's name, description and initial structure.

.. figure:: images/v70/jobdetail_property_pane.png
   :alt: The Property pane for Si2 shows its name and description above Initial Structure. Modeling and Create Job appear above the 3D viewer and the Crystal Structure table.

   Property pane for a crystal

##############################
Edit the name or description
##############################

Click the pencil on the "Material Name" row to rename the Material. Press
Enter to save or Esc to cancel. To edit the description, click the pencil in
"Description". Click the check mark to save or the × to cancel.

##############################
View the initial structure
##############################

"Initial Structure" shows the registered atomic structure in 3D. Click in the
viewer to activate it, then drag to rotate or use the mouse wheel to zoom.

The tables on the right show information calculated from the structure.
"Crystal Structure" lists lattice constants, the space group and other
crystal data. For a molecule, look under "Molecule Structure". Both types
also have "Chemical Information" and "Atomic Information" tables.

Two buttons appear to the right of "Initial Structure".

- Click "Modeling" to edit the structure and create another Material. See :doc:`modeling`.
- Click "Create Job" to register a calculation Job that uses this structure. See :doc:`calculation`.

##############################
View saved Properties
##############################

Results saved as Properties appear below the initial structure, organized by
group. See :doc:`property` to add and manage them.

------------------------------
Job
------------------------------

The "Job" pane lists the Jobs created from this Material.

.. figure:: images/v70/jobdetail_job_pane.png
   :alt: The Job list for Al-fcc shows one HybMD Job with the status Succeeded. The Job name is a link, and its three-dot menu is at the right end of the row.

   Job list in the Job pane

Click a Job name to open its details. The table links each section of that
screen to the chapter that explains it.

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Section
     - Chapter
   * - "Job summary", "Compute"
     - :doc:`runjob`
   * - "Results"
     - :doc:`visualization`
   * - "Input"
     - :doc:`calculation`
   * - "Log", "Files"
     - :doc:`files`

To see which preceding Job you selected when you created a Job, open "Input"
and expand the step that uses the preceding Job. For example, Step 1 of
"Effective Mass" links to the band structure Job. If that Job has been deleted
or you lack permission to view it, the step displays the reason in place of
the link.

In the Job list, open the three-dot menu (⋮) at the end of a row to act on
that Job.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Menu item
     - Action
   * - "Run"
     - Open the run dialog. Appears only when the Job's status is "Registered". See :doc:`runjob`.
   * - "Cancel"
     - Open the cancellation dialog. Appears only when the Job's status is "Submitted", "Prepared" or "Running". See :doc:`runjob`.
   * - "Description"
     - Read the Job description.
   * - "Edit"
     - Edit the Job name or description.
   * - "Delete"
     - Delete the Job.

.. note::

   The "Input" section differs between Jobs created in Ver.6.1.2 or earlier
   and Jobs created in Ver.7.0. See :doc:`specifications`.

------------------------------
Material
------------------------------

Open "Material" to trace where the current structure came from or find other
Materials created from it.

.. figure:: images/v70/jobdetail_material_relations.png
   :alt: For Si-8x8x8, the Source Materials table links to Si2. The Source Job and ParsedResult columns show dashes.

   Source Materials in the Material pane

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Section
     - What it shows
   * - "Source Materials"
     - For a modeled structure, this table lists the original Material. For a structure saved from a calculation result, it also lists the Job and the result. A dash appears in place of any Material, Job or result you lack permission to view.
   * - "Derived Materials"
     - Materials created from the current one that you can view in Projects you belong to.

The pane hides sections with no entries.

------------------------------
File
------------------------------

Open "File" to view or download files for this Material or one of its Jobs.

.. figure:: images/v70/jobdetail_file_pane.png
   :alt: Select Job is set to initial. The Files table lists four input files with Show and Download icons in each row and Batch Download above the table.

   File pane showing the Material's own files

- Under "Select Job", choose ``initial`` for the Material's own files, or
  select a Job to see its files.
- For a Job, switch between "Input Files" and "Output Files".
- Click the icon in the "Show" column to preview a text file. For output text larger than 2 MB, the
  preview shows only the beginning and end. Click "Download" to save one
  file or "Batch Download" to save a ZIP archive in your browser.

See :doc:`files` for file contents and what to do when downloads are busy.

.. note::

   **You can edit input files only for a Job with the status "Registered".**
   Before you run such a Job, you can edit its input files directly to use
   settings that the form does not offer. For Psi4, "Run Job" rewrites only
   the lines that set the thread count and memory. In Ver.7.0 the Material's
   own files are read-only.

------------------------------
Move or delete a Material
------------------------------

##############################
Move to another Project
##############################

Open the three-dot menu (⋮) at the right of "Material Name". Choose
"Move to another Project" and select the destination Project. **All Jobs
that use the Material move with it.**

##############################
Delete a Material
##############################

Choose "Delete" at the bottom of the left menu or from the three-dot menu
(⋮) on the "Material Name" row.

.. warning::

   **Deleting a Material also deletes every Job that uses it.** If the dialog
   lists Jobs, review the list and select the confirmation checkbox before you
   click "Delete".

If any Job that uses the Material is not visible to you in any Project you
belong to, Quloud blocks deletion of the Material. Ask a member of a Project
that contains the Job to handle the deletion.
