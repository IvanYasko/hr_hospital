"""Disease classifier model with hierarchical (parent/child) structure."""

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HrHospitalDisease(models.Model):
    """Disease classifier supporting hierarchical categorization.

    Uses ``_parent_store`` for efficient querying of the hierarchy.
    Display name recursively concatenates parents (e.g.
    ``Cardiovascular / Ischemic Heart Disease``).
    """

    _name = 'hr.hospital.disease'
    _description = 'Disease'
    _parent_name = 'parent_id'
    _parent_store = True
    _order = 'parent_path, name'

    name = fields.Char(string='Name', required=True, translate=True)
    code = fields.Char(string='Code')
    description = fields.Text(string='Description', translate=True)
    parent_id = fields.Many2one(
        comodel_name='hr.hospital.disease',
        string='Parent Disease',
        ondelete='restrict',
        index=True,
    )
    parent_path = fields.Char(index=True)
    child_ids = fields.One2many(
        comodel_name='hr.hospital.disease',
        inverse_name='parent_id',
        string='Sub-Diseases',
    )
    display_name = fields.Char(
        compute='_compute_display_name',
        recursive=True,
    )

    @api.constrains('parent_id')
    def _check_parent_id(self):
        """Prevent recursive (loop) parent assignment.

        :raises ValidationError: If the hierarchy contains a cycle.
        """
        if self._has_cycle():
            raise ValidationError(
                "You cannot create recursive diseases."
            )

    @api.depends('name', 'parent_id', 'parent_id.display_name')
    def _compute_display_name(self):
        """Build a slash-joined display name from the full parent chain.

        For a disease "Pneumonia" whose parent is "Respiratory Diseases",
        the result is ``"Respiratory Diseases / Pneumonia"``.
        """
        for record in self:
            if record.parent_id:
                record.display_name = (
                    f"{record.parent_id.display_name} / {record.name}"
                )
            else:
                record.display_name = record.name or ''
