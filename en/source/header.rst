==============================
Header menu
==============================

.. note::

   This chapter covers Quloud Ver.7.0.3 (checked on December 1, 2026).

------------------------------
Overview
------------------------------

The same header appears throughout Quloud after you sign in. Click the Quloud
logo on the left to return to the home screen. The five icons on the right
appear in the order shown below.

.. figure:: images/v70/header_icons.png
   :alt: The Quloud logo and version are on the left. On the right are an information icon, a question mark, a clipboard, a gear and an account avatar.

   Quloud header

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Icon
     - Name
     - What you can do
   * - Circled i
     - "Notices"
     - Read announcements from Quloud. A badge shows the number of unread notices.
   * - Circled question mark
     - "Help"
     - Open the manual, examples, technical notes, inquiry form or terms of service.
   * - Clipboard
     - "Usage information"
     - Check your tenant's point balance, expiration date and storage usage.
   * - Gear
     - "Settings"
     - View users, invitations, usage and orders.
   * - Avatar
     - "Account"
     - Open your profile or sign out.

------------------------------
Notices
------------------------------

Click the circled i to read announcements from Quloud. When you have unread
notices, the number appears on the icon.

.. figure:: images/v70/header_notices.png
   :alt: The Notices screen has Date and Content columns. The empty table reads "No data available".

   Notices list

Important notices also appear in a dialog when you open the home screen.

------------------------------
Help
------------------------------

Click the circled question mark to open the "Help" menu. Each item opens in
a new browser tab.

.. figure:: images/v70/header_help_menu.png
   :alt: The Help menu lists Manual, Examples, Technical notes, Inquiry and Terms of service.

   Help menu

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - Menu item
     - What it opens
   * - "Manual"
     - This manual.
   * - "Examples"
     - A collection of example calculations.
   * - "Technical notes"
     - A site with technical explanations.
   * - "Inquiry"
     - The inquiry form.
   * - "Terms of service"
     - A PDF of the terms of service.

##############################
Inquiry
##############################

.. figure:: images/v70/header_inquiry_form.png
   :alt: The Inquiry form shows the signed-in user's name and email, a Japanese category option, Title and Content fields, and a Confirm button.

   Inquiry form

Quloud fills in your name and email address. The options in the "Category"
list appear in Japanese. The four options cover service, technical questions,
pricing and other inquiries. Select a category,
enter the subject in "Title" and your message in "Content", then click
"Confirm". Review the inquiry and click "Submit". You will receive a copy
by email.

------------------------------
Usage information
------------------------------

Click the clipboard icon for a summary of your tenant's usage.

.. figure:: images/v70/header_information_dialog.png
   :alt: The Usage information dialog shows Points, Expiration Date and Storage used out of the total allowance, with a Close button below.

   Usage information dialog

- "Points" shows the tenant's remaining balance. A balance of zero or less
  appears in red and prevents you from running Jobs. See :doc:`runjob`.
- "Expiration Date" shows when the contract ends.
- "Storage" shows the space used and the tenant's limit. The timing of an
  update depends on what changed.

  - When you delete a Job, Material or Project, its size is removed from the total.
  - When a Job ends, Quloud measures its files and updates the total.
  - Uploaded files and newly created Materials are added when Quloud
    recalculates the total once a day.

------------------------------
Settings
------------------------------

Click the gear icon to open the tenant management menu.

.. figure:: images/v70/header_settings_menu.png
   :alt: The Settings menu for an Owner lists Users, Invitation, Usage Status and Orders.

   Settings menu

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - Menu item
     - What it opens
   * - "Users"
     - The list of users in the tenant. See :doc:`invitation`.
   * - "Invitation"
     - Invitations for new users. See :doc:`invitation`.
   * - "Usage Status"
     - Details of point and storage usage.
   * - "Orders"
     - Contract and point purchase history. **Only Owners see this item.**

##############################
Usage Status
##############################

.. figure:: images/v70/header_usage_status.png
   :alt: At the top of Usage Status, Point Balance shows the number of points remaining and Storage shows space used out of the total allowance.

   Point balance and storage usage

Below the balance and storage summary are two tabs, "Point" and "Storage".

Open "Point" to see credits and deductions, most recent first. Filter the
history by "User" or "Type".

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Type
     - Meaning
   * - "Contract Grant"
     - Points granted under the contract.
   * - "Purchase"
     - Additional points purchased.
   * - "Carry Over"
     - Points carried over from the previous contract period.
   * - "Compensation", "Manual Adjustment"
     - Adjustments made by Quloud staff.
   * - "Job Usage"
     - Points spent running a Job. Click the Job name to open it.
   * - "Expiration"
     - Points that reached their expiration date.
   * - "Trial End"
     - An adjustment made when the trial ended.

When a user leaves the tenant, the Job records retained for point history
pass to the remaining Owner whose account was created first. For those "Job Usage"
entries, the "Reason" column includes a Japanese note meaning "deleted jobs
of a user who has left".

Open "Storage" to see the space used by each Material and Job and when each
was last used.

##############################
Orders
##############################

.. figure:: images/v70/header_orders.png
   :alt: The Orders table has Date, Type and Detail columns. Contract rows show the start and end dates of each contract period.

   Contract history on the Orders screen

Owners can use "Orders" to review contracts and point purchases.

------------------------------
Account
------------------------------

Click the avatar at the far right of the header to open "Profile" or
"Sign Out". See :doc:`signin` for sign-out instructions.

##############################
Profile
##############################

.. figure:: images/v70/header_profile.png
   :alt: The Profile screen shows the user's tenant, email, role, names and job title. A key icon and a pencil icon appear at the top right.

   Profile screen

Open "Profile" to view your account details. Use the icons at the top right
to make changes.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Icon
     - Action
   * - Pencil
     - Edit your last name, first name, their kana spellings, job title or display language.
   * - Key
     - Change your password.

**You cannot change your tenant, email address or role in your profile.**
To change them, contact a tenant Owner or Quloud support.

You can choose "Japanese" or "English" as your display language.

------------------------------
Notes
------------------------------

- Only Owners see "Orders" in the "Settings" menu.
- If your tenant has a point balance of zero or less, exceeds its storage
  limit, or is outside its contract period, a warning appears at the top of
  the screen. You cannot create Projects, Materials or Jobs, or run Jobs,
  while the restriction applies. See :doc:`runjob`.
