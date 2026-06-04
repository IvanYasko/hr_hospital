# hr_hospital

Odoo 19 module for hospital management — extended version (Block 3).

## Features

### Models
- **Doctor Category** (`hospital.doctor.category`) — with SQL unique-name constraint and 3 master records (Intern, Specialist, Top Category)
- **Personal Doctor History** (`hospital.doctor.history`) — tracks patient↔doctor assignments with onchange validation and computed display_name
- **Medic Info** (`hospital.medic.info`) — abstract mixin (blood group, gender, birth date, age)
- **Patient** — extends medic info, adds personal doctor / history / insurance policy
- **Doctor** — extends medic info, adds category, system user, computed `is_intern` flag, mentor with constraints
- **Visit** — adds status (planned/done/cancelled), planned & actual dates, HTML summary, disease link; cannot edit dates/doctor or delete/archive a Done visit
- **Disease** — hierarchical (parent_id + parent_store), display_name shows full path, anti-recursion check

### Wizards (TransientModel)
- **Mass Reassign Personal Doctor** — from Patients list "Action" menu, updates personal doctor and creates history records
- **Visit Report** — from Doctors and Patients (list/form) "Action" menu, auto-fills selected records, returns filtered visit list

## Installation

```bash
mkdir -p ~/odoo-source/custom_addons
# Copy hr_hospital folder into ~/odoo-source/custom_addons/

cd ~/odoo-source
source venv/bin/activate

# Fresh database recommended (drop old hospital_dev first if you had it)
dropdb -U odoo hospital_dev 2>/dev/null
createdb -U odoo hospital_dev

python odoo-bin -d hospital_dev \
  --db_host=localhost --db_user=odoo --db_password= \
  --addons-path=addons,custom_addons \
  --http-port=8069 \
  --without-demo=False \
  -i hr_hospital
```

Open http://localhost:8069 → log in `admin`/`admin` → menu **Hospital**.

## Structure

```
hr_hospital/
├── __init__.py, __manifest__.py, README.md, .gitignore
├── models/
│   ├── hospital_medic_info.py            # abstract mixin
│   ├── hr_hospital_disease.py             # hierarchical
│   ├── hr_hospital_doctor_category.py
│   ├── hr_hospital_doctor.py
│   ├── hr_hospital_patient.py
│   ├── hr_hospital_doctor_history.py
│   └── hr_hospital_visit.py
├── wizards/
│   ├── mass_reassign_doctor_wizard.py
│   ├── mass_reassign_doctor_wizard_views.xml
│   ├── visit_report_wizard.py
│   └── visit_report_wizard_views.xml
├── security/
│   └── ir.model.access.csv
├── views/   (1 file per model + menus)
├── data/    (master: 3 diseases, 3 doctor categories)
└── demo/    (5 diseases hierarchy, 3 doctors, 3 patients, 4 history, 6 visits)
```

## License

LGPL-3
