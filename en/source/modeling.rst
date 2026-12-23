.. _modeling-section:

==============================
Modeling
==============================

.. note::

   This chapter covers Quloud Ver.7.0.4 (checked on December 23, 2026).

------------------------------
Overview
------------------------------

Use the Modeler to create a new Material from a registered atomic structure.
You can build a supercell, cut a surface slab, substitute or remove atoms, or
add molecules and crystals.

The Modeler opens in **a separate browser tab**. By default, saving creates a
new Material. To replace the original, use "Overwrite". See `4. Save the Material`_
for the conditions that enable this option.

------------------------------
Prerequisites
------------------------------

- Register the Material you want to edit. See :doc:`jobs_and_models_atom`.
- Your tenant must not be restricted. A restricted tenant shows "This tenant is
  restricted" at the top of the screen. See :doc:`runjob`.

------------------------------
Procedure
------------------------------

##############################
1. Open the Modeler
##############################

Open "Property" on the Material details screen. Click "Modeling" to the
right of "Initial Structure". **The Modeler opens in a new tab.**
See :doc:`jobdetail`.

.. figure:: images/v70/modeling_modeler_initial.png
   :alt: The 3D view on the left shows a unit cell with two atoms and three lattice axes. The right panel has a toolbar and six sections. Add Molecule and Add Crystal appear below the view.

   Modeler with a crystal open

- In the 3D view on the left, drag to rotate and use the mouse wheel to zoom.
- In the panel on the right, click a heading to open its controls.
- Use "Add Molecule" below the 3D view to add a molecule. "Add Crystal" is
  also available when the starting Material is a crystal.

##############################
2. Edit the structure
##############################

Use the sections in the right panel to edit the structure. The available sections
depend on the structure you opened and what you have added.

.. list-table::
   :header-rows: 1
   :widths: 29 71

   * - Control
     - What you can do
   * - "Lattice Parameters"
     - Change the lattice constants and angles. Select "Fix atoms" to keep the atoms at their absolute coordinates as you change the cell.
   * - "Supercell"
     - Repeat the unit cell along a, b and c. After you edit the atoms or cell, the edited structure becomes the new unit cell.
   * - "Atomic Coordinates"
     - Edit each atom's coordinates numerically.
   * - "Cell Transform"
     - Switch between the primitive and conventional cells.
   * - "Relative atomic position"
     - Shift all atoms within the cell along the a1, a2 or a3 lattice direction.
   * - "Surface"
     - Cut a slab by specifying the Miller indices, slab thickness and vacuum spacing.
   * - "Add Molecule", "Interface", "Add Cell", "Packmol"
     - Combine structures. The available controls depend on the starting structure and what you add. In "Add Cell", each cell edge equals the molecule's extent in that direction plus the padding you specify. The default padding is 35 Å.

If "Interface", "Surface", "Cell Transform" or "Packmol" cannot generate the
structure, the Modeler displays the reason. If "Interface" finds no matching
lattices, increase the maximum size or tolerance, or change the Miller indices,
then try again. If "Packmol" cannot pack the molecules, follow the message. For
example, use fewer molecules, lower the tolerance or increase the vacuum spacing
around the slab.

If the Material you select in "Add Molecule" has no structure file, the Modeler
displays a message and does not add the molecule. Select another Material.

When you build an "Interface" with a crystal from "Add Crystal", the
"Substrate" is **the structure as it was when you opened the Modeler**.
Edits such as adding, moving, removing or substituting atoms, or building
a supercell, do not carry over to the interface. To use the edited structure
as the substrate, first save it as a new Material (see `4. Save the Material`_).
Then open that Material in the Modeler and select "Add Crystal".

++++++++++++++++++++++++++++++
Build a supercell
++++++++++++++++++++++++++++++

.. figure:: images/v70/modeling_supercell_panel.png
   :alt: The Supercell panel shows a, b and c all set to 1. Apply Supercell is disabled because these factors already match the unit cell.

   Supercell replication factors

The structure you opened is the initial unit cell. The replication factors
"a", "b" and "c" each start at 1. Enter the number of repeats you want in
each direction and click "Apply Supercell".

