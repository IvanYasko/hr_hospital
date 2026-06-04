from odoo import api, fields, models


class HrHospitalPatient(models.Model):
    _name = 'hr.hospital.patient'
    _description = 'Patient'
    _inherit = ['hospital.medic.info']

    name = fields.Char(string='Name', required=True)
    phone = fields.Char(string='Phone')
    personal_doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Personal Doctor',
    )
    doctor_history_ids = fields.One2many(
        comodel_name='hospital.doctor.history',
        inverse_name='patient_id',
        string='Personal Doctor History',
    )
    visit_ids = fields.One2many(
        comodel_name='hr.hospital.visit',
        inverse_name='patient_id',
        string='Visits',
    )
    visit_count = fields.Integer(
        string='Visit Count',
        compute='_compute_visit_count',
    )
    insurance_policy_number = fields.Char(
        string='Insurance Policy Number',
        size=20,
    )

    @api.depends('visit_ids')
    def _compute_visit_count(self):
        for record in self:
            record.visit_count = len(record.visit_ids)

    def action_show_visits(self):
        """Open visits filtered by this patient."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': f'Visits — {self.name}',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,form',
            'domain': [('patient_id', '=', self.id)],
            'context': {'default_patient_id': self.id},
        }

    def action_create_visit(self):
        """Quick-create a visit for this patient (Header button)."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'New Visit',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'form',
            'target': 'current',
            'context': {
                'default_patient_id': self.id,
                'default_doctor_id': self.personal_doctor_id.id or False,
                'default_state': 'planned',
            },
        }
