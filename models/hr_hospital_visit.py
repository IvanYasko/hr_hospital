"""Patient visit (appointment) with status workflow and same-disease lookup."""

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class HrHospitalVisit(models.Model):
    """A patient's visit to a doctor.

    Visits move through three states: planned → done → cancelled. Once a
    visit is ``done``, its key fields (date, doctor) become read-only and
    the record cannot be deleted or archived.
    """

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

    same_disease_count = fields.Integer(
        string='Visits with Same Disease',
        compute='_compute_same_disease_count',
    )

    @api.depends('disease_id')
    def _compute_same_disease_count(self):
        """Count visits sharing this visit's disease (for the stat button)."""
        for record in self:
            if record.disease_id:
                record.same_disease_count = self.env[
                    'hr.hospital.visit'
                ].search_count(
                    [('disease_id', '=', record.disease_id.id)]
                )
            else:
                record.same_disease_count = 0

    def action_show_same_disease_visits(self):
        """Open the list of visits sharing this visit's disease.

        :raises UserError: When the visit has no disease assigned.
        :return: Window action filtered by ``disease_id``.
        :rtype: dict
        """
        self.ensure_one()
        if not self.disease_id:
            raise UserError(_("This visit has no disease set."))
        return {
            'type': 'ir.actions.act_window',
            'name': f'Visits — {self.disease_id.display_name}',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,form',
            'domain': [('disease_id', '=', self.disease_id.id)],
            'context': {'default_disease_id': self.disease_id.id},
        }

    def write(self, vals):
        """Prevent editing protected fields on completed visits.

        :raises UserError: If ``planned_date``, ``actual_date`` or
            ``doctor_id`` is being changed on a visit whose state is ``done``.
        """
        protected = {'planned_date', 'actual_date', 'doctor_id'}
        if protected.intersection(vals.keys()):
            for record in self:
                if record.state == 'done':
                    raise UserError(_(
                        "You cannot change date or doctor of a completed visit."
                    ))
        return super().write(vals)

    def unlink(self):
        """Prevent deletion of completed visits.

        :raises UserError: If any record in self is in state ``done``.
        """
        for record in self:
            if record.state == 'done':
                raise UserError(_(
                    "You cannot delete a completed visit."
                ))
        return super().unlink()

    def toggle_active(self):
        """Block archiving of completed visits via the standard toggle.

        :raises UserError: When attempting to archive a visit in state ``done``.
        """
        for record in self:
            if record.state == 'done' and record.active:
                raise UserError(_(
                    "You cannot archive a completed visit."
                ))
        return super().toggle_active()

    @api.constrains('active', 'state')
    def _check_archive_done(self):
        """Re-check archive constraint at write time as a safety net.

        :raises UserError: If a completed visit ends up inactive.
        """
        for record in self:
            if record.state == 'done' and not record.active:
                raise UserError(_(
                    "You cannot archive a completed visit."
                ))
