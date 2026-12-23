==============================
Inviting new users
==============================

.. note::

   This chapter covers Quloud Ver.7.0.4 (checked on December 23, 2026).

Every Quloud user belongs to a tenant. As an Owner, you can invite people
to your tenant to build models, run materials simulations and share results.
For the definitions of tenant and role, see "Terms" in :doc:`introduction`.

------------------------------
View the users in your tenant
------------------------------

Click the gear icon ("Settings") in the header and choose "Users".

.. figure:: images/v70/invitation_users_list.png
   :alt: The Users list shows names, email addresses, roles and sign-in dates. Each Member row has Show User, Edit User and Delete User buttons.

   Users in the tenant

The "Role" column shows "Owner" or "Member". The "Last sign in at" column
shows when each user last signed in. Only Owners see the options to edit and
delete users.

.. list-table::
   :header-rows: 1
   :widths: 26 74

   * - Button
     - Action
   * - "Show User"
     - View the user's name and its kana reading, along with their email address and role.
   * - "Edit User"
     - Change the user's role to Owner or Member.
   * - "Delete User"
     - Choose whether to transfer the user's data. You cannot delete yourself or another Owner.

To keep the data, select another user to take over the Projects, Materials and Jobs.

.. warning::

   If you delete a user without transferring their data, any Collabo Project they created is deleted for all participants.
   The calculation data is deleted. Quloud transfers the Job records needed for
   the point history to the remaining Owner whose account was created first.
   This action is permanent.

When you first sign in to your new tenant, you are its only user. See
:doc:`signup` and :doc:`signin` for those first steps. To add other users,
send invitations as described below.

------------------------------
Invite a new user
------------------------------

As an Owner, open "Settings" in the header and choose "Invitation".

.. figure:: images/v70/invitation_list_initial.png
   :alt: The Invitation list shows Approve and Deny beside a Pending invitation and Resend beside an Approved invitation. The envelope icon is above the list on the right.

   Invitation list

Only Owners see the envelope icon for registering an invitation and the row
buttons for approving, denying or resending it.

##############################
Register the email address
##############################

Click the envelope icon at the top right of the list to open "Invite Member".

.. figure:: images/v70/invitation_invite_dialog.png
   :alt: The Invite Member dialog has a required Email field above the Cancel and Register buttons.

   Invite Member dialog

Enter the email address of the person you want to invite and click "Register".
The invitation appears in the list as "Pending". **You must approve the
invitation to send the email.**

##############################
Send the invitation email
##############################

For a "Pending" invitation, choose one of the following actions.

- Click "Approve" to send the invitation email to the registered address.
  The status changes to "Approved". If Quloud cannot send the email, it
  displays the reason and the status stays "Pending". Wait a while, then
  click "Approve" again.
- Click "Deny" to delete the invitation. You can delete an invitation only
  while it is pending.

To send an "Approved" invitation again, click "Resend".

.. note::

   **Resending an invitation invalidates the previous link.** Each invitation
   email contains a new link. Ask the recipient to use the most recent email.

##############################
Find a completed invitation
##############################

By default, the list shows only "Pending" and "Approved" invitations. To see
people who have finished registering, click the magnifying glass at the top
right and select "Invited" in the status filter.

--------------------------------------
Register after receiving an invitation
--------------------------------------

If you received an invitation, open the link in the email. The registration
page is in Japanese. It shows the tenant you are joining and the email
address the Owner registered for you.

.. note::

   **An invitation link is valid for seven days from the time the email is sent.**
   If it expires, ask an Owner of the tenant to click "Resend".

The form has six fields, all required. Complete them from top to bottom.

#. Enter your last name, then your first name.
#. Enter your last and first names again in katakana or Latin letters.
#. Enter a new password, then enter it again to confirm.

Click the button at the bottom of the form (Register) to open the sign-in
page. Enter the invited email address and the password you just set.
See :doc:`signin`.

After registration, the invitation status changes to "Invited" and your
account appears in the user list with the Member role. If you need the Owner
role, an Owner can change it using "Edit User" in the list.
