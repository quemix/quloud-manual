==============================
Home screen
==============================

.. note::

   This chapter covers Quloud Ver.7.0.3 (checked on December 1, 2026).

------------------------------
Overview
------------------------------

The home screen opens when you sign in. Use its four tabs to find items in
your tenant.

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Tab
     - What it lists
   * - "Projects"
     - The Projects that hold your Materials and Jobs.
   * - "Materials"
     - Atomic structures used in calculations. See :doc:`jobs_and_models_atom`.
   * - "Jobs"
     - Individual calculation runs. See :doc:`calculation` and :doc:`runjob`.
   * - "Properties"
     - Calculation results saved with a Material. See :doc:`property`.

Each tab has search and filter controls above the list and a three-dot menu
(⋮) at the right end of each row.

------------------------------
Projects
------------------------------

.. figure:: images/v70/dashboard_projects_tab.png
   :alt: The Projects tab shows three Projects, their access levels, and their Material and Job counts. Search, refresh and New Project controls appear above the list.

   Projects tab on the home screen

The "Access" column shows whether a Project is just for you ("Private") or
shared with others in your tenant ("Collabo"). The "Materials" and "Jobs"
columns show how many of each the Project contains.

##############################
Create a Project
##############################

Click "+ New Project" at the top right.

.. figure:: images/v70/dashboard_project_create.png
   :alt: The Create Project dialog has Name and Description fields above a user table. The current user's checkbox is already selected. Cancel and Create appear below.

   Create Project dialog

Enter a name. To share the Project, select people in the "User" table. Your
own account is always included. Click "Create". A shared Project appears on
the home screen of everyone you selected, with "Collabo" in the "Access" column.

##############################
Manage a Project
##############################

Open the three-dot menu (⋮) in the Project's row. **Only the Project's creator
and tenant Owners see "Edit" and "Delete".** The same rule applies to the
menu at the top right of the Project details screen.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Menu item
     - Action
   * - "Description"
     - Read the Project description.
   * - "Edit"
     - Change the name or description. Only an Owner can change who shares the Project.
   * - "Delete"
     - Delete the Project and any Jobs and Materials that belong only to it.
       Jobs and Materials that also belong to other Projects remain available.

Quloud blocks deletion if any of the following conditions apply.

- A Job to be deleted has the status "Submitted", "Prepared" or "Running".
- A Job that will remain lists a Job to be deleted as a predecessor.
- A Job that will remain uses a Material to be deleted.

In each case, Quloud gives the reason and displays "Nothing was deleted: the
project and its jobs and materials remain."

Click a Project name to open the Project details screen and see its Materials,
Jobs and Properties. See :doc:`jobs_and_models_atom`.

------------------------------
Materials, Jobs and Properties
------------------------------

These tabs list the items in Projects you participate in. Click an item's
name to open it, or use its three-dot menu (⋮) for the following actions.

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Tab
     - Menu items
   * - "Materials"
     - "Description", "Edit", "Move to another Project", "Delete"
   * - "Jobs"
     - "Run" or "Cancel", "Description", "Edit", "Delete". See :doc:`runjob`.
   * - "Properties"
     - "Edit" (rename the group), "Delete". See :doc:`property`.

.. figure:: images/v70/dashboard_jobs_tab.png
   :alt: On the Jobs tab, a search for Al-fcc returns one of 217 Jobs. The matching Job has the status Succeeded.

   Jobs tab filtered by a search term

------------------------------
Search and filter
------------------------------

Click the magnifying glass to the right of the tabs to show the search field
and the "Filter" button.

.. figure:: images/v70/dashboard_filter_panel.png
   :alt: The Filter panel on the Materials tab groups checkboxes by type, Project and creator. A count appears beside each option, with Clear conditions and Showing 70 below.

   Filters on the Materials tab

- Enter part of a name or another search term. The count below the field
  shows the number of matches followed by the total.
- Click "Filter" and select the conditions you want. The number beside each
  option shows how many items match that condition.
- Within a group, an item can match any selected option. Across groups, it
  must match at least one selected option in **each** group you use.
- Click "Clear conditions" to remove the filters.

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Tab
     - Filter groups
   * - "Projects"
     - "Access", "Manager" (the Project's creator)
   * - "Materials"
     - "Type" ("Crystal" or "Molecule"), "Project", "Created by"
   * - "Jobs"
     - "Status", "Software", "Software / Calculation", "Created by"
   * - "Properties"
     - "Project", "Created by"

.. note::

   The lists on the Project details screen have the same search and filter
   controls. When a list already covers a single Project, the "Project"
   filter is hidden.

------------------------------
Notes
------------------------------

- To see the latest Job status or other changes, click the refresh icon to
  the right of the tabs or reload the page. **The lists do not refresh automatically.**
- If you see "The lists could not be loaded", a count of zero may indicate a
  connection problem. Check your connection, then click "Reload" in the message.
- If your tenant is restricted, a warning appears at the top of the screen
  and you cannot create Projects, Materials or Jobs. See :doc:`runjob`.
