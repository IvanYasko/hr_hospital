from odoo import api, fields, models


class VisitReportWizard(models.TransientModel):
    _name = 'visit.report.wizard'
    _description = 'Visit Report Wizard'

    doctor_ids = fields.Many2many(
        comodel_name='hr.hospital.doctor',
        relation='visit_report_wizard_doctor_rel',
        column1='wizard_id',
        column2='doctor_id',
        string='Doctors',
    )
    patient_ids = fields.Many2many(
        comodel_name='hr.hospital.patient',
        relation='visit_report_wizard_patient_rel',
        column1='wizard_id',
        column2='patient_id',
        string='Patients',
    )
    date_from = fields.Date(string='Period Start')
    date_to = fields.Date(string='Period End')
    only_done = fields.Boolean(string='Only Done Visits')
    disease_id = fields.Many2one(
        comodel_name='hr.hospital.disease',
        string='Disease',
    )

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        ctx = self.env.context or {}
        active_model = ctx.get('active_model')
        active_ids = ctx.get('active_ids') or []
        if active_model == 'hr.hospital.doctor' and active_ids:
            res['doctor_ids'] = [(6, 0, active_ids)]
        elif active_model == 'hr.hospital.patient' and active_ids:
            res['patient_ids'] = [(6, 0, active_ids)]
        return res

    def action_show_report(self):
        self.ensure_one()
        domain = []
        if self.doctor_ids:
            domain.append(('doctor_id', 'in', self.doctor_ids.ids))
        if self.patient_ids:
            domain.append(('patient_id', 'in', self.patient_ids.ids))
        if self.date_from:
            domain.append(('planned_date', '>=', self.date_from))
        if self.date_to:
            domain.append(('planned_date', '<=', self.date_to))
        if self.only_done:
            domain.append(('state', '=', 'done'))
        if self.disease_id:
            domain.append(('disease_id', '=', self.disease_id.id))

        return {
            'type': 'ir.actions.act_window',
            'name': 'Visit Report',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,form',
            'domain': domain,
            'target': 'current',
        }
