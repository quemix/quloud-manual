.. _property-section:

==============================
Property
==============================

.. note::

   This chapter covers Quloud Ver.7.0.3 (checked on December 1, 2026).

------------------------------
Overview
------------------------------

A Property is a Job result card you save with a Material. Use Properties to
compare results from different Jobs on the same Material details screen.

- Result cards appear only on the details screen of the Job that produced them. See
  :doc:`visualization`.
- Save the card as a Property to display it in the Material's "Property" pane.
- Choose a **group** for each Property. The group name becomes a heading above
  its cards.

.. note::

   In Ver.6.1.2, each Job that finished with the status "Succeeded"
   automatically became a Property of its Material. You switched between
   results with "Select Property". **In Ver.7.0, choose and register the
   individual results you want to see.**

------------------------------
Prerequisites
------------------------------

Open "Results" on the Job details screen and check that it contains the
card you want to save. See :doc:`visualization`.

------------------------------
Procedure
------------------------------

##############################
1. Register a result card
##############################

In "Results" on the Job details screen, open the three-dot menu (⋮) at the
top right of the card and choose "Add to Property".

.. figure:: images/v70/property_pin_dialog.png
   :alt: In the Add to Property dialog, Display Name contains SCF and Group is empty. Register is disabled.

   Add to Property dialog

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Field
     - What to enter
   * - "Display Name"
     - Keep the card's name or enter the name to show on the Material details screen. If you compare calculations run under different conditions, use a name that identifies the conditions.
   * - "Group"
     - Select an existing group, or choose "+ Create a new group" and enter a name in "New Group Name".

**Both a display name and a group are required.** If you create a new group, also
enter its name in "New Group Name". Then click "Register".

###########################################
2. Find the Property on the Material screen
###########################################

On the Material details screen, click "Property" at the top of the left
menu. The cards appear under their group headings below "Initial Structure".

.. figure:: images/v70/property_material_pane.png
   :alt: The Vibrational analysis group contains two vibrational mode cards and a Final Structure card. Each card links to the Job that produced the result.

   Grouped Properties on the Material details screen

- Click a group name in the left menu to jump to its cards.
- Follow the link at the bottom of a card to open the Job that produced it.
- Each card uses the same format as the original Job result. Band structure
  and density of states plots also appear here.

------------------------------
Manage groups
------------------------------

Use the icons to the right of a group heading.

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Icon
     - Action
   * - Pencil
     - Edit the group name. Press Enter to save or Esc to cancel.
   * - Trash can
     - Open the confirmation dialog to delete the group.

.. warning::

   **Deleting a group removes every Property in it.** You can still find the
   original result cards in "Results" on the Job details screen.

------------------------------
Use the Property card menu
------------------------------

Open the three-dot menu (⋮) at the top right of a Property card.

.. figure:: images/v70/property_card_menu.png
   :alt: The menu on the Vibrational modes card offers Edit and Remove from Property.

   Property card menu for a vibrational result

Every card offers "Edit" and "Remove from Property". Final structure cards
offer the additional actions marked in the table.

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Menu item
     - Action
   * - "Edit"
     - Change the Property name or rename the Job that produced it.
   * - "Remove from Property"
     - Remove this Property from the Material. The original result is still available in the Job.
   * - "Modeling"
     - Final structure cards only, except Psi4. Open the final structure in the Modeler. See :doc:`modeling`.
   * - "Create Job"
     - Final structure cards only, except Psi4. Open "Select Engine / Workflow" to create a Job on the original Material shown on this page. See :doc:`calculation`.
   * - "Save as Material"
     - Final structure cards only. Register the final structure as a new Material.

**To create the next Job on the calculated final structure, first choose
"Save as Material".** Then open the new Material's details screen and click
"Create Job". The "Create Job" option on the card uses the original Material.

------------------------------
Find Property groups
------------------------------

On the home screen, open the "Properties" tab to see the Property groups in
Projects you belong to.

.. figure:: images/v70/property_dashboard_list.png
   :alt: A search for water on the Properties tab returns the Vibrational analysis group. Its row shows three entries and links to the group, Material and Project.

   Property groups on the home screen

- Click the group name under "Name" to go directly to that group on the
  Material details screen.
- Click a link under "Material" or "Project" to open that item.
- Open the three-dot menu (⋮) at the end of a row to rename or delete a group.

------------------------------
Notes
------------------------------

- **Deleting a Job deletes all Properties registered from that Job.** The
  groups that held them stay in place.
- Deleting one card from a Job's "Results" also removes the Properties
  registered from that card.
- **Deleting a Material deletes all its Property groups and Properties.**
- "Select Property" from Ver.6.1.2 is no longer available. Use the group headings to
  browse results.
- You can register Properties only for calculations that produce result
  cards. See :doc:`visualization`.
