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
    # Reverse relation: doctors mentored by this doctor
    intern_ids = fields.One2many(
        comodel_name='hr.hospital.doctor',
        inverse_name='mentor_id',
        string='Interns',
    )
    visit_ids = fields.One2many(
        comodel_name='hr.hospital.visit',
        inverse_name='doctor_id',
        string='Visits',
    )
    patient_ids = fields.One2many(
        comodel_name='hr.hospital.patient',
        inverse_name='personal_doctor_id',
        string='Personal Patients',
    )
    intern_names = fields.Char(
        string='Intern Names',
        compute='_compute_intern_names',
    )

    @api.depends('intern_ids', 'intern_ids.name')
    def _compute_intern_names(self):
        for record in self:
            record.intern_names = ', '.join(
                record.intern_ids.mapped('name')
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
            if record.mentor_id and record.mentor_id.id == record.id:
                raise ValidationError(
                    "Doctor cannot be a mentor for themselves."
                )

    def action_create_visit(self):
        """Quick-create a visit from doctor card/kanban."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'New Visit',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'form',
            'target': 'current',
            'context': {
                'default_doctor_id': self.id,
                'default_state': 'planned',
            },
        }
