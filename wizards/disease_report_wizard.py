from odoo import api, fields, models


class DiseaseReportWizard(models.TransientModel):
    _name = 'disease.report.wizard'
    _description = 'Disease Monthly Report Wizard'

    doctor_ids = fields.Many2many(
        comodel_name='hr.hospital.doctor',
        relation='disease_report_wizard_doctor_rel',
        column1='wizard_id',
        column2='doctor_id',
        string='Doctors',
        help='Leave empty to include all doctors.',
    )
    disease_ids = fields.Many2many(
        comodel_name='hr.hospital.disease',
        relation='disease_report_wizard_disease_rel',
        column1='wizard_id',
        column2='disease_id',
        string='Diseases',
        help='Leave empty to include all diseases.',
    )
    date_from = fields.Date(
        string='From',
        default=lambda self: fields.Date.context_today(self).replace(day=1),
    )
    date_to = fields.Date(
        string='To',
        default=fields.Date.context_today,
    )

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        ctx = self.env.context or {}
        active_model = ctx.get('active_model')
        active_ids = ctx.get('active_ids') or []
        if active_model == 'hr.hospital.doctor' and active_ids:
            res['doctor_ids'] = [(6, 0, active_ids)]
        return res

    def action_print_report(self):
        """Show visits grouped by disease per the wizard criteria."""
        self.ensure_one()
        domain = []
        if self.doctor_ids:
            domain.append(('doctor_id', 'in', self.doctor_ids.ids))
        if self.disease_ids:
            domain.append(('disease_id', 'in', self.disease_ids.ids))
        if self.date_from:
            domain.append(('planned_date', '>=', self.date_from))
        if self.date_to:
            domain.append(('planned_date', '<=', self.date_to))

        return {
            'type': 'ir.actions.act_window',
            'name': 'Disease Report',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,form',
            'domain': domain,
            'context': {'group_by': 'disease_id'},
            'target': 'current',
        }