**Editing the structure makes the edited structure the new unit cell.** For
example, adding, removing or substituting an atom, or changing the lattice
parameters, resets all three factors to 1. Any factors you apply next
replicate this edited cell.

"Apply Supercell" is available only when the factors differ from those
already applied. To shrink a supercell, enter smaller factors. For example,
changing 3 × 3 × 3 to 1 × 1 × 1 returns to a single copy of the current
unit cell.

++++++++++++++++++++++++++++++
Cut a surface slab
++++++++++++++++++++++++++++++

.. figure:: images/v70/modeling_surface_panel.png
   :alt: The Surface panel shows Miller indices of 0, 0, 1, sliders for slab and vacuum size, and slab options. Center slab is selected above Generate Slab.

   Slab controls in the Surface panel

Enter the three Miller indices under "Miller index". Set "Slab size" and
"Vacuum size", then click "Generate Slab". If several slabs match, the
"Slab Candidate" toolbar appears. Use "Prev" and "Next" to inspect them,
then click "Confirm Selection" to keep the one you want.

++++++++++++++++++++++++++++++
Edit individual atoms
++++++++++++++++++++++++++++++

Right-click an atom in the 3D view and choose "Move", "Remove" or
"Substitute". To edit another atom, right-click it and repeat the operation.

##############################
3. Adjust the view
##############################

Click the gear at the top right to adjust how the structure appears.
These settings affect only the display.

.. figure:: images/v70/modeling_view_settings.png
   :alt: The settings menu has sliders for atom size and bond thickness, and checkboxes for atom labels, axes, distances, angles and atom count.

   Modeler display settings

Click "Reset View" to restore the viewpoint. Click "Reset Marks" to clear
the marks on selected atoms.

##############################
4. Save the Material
##############################

Click the save icon at the left end of the right panel's toolbar to open
"Save Model".

.. figure:: images/v70/modeling_save_dialog.png
   :alt: The Save Model dialog shows Si2 in the required Name field, an empty Description field and an unchecked Overwrite box. Cancel and Save appear below.

   Save Model dialog

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Field
     - What to enter
   * - "Name"
     - Required. The field starts with the original Material's name. Change it when saving a new Material.
   * - "Description"
     - Optional. Enter a description of the edited Material.
   * - "Overwrite"
     - Leave this box clear to create a new Material. **Selecting it replaces the original Material when you save.**

"Overwrite" becomes unavailable as soon as you edit the structure. It stays
disabled while any structural edits remain in the edit history. It is also
disabled if a Job uses the original Material or you opened an interface structure.

The checkbox is hidden in the add-molecule and add-cell modes and when
there is no original Material to overwrite.

Click "Save", then "OK" to confirm. **The Modeler tab closes, and the
original tab opens the details of the saved Material.** If Quloud cannot
convert the structure to a file during an overwrite, it displays an error
and keeps the Modeler open. Your original Material retains its previous structure.

If you saved a new Material, open its "Material" pane. "Source Materials"
lists the original Material. See :doc:`jobdetail`.

----------------------------------------
Set constraints and initial spin by atom
----------------------------------------

You can also use the Modeler to prepare inputs for a calculation Job. In
"Create Job", click "Set Constraints" or "Set Initial Spin" to open the
corresponding settings in a new tab. If the form offers both together,
click "Set Constraints and Initial Spin". See :doc:`calculation`.

.. figure:: images/v70/modeling_site_property.png
   :alt: Beside the structure, the spin panel has numeric fields for silicon and its two atoms. The constraints panel has fix, x, y and z checkboxes for each element or atom.

   Per-element and per-atom settings for a Job

- Only the Job input form opens the "spin" and "constraints" panels. Depending on the Job, you can set one or both.
  Enter the initial spin or choose which directions (x, y or z) to hold fixed, by element or by atom. The structure is read-only.
- Click the save icon ("Save & Back") to return the settings to the Job
  form. **The settings become inputs for this Job. Saving here does not
  create a Material.**

------------------------------
Notes
------------------------------

- If the Modeler tab does not open, allow pop-ups for Quloud.
- **Closing the tab discards unsaved edits.**
- Use "Undo" and "Redo" while editing. Once you save, you cannot undo those
  changes in the Modeler.
- For structures with many atoms, only the per-element tables are available
  for spin and constraints.
