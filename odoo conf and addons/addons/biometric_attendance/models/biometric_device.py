from odoo import models, fields, api

class BiometricDevice(models.Model):
    _name = 'biometric.device'
    _description = 'Biometric Device'

    name = fields.Char(string='Device Name', required=True)
    ip_address = fields.Char(string='IP Address', required=True)
    port = fields.Integer(string='Port', default=4370)
    device_id = fields.Char(string='Device ID')


    from zk import ZK, const
    from datetime import datetime

    def sync_attendance(self):
        zk = ZK(self.ip_address, port=self.port, timeout=5)
        try:
            conn = zk.connect()
            attendances = conn.get_attendance()
            for attendance in attendances:
                employee = self.env['hr.employee'].search([('biometric_id', '=', attendance.user_id)])
                if employee:
                    self.env['hr.attendance'].create({
                        'employee_id': employee.id,
                        'check_in': attendance.timestamp,
                        'biometric_device_id': self.id,
                        'is_biometric': True,
                    })
            conn.disconnect()
        except Exception as e:
            raise Warning(f"Failed to connect to biometric device: {e}")