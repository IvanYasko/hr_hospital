from odoo import fields, models


class HrHospitalDoctorCategory(models.Model):
    _name = 'hospital.doctor.category'
    _description = 'Doctor Category'
    _order = 'sequence, name'

    name = fields.Char(string='Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    doctor_ids = fields.One2many(
        comodel_name='hr.hospital.doctor',
        inverse_name='category_id',
        string='Doctors',
    )

    _sql_constraints = [
        (
            'name_unique',
            'UNIQUE(name)',
            'Doctor category name must be unique.',
        ),
    ]
