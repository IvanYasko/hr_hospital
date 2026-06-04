# hr_hospital

Odoo 19 module for hospital management.

## Features

- **Doctors** registry with mentor relationship
- **Patients** registry with personal data
- **Diseases** catalog (master data, pre-loaded)
- **Patient Visits** tracking (doctor + patient + disease)
- Full access for `base.group_user` group
- Form and list views for all models
- Top-level **Hospital** menu with submenus

## Installation

1. Copy the `hr_hospital` folder to your custom_addons directory:
   ```
   ~/odoo-source/custom_addons/hr_hospital
   ```

2. Make sure `custom_addons` is in your `--addons-path`.

3. Create a database (or use existing):
   ```bash
   createdb -U odoo hospital_dev
   ```

4. Start Odoo with the module installation flag:
   ```bash
   cd ~/odoo-source
   source venv/bin/activate
   python odoo-bin -d hospital_dev \
     --db_host=localhost --db_user=odoo --db_password= \
     --addons-path=addons,custom_addons \
     --http-port=8069 \
     --without-demo=False \
     -i hr_hospital
   ```

5. Open http://localhost:8069, log in as `admin` / `admin`, click the **Hospital** menu.

## Structure

```
hr_hospital/
├── __init__.py
├── __manifest__.py
├── README.md
├── models/
│   ├── __init__.py
│   ├── hr_hospital_disease.py
│   ├── hr_hospital_doctor.py
│   ├── hr_hospital_patient.py
│   └── hr_hospital_visit.py
├── security/
│   └── ir.model.access.csv
├── views/
│   ├── hr_hospital_disease_views.xml
│   ├── hr_hospital_doctor_views.xml
│   ├── hr_hospital_patient_views.xml
│   ├── hr_hospital_visit_views.xml
│   └── hr_hospital_menus.xml
├── data/
│   └── hr_hospital_disease_data.xml      # master data: 3 diseases
└── demo/
    ├── hr_hospital_doctor_demo.xml       # demo: 3 doctors
    └── hr_hospital_patient_demo.xml      # demo: 3 patients
```

## License

LGPL-3
