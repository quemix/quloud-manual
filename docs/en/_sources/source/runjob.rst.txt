.. _runjob-section:

==============================
Running calculation Jobs
==============================

.. note::

   This chapter covers Quloud Ver.7.0.4 (checked on December 23, 2026).

------------------------------
Overview
------------------------------

For a Job that uses compute nodes, submit the Job in two steps.

1. Click "Run Job" and select compute resources (CPU, HPC or GPU) and an execution time limit.
2. Check the estimated points in the dialog, then click "Run" to submit the Job.

"Effective Mass" runs on the Quloud server. It requires no resource selection
and consumes no points.

.. note::

   In Ver.6.1.2, you entered the MPI process count, thread count, node count
   and time limit as numbers. In Ver.7.0, select a configuration from the
   cards or tables. The dialog displays the point rate and the estimated
   points for your time limit. To enter values directly, click "Open Advanced Settings".

------------------------------
Prerequisites
------------------------------

- The Job must have the status "Registered". To register one, see :doc:`calculation`.
- Your tenant must be able to run Jobs. If it has no points left, has exceeded
  its storage limit or is outside its contract period, "This tenant is restricted"
  appears at the top of the screen and you cannot run Jobs.
- You must have enough points for the run. See "Point consumption" below.

------------------------------
Procedure
------------------------------

###############################
1. Open the Job you want to run
###############################

On the Material details screen, select "Job" from the left menu and click
the Job name in the list. If its status is "Registered", "Run Job" appears
at the top right of the Job details screen.

.. figure:: images/v70/runjob_detail_registered.png
   :alt: Edit Job, Copy Job, Delete Job and Run Job appear at the top right. Job summary shows Registered, with dashes for Started, Finished and Elapsed. Results reads "The job has not been run yet."

   Job details before a run

You can also open the run dialog from the Job list. Open the three-dot menu (⋮) at
the right end of the Job's row and select "Run".

##############################
2. Select compute resources
##############################

For an "Effective Mass" Job, "Run Job" opens the "Submit Job" card. Click
"Run". The calculation usually takes a few seconds to a little over ten seconds.

.. figure:: images/v70/runjob_dialog_inprocess.png
   :alt: The Submit Job card explains that effective mass runs on the Quloud server in seconds and consumes no points. It has Cancel and Run buttons and no resource settings.

   Submit Job card for a Job that does not use compute nodes (Effective Mass)

.. note::

   This screenshot shows the Japanese interface.

For Jobs that use compute nodes, such as "Electrostatic Potential", "Run
Job" opens the "Submit Job — Select Instance" dialog. Select "CPU", "HPC"
or "GPU" at the top, then choose one configuration in that category.

.. figure:: images/v70/runjob_dialog_cpu.png
   :alt: The CPU tab shows six cards with vCPU counts from 2 to 64, memory and point rates per minute. Minute-based and the 2 vCPU card are selected. The execution time limit and estimated points appear below.

   CPU category in the Submit Job — Select Instance dialog

Each card or table cell shows the hourly point rate in "Hour-based" mode.
Switch between "Hour-based" and "Minute-based" at the top right to change
the units for both the rate and the execution time limit.

++++++++++++++++++++++++++++++
CPU category
++++++++++++++++++++++++++++++

For calculations on a single node, choose 2, 4, 8, 16, 32 or 64 vCPUs.
Memory depends on the vCPU count, from 4 GiB for 2 vCPUs to 128 GiB for 64.

++++++++++++++++++++++++++++++
HPC category
++++++++++++++++++++++++++++++

Use this category for calculations that span nodes. Choose 1, 2 or 4 nodes
for "Standard" (64 vCPUs, 128 GiB and 200 Gbps per node) or for either of
the two "High-end" configurations.

.. figure:: images/v70/runjob_dialog_hpc.png
   :alt: The HPC tab shows Standard cards for 1, 2 and 4 nodes, with 2 nodes selected. A High-end table lists the High and Extra High rates for each node count. Cluster and Spread placement options appear below.

   HPC category with two nodes selected

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - High-end model
     - Resources per node
   * - High
     - 96 vCPUs / 192 GiB / 300 Gbps
   * - Extra High
     - 192 vCPUs / 384 GiB / 600 Gbps

**Selecting two or more nodes displays "Placement (2+ nodes)".** "Cluster
(fastest)" places the nodes close together for faster communication.
"Spread (availability priority)" prioritizes finding available nodes.

++++++++++++++++++++++++++++++
GPU category
++++++++++++++++++++++++++++++

For calculations that use GPUs, select a table cell for the model (GPU
memory) and number of GPUs you need.

.. figure:: images/v70/runjob_dialog_gpu.png
   :alt: The GPU tab shows point rates for 1, 4 or 8 GPUs for each model, Middle High (24 GB, A10G), High (48 GB, L40S) and Extra High (96 GB, RTX 6000). One Middle High GPU is selected.

   GPU category

