=========
Changelog
=========

19.0.5.0.0 (2026-06-04)
=======================

* Added access groups: Patient, Intern, Doctor, Manager, Administrator
  (inheriting from each other).
* Added record rules: patients see only own visits; interns own; doctors own
  and their interns'; managers all; administrators full access.
* Added Ukrainian translation including disease classifier names.
* Added unit tests for ``_compute_is_intern``, ``_check_mentor_not_intern``,
  ``_compute_age`` and disease hierarchical display name.
* Added docstrings to all models and methods.
* Added README.rst, changelog.rst, static/description/index.html.

19.0.4.0.0 (2026-06-04)
=======================

* Added PDF report for doctors with colored status badges and visit history.
* Extended doctor kanban view with category badge, list of interns and
  standard record-management dropdown menu.

19.0.3.0.0 (2026-06-04)
=======================

* Added views: calendar, pivot, graph, searchpanel, kanban with grouping.
* Added Disease Monthly Report wizard (Print menu on doctor list/form).
* Added 6 demo visits and 2 demo interns.

19.0.2.0.0 (2026-06-04)
=======================

* Added abstract ``hospital.medic.info`` mixin (blood group, gender,
  birth date, computed age).
* Added doctor categories and personal-doctor history.
* Added hierarchical diseases (``_parent_store``).
* Added wizards: mass-reassign personal doctor, visit report.

19.0.1.0.0 (2026-06-04)
=======================

* Initial release: doctors, patients, diseases, visits with basic
  list/form views and demo data.
