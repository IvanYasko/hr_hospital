from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HrHospitalDoctor(models.Model):
    _name = 'hr.hospital.doctor'
    _description = 'Doctor'
    _inherit = ['hospital.medic.info']

    name = fields.Char(string='Name', required=True)
    specialty = fields.Char(string='Specialty')
    phone = fields.Char(string='Phone')
    category_id = fields.Many2one(
        comodel_name='hospital.doctor.category',
        string='Category',
    )
    user_id = fields.Many2one(
        comodel_name='res.users',
        string='System User',
    )
    is_intern = fields.Boolean(
        string='Is Intern',
        compute='_compute_is_intern',
        store=True,
    )
    mentor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Mentor',
        domain="[('is_intern', '=', False), ('id', '!=', id)]",
        help='Doctor who supervises an intern',
    )

    @api.depends('category_id', 'category_id.name')
    def _compute_is_intern(self):
        for record in self:
            cat = record.category_id
            record.is_intern = bool(
                cat and 'intern' in (cat.name or '').lower()
            )

    @api.constrains('mentor_id', 'is_intern')
    def _check_mentor_not_intern(self):
        for record in self:
            if record.mentor_id and record.mentor_id.is_intern:
                raise ValidationError(
                    "A mentor cannot be an intern."
                )
            if record.is_intern and record.mentor_id and record.mentor_id.id == record.id:
                raise ValidationError(
                    "Doctor cannot be a mentor for themselves."
                )
