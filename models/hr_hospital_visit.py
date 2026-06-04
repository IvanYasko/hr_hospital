from odoo import _, api, fields, models
from odoo.exceptions import UserError


class HrHospitalVisit(models.Model):
    _name = 'hr.hospital.visit'
    _description = 'Patient Visit'
    _order = 'planned_date desc, id desc'

    name = fields.Char(
        string='Reference',
        required=True,
        default='New Visit',
    )
    state = fields.Selection(
        selection=[
            ('planned', 'Planned'),
            ('done', 'Done'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='planned',
        required=True,
    )
    planned_date = fields.Datetime(string='Planned Date')
    actual_date = fields.Datetime(string='Actual Date')
    doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Doctor',
        required=True,
    )
    patient_id = fields.Many2one(
        comodel_name='hr.hospital.patient',
        string='Patient',
        required=True,
    )
    disease_id = fields.Many2one(
        comodel_name='hr.hospital.disease',
        string='Disease',
    )
    summary = fields.Html(string='Epicrisis / Summary')
    notes = fields.Text(string='Notes')
    active = fields.Boolean(default=True)

    # Keep legacy field name to avoid breaking demo data that used visit_date
    visit_date = fields.Datetime(
        string='Visit Date (legacy)',
        related='planned_date',
        readonly=False,
    )

    def write(self, vals):
        protected = {'planned_date', 'actual_date', 'doctor_id'}
        if protected.intersection(vals.keys()):
            for record in self:
                if record.state == 'done':
                    raise UserError(_(
                        "You cannot change date or doctor of a completed visit."
                    ))
        return super().write(vals)

    def unlink(self):
        for record in self:
            if record.state == 'done':
                raise UserError(_(
                    "You cannot delete a completed visit."
                ))
        return super().unlink()

    def toggle_active(self):
        for record in self:
            if record.state == 'done' and record.active:
                raise UserError(_(
                    "You cannot archive a completed visit."
                ))
        return super().toggle_active()

    @api.constrains('active', 'state')
    def _check_archive_done(self):
        for record in self:
            if record.state == 'done' and not record.active:
                raise UserError(_(
                    "You cannot archive a completed visit."
                ))
