==========
HR Hospital
==========

.. |badge_license| image:: https://img.shields.io/badge/license-LGPL--3-blue.png
   :target: https://www.gnu.org/licenses/lgpl-3.0-standalone.html
   :alt: License: LGPL-3

|badge_license|

Hospital management module for Odoo 19.

Features
========

* **Doctors**: profiles, categories, specialties, mentor/intern hierarchy.
* **Patients**: profiles with personal doctor history, insurance details.
* **Diseases**: hierarchical disease classifier (parent/child).
* **Visits**: planned/done/cancelled workflow with epicrisis, statistics.
* **Wizards**: mass-reassign personal doctor, visit report, disease monthly report.
* **Views**: list, form, calendar, kanban (with menu), pivot, graph, search,
  hierarchical searchpanel.
* **PDF Report** for doctors with colored visit-status badges
  (Planned/Done/Cancelled).
* **Multi-level access control**:

  * Patient — read own visits
  * Intern — read/edit own visits
  * Doctor — read/edit own + interns' visits
  * Manager — view all visits
  * Administrator — full access (delete)

* **Ukrainian translation** including disease classifier names.
* **Test coverage** for doctor mentor constraints, intern detection, age
  computation and disease hierarchy display.

Installation
============

#. Clone the repository into your ``custom_addons`` folder.
#. Update the Odoo apps list.
#. Install the ``hr_hospital`` module from the Apps menu.

Usage
=====

Open the **Hospital** menu after installation. Demo data provides three
patients, five doctors (including interns), six diseases, and twelve visits
to explore the workflows.

Bug Tracker
===========

Report issues on the GitHub repository:
https://github.com/IvanYasko/hr_hospital/issues

Credits
=======

Author
------

* Ivan Yasko <yaskoo.ivan@gmail.com>

License
-------

This module is licensed under LGPL-3.
