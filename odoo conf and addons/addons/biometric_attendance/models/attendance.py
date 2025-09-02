from odoo import models, fields, api

class HrAttendance(models.Model):
    _inherit = 'hr.attendance'

    biometric_device_id = fields.Many2one('biometric.device', string='Biometric Device')
    is_biometric = fields.Boolean(string='From Biometric Device', default=False)