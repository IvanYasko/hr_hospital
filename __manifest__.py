{
    'name': 'HR Hospital',
    'version': '19.0.1.0.0',
    'summary': 'Hospital management: doctors, patients, diseases, visits',
    'description': """
HR Hospital
===========
Module for hospital automation:
- Doctors registry
- Patients registry
- Diseases catalog
- Patient visits tracking
    """,
    'author': 'Ivan Yasko',
    'website': 'https://github.com/IvanYasko',
    'license': 'LGPL-3',
    'category': 'Healthcare',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'data/hr_hospital_disease_data.xml',
        'views/hr_hospital_doctor_views.xml',
        'views/hr_hospital_patient_views.xml',
        'views/hr_hospital_disease_views.xml',
        'views/hr_hospital_visit_views.xml',
        'views/hr_hospital_menus.xml',
    ],
    'demo': [
        'demo/hr_hospital_doctor_demo.xml',
        'demo/hr_hospital_patient_demo.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