.. note::

   This screenshot shows the Japanese interface.

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Model
     - GPU memory
     - GPU counts
   * - Middle High
     - 24 GB (A10G)
     - 1 / 4 / 8
   * - High
     - 48 GB (L40S)
     - 1 / 4 / 8
   * - Extra High
     - 96 GB (RTX 6000)
     - 1 / 4 / 8

**GPU availability depends on the engine.** If the GPU tab is disabled,
hover over it to see "This software does not support the GPU tier."

Some engines support only one GPU. The columns for other counts are
disabled, and a note below the table lists the available count.

**Psi4 and LAMMPS with a SevenNet, FairChem UMA or CHGNet interatomic
potential run as a single process.** A note at the top of the CPU and HPC
tabs explains this limit.

- In the CPU and HPC categories, the MPI process count is fixed at 1. The
  thread count sets the degree of parallelism.
- In simple settings, selecting a card sets the thread count to the vCPU count.
- In the CPU category, if you change the thread count in advanced settings,
  Quloud uses the instance with the fewest vCPUs that can supply both the
  threads and the memory requested.
- In the HPC category, you can select only one node.

###############################
3. Set the execution time limit
###############################

At the bottom of the dialog, enter the time allowed for the calculation in
"Execution Time Limit (--time)". The maximum depends on the category and unit.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Category
     - Maximum execution time limit
   * - CPU
     - 71 hours in hour-based mode or 4315 minutes in minute-based mode
   * - HPC
     - 47 hours in hour-based mode or 2875 minutes in minute-based mode
   * - GPU
     - 47 hours in hour-based mode or 2875 minutes in minute-based mode

The dialog footnote gives the overall limits of 72 hours for CPU and 48 hours
for HPC and GPU. Quloud reserves five minutes of each limit to transfer output.
Hour-based mode rounds the remaining time down to whole hours.

**At the limit, Quloud stops the calculation and transfers the available
output before ending the Job.** The calculation is incomplete. The transfer
can take up to 5 minutes. "Estimated Points (computation stops at the
specified time)" shows the selected rate multiplied by the time limit. If
the Job reaches the limit, the transfer time also counts toward the run
time, so actual point consumption can exceed this estimate.

##############################
4. Submit the Job
##############################

Click "Run". On success, Quloud displays "Submit succeeded." and changes the
status to "Submitted". If your balance is below the estimated points, Quloud
does not submit the Job and displays "Insufficient points for execution."

------------------------------
Advanced settings
------------------------------

To enter the MPI process count, thread count and memory directly, click
"Open Advanced Settings" at the top right of the dialog.

.. figure:: images/v70/runjob_dialog_advanced.png
   :alt: A CPU badge appears beside Computer Setting & Run. MPI × Threads is limited to 64. Nodes and Required VCPUs are read-only. Memory is in GiB. The time limit is set to 60 minutes in Minute-based mode, with a maximum of 4315 minutes and an Hour-based option.

   Advanced compute resource settings

- The form starts with values from the category you just selected. The
  badge beside the title identifies the category.
- Quloud calculates "Required VCPUs" from the MPI process count, threads
  and memory. You cannot enter it directly.
- Set the time limit in hours or minutes. The maxima are the same as in
  simple settings. See "3. Set the execution time limit".
- For Psi4 and for LAMMPS with SevenNet, FairChem UMA or CHGNet, the MPI
  process count is fixed at 1.
- Click "Back to Simple Settings" to return to the cards and tables.

------------------------------
Results
------------------------------

Track the Job's progress by its status.

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Status
     - Meaning
   * - Registered
     - The Job is registered and has not run. Only Jobs with this status can be submitted.
   * - Submitted
     - The compute server has received the Job and it is waiting to run.
   * - Prepared
     - A compute node failed and the Job is waiting to resume. After three node
       failures, or if the Job has not resumed 30 minutes after the last failure,
       Quloud stops the Job and changes its status to "Failed". In this case
       the Job consumes no points.
   * - Running
     - The calculation is in progress.
   * - Succeeded
     - The calculation finished successfully.
   * - Failed
     - The calculation ended abnormally.
   * - Timeout
     - The calculation reached its time limit and stopped.
   * - Cancelled
     - The Job was cancelled.

Check the status and times in "Job summary" on the Job details screen.

.. figure:: images/v70/runjob_summary_succeeded.png
   :alt: Job summary shows Succeeded, the start and finish times, 10.387 seconds elapsed, software, workflow, and creation and update dates. Below it, the green Calculation Result card shows OK and code QE_SUCCESS. Results has three step tabs and a Parse Results button.

   Job summary after a successful run

"Elapsed" is the number of seconds between the start and finish times.
The time from submission to completion also includes the handoff to the compute
server and the retrieval of results. These intervals account for the difference
from "Elapsed".

