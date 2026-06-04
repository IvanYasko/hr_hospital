{
    'name': 'HR Hospital',
    'version': '19.0.3.0.0',
    'summary': 'Hospital management: doctors, patients, diseases, visits',
    'description': """
HR Hospital
===========
Hospital automation:
- Doctors, Patients, Diseases (hierarchical), Visits
- Doctor categories, personal-doctor history
- Abstract medical info mixin
- Wizards: mass reassign personal doctor, visit report, disease report
- Multiple views: list, form, calendar, kanban, pivot, graph, search, searchpanel
    """,
    'author': 'Ivan Yasko',
    'website': 'https://github.com/IvanYasko',
    'license': 'LGPL-3',
    'category': 'Healthcare',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/hr_hospital_disease_data.xml',
        'data/hr_hospital_doctor_category_data.xml',
        'views/hr_hospital_doctor_category_views.xml',
        'views/hr_hospital_doctor_views.xml',
        'views/hr_hospital_patient_views.xml',
        'views/hr_hospital_disease_views.xml',
        'views/hr_hospital_visit_views.xml',
        'views/hr_hospital_doctor_history_views.xml',
        'wizards/mass_reassign_doctor_wizard_views.xml',
        'wizards/visit_report_wizard_views.xml',
        'wizards/disease_report_wizard_views.xml',
        'views/hr_hospital_menus.xml',
    ],
    'demo': [
        'demo/hr_hospital_disease_demo.xml',
        'demo/hr_hospital_doctor_demo.xml',
        'demo/hr_hospital_patient_demo.xml',
        'demo/hr_hospital_doctor_history_demo.xml',
        'demo/hr_hospital_visit_demo.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
