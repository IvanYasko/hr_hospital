from odoo import fields, models


class MassReassignDoctorWizard(models.TransientModel):
    _name = 'mass.reassign.doctor.wizard'
    _description = 'Mass Reassign Personal Doctor Wizard'

    new_doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='New Doctor',
        required=True,
    )
    change_date = fields.Date(
        string='Change Date',
        default=fields.Date.context_today,
    )

    def action_apply(self):
        self.ensure_one()
        patient_ids = self.env.context.get('active_ids', [])
        patients = self.env['hr.hospital.patient'].browse(patient_ids)
        history_model = self.env['hospital.doctor.history']

        for patient in patients:
            # close active history records
            old_active = patient.doctor_history_ids.filtered(
                lambda h: h.active
            )
            old_active.write({
                'change_date': self.change_date,
                'active': False,
            })

            # set new personal doctor
            patient.personal_doctor_id = self.new_doctor_id

            # create new history record
            history_model.create({
                'patient_id': patient.id,
                'doctor_id': self.new_doctor_id.id,
                'appointment_date': self.change_date,
                'active': True,
            })
        return {'type': 'ir.actions.act_window_close'}
