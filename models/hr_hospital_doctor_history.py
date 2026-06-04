from odoo import _, api, fields, models


class HospitalDoctorHistory(models.Model):
    _name = 'hospital.doctor.history'
    _description = 'Personal Doctor History'
    _order = 'appointment_date desc, id desc'

    patient_id = fields.Many2one(
        comodel_name='hr.hospital.patient',
        string='Patient',
        required=True,
        ondelete='cascade',
    )
    doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Doctor',
        required=True,
        ondelete='restrict',
    )
    appointment_date = fields.Date(
        string='Appointment Date',
        required=True,
        default=fields.Date.context_today,
    )
    change_date = fields.Date(string='Change Date')
    active = fields.Boolean(default=True)

    @api.onchange('appointment_date', 'change_date')
    def _onchange_change_date(self):
        for record in self:
            if (
                record.appointment_date
                and record.change_date
                and record.change_date < record.appointment_date
            ):
                return {
                    'warning': {
                        'title': _("Invalid Date"),
                        'message': _(
                            "Change date cannot be earlier than appointment date."
                        ),
                    },
                }

    @api.depends(
        'patient_id', 'patient_id.name',
        'doctor_id', 'doctor_id.name',
        'doctor_id.category_id', 'doctor_id.category_id.name',
        'appointment_date',
    )
    def _compute_display_name(self):
        for record in self:
            patient = record.patient_id.name or ''
            doctor = record.doctor_id.name or ''
            category = (
                record.doctor_id.category_id.name
                if record.doctor_id.category_id
                else ''
            )
            date_str = (
                fields.Date.to_string(record.appointment_date)
                if record.appointment_date else ''
            )
            record.display_name = (
                f"{patient} - {doctor} ({category}) {date_str}".strip()
            )