Select "Compute" in the left menu to see the resources used for the Job.

.. figure:: images/v70/runjob_compute_resource.png
   :alt: The Compute card shows Small Test, CPU type graviton, one node, four MPI processes, one OpenMP thread, 8 GB of memory and a time limit of 24 hours. The Log section appears below.

   Compute resources used for the Job

For instructions on viewing results, see :doc:`visualization`.

.. note::

   **The Job details screen refreshes about every 20 seconds while the status
   is "Submitted", "Prepared" or "Running".** The status in "Job summary",
   the log and the file list all update. Updates pause while you are viewing
   another browser tab.

   **List screens, including the Job lists on the Project details screen
   and the home screen, do not refresh automatically.** Reload the page to
   see status changes there.

Select "Log" on the Job details screen to see the calculation log. **During a
run, the end of the log updates about every 20 seconds while you are viewing
the screen.** For help interpreting the log, see :doc:`files`.

------------------------------
Cancel a Job
------------------------------

For a "Submitted", "Prepared" or "Running" Job, click "Cancel Job" at the
top right. The confirmation asks whether to cancel the execution of the
named Job. Click "Cancel Job" to stop the calculation on the compute server.
Quloud displays "Cancellation requested." and the status changes to
"Cancelled" shortly afterward. Click "Back" to close the dialog and let the
Job continue. Selecting "Cancel" from the Job's three-dot menu (⋮) opens
the same confirmation.

When you cancel a running Job, Quloud retrieves the output files written so
far. Open "Files" on the Job details screen to see what it retrieved. The
"Calculation Result" card displays an interruption warning. If the output
is large and the node stops before the transfer finishes, only part of the
output may be available.

A cancelled Job consumes points for the time it ran.

------------------------------
Continue a Job
------------------------------

OpenMX and HybMD Jobs can resume from the end of a previous run. The status
of the original Job determines whether it can be continued.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Engine
     - Eligible status
   * - OpenMX
     - Failed / Timeout / Cancelled
   * - HybMD
     - Succeeded / Failed / Timeout / Cancelled

For an eligible Job, click "Continue Job" at the top right.

- The same dialog as "Run Job" opens. Select the resources and time limit for the new
  run, then click "Continue & Run".
- **You cannot change the inputs.** The new run uses the original Job's results.
- The continuation is a separate Job. "Continuation history" on the Job
  details screen shows its relationship to the original.

HybMD can also extend a successful MD run. The new Job receives a copy of
the restart trajectory, including the recorded positions and velocities.
A positive random seed normally increases by 1. A zero or blank seed stays
as it was. See "Notes on HybMD" in :doc:`specifications`.

"Continue Job" appears only for eligible Jobs.

Magnetic Monte Carlo in Quloud-Mag has no "Continue Job". Instead, you may be able to continue a
"Timeout" or "Cancelled" Job by copying it with "Copy Job" (choose "Output files" as the
source) and running the copy. For the conditions, see "Notes on Quloud-Mag" in
:doc:`specifications`.

------------------------------
Point consumption
------------------------------

"Effective Mass" consumes no points. The following rules apply to Jobs that
use compute nodes, including "Electrostatic Potential". Check your balance
under "Usage information" (ⓘ) in the header or on the "Usage Status" screen.
See :doc:`header`.

##############################
Points reserved at submission
##############################

When you submit a Job, Quloud reserves the amount shown under "Estimated
Points". These points are unavailable to other Jobs until this one ends.

**To submit a Job, you need enough points to run it for the full time limit.**
Your balance, minus the points reserved for running Jobs, must cover the estimate.

##############################
Points charged at completion
##############################

When the Job ends, Quloud charges for the time it actually ran. If it ends
early, the unused part of the reservation returns to your balance.

- Runs under 60 seconds are charged as 60 seconds.
- Disk usage also consumes points.

------------------------------
Notes
------------------------------

- **A calculation stops when it reaches the time limit.** Allow enough time
  when you run a large system.
- **You cannot edit a submitted Job.** "Edit Job" appears only for a
  "Registered" Job. To rerun a Job with different inputs, select "Copy Job"
  and edit the copy.
- **You cannot delete a Job while it is active.** "Delete Job" is hidden for
  "Submitted", "Prepared" and "Running" Jobs. You can delete a Job after it ends.
- If you select "Output files" as the source in "Copy Job", wait for the
  input files to finish copying before running the new Job. The Job details
  screen shows the copy in progress and disables "Run Job". Large outputs
  can take tens of minutes to copy. Deleting the new Job during the copy
  displays "Copy cancelled." To start again, select "Copy Job" on the original.
- If your tenant has disabled the engine, "Run Job" is disabled and the
  screen shows "The selected engine has been disabled."
- See :doc:`specifications` for restrictions and known issues by engine.
