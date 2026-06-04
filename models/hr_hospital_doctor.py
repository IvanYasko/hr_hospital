"""Doctor model with mentor/intern hierarchy and quick-action helpers."""

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HrHospitalDoctor(models.Model):
    """Hospital doctor with category, mentor relation, and visit/patient access.

    Doctors flagged with a category whose name contains ``intern`` (case
    insensitive) cannot themselves act as mentors.
    """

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
        help='Used by record rules to identify the doctor in the system.',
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
        """Compute a comma-separated string of intern names for kanban."""
        for record in self:
            record.intern_names = ', '.join(
                record.intern_ids.mapped('name')
            )

    @api.depends('category_id', 'category_id.name')
    def _compute_is_intern(self):
        """Mark a doctor as intern when their category name contains 'intern'."""
        for record in self:
            cat = record.category_id
            record.is_intern = bool(
                cat and 'intern' in (cat.name or '').lower()
            )

    @api.constrains('mentor_id', 'is_intern')
    def _check_mentor_not_intern(self):
        """Ensure a mentor is not themselves an intern, nor self-mentoring.

        :raises ValidationError: If the chosen mentor is an intern or self.
        """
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
        """Open a new visit form pre-filled with this doctor.

        :return: Window action that creates a new visit linked to this doctor.
        :rtype: dict
        """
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
