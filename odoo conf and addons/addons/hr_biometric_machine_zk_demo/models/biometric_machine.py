# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
import pytz
from odoo.fields import Datetime as OdooDatetime

try:
    from zk import ZK, const
except ImportError:
    import logging

    _logger = logging.getLogger(__name__)
    _logger.error("The 'pyzk' library is not installed. Please run 'pip install pyzk' in your Odoo environment.")
    ZK = None

import logging

_logger = logging.getLogger(__name__)


class BiometricDevice(models.Model):
    _name = 'biometric.device'
    _description = 'Biometric Device Information'

    name = fields.Char(string='Device Name', required=True)
    ip_address = fields.Char(string='IP Address', required=True)
    port = fields.Integer(string='Port', required=True, default=4370)

    @api.model
    def sync_all_devices(self):
        _logger.info("CRON JOB: Starting automatic attendance sync for all devices...")
        all_devices = self.search([])
        for device in all_devices:
            try:
                device.sync_attendance()
            except Exception as e:
                _logger.error("CRON JOB: Failed to sync device %s. Error: %s", device.name, e)
        _logger.info("CRON JOB: Finished automatic sync.")
        return True

    @api.multi
    def sync_attendance(self):
        self.ensure_one()

        if not ZK:
            raise UserError(_("The connection library (pyzk) is not installed."))

        device_ip = self.ip_address
        device_port = self.port
        zk = ZK(device_ip, port=device_port, timeout=10)

        conn = None
        try:
            _logger.info("--> Connecting to device %s...", device_ip)
            conn = zk.connect()
            _logger.info("--> Connection successful.")

            attendances = conn.get_attendance()
            _logger.info("--> Found %s records on the device.", len(attendances))

            if not attendances:
                raise UserError(_("Connection successful, but no new records found."))

            processed_count = 0
            for attendance in attendances:
                biometric_user_id = str(attendance.user_id)
                timestamp = attendance.timestamp
                employee = self.env['hr.employee'].search([('biometric_id', '=', biometric_user_id)], limit=1)

                if not employee:
                    continue

                user_tz = pytz.timezone(self.env.user.tz or 'UTC')
                local_timestamp = user_tz.localize(timestamp)
                utc_timestamp = local_timestamp.astimezone(pytz.utc)
                odoo_timestamp_str = utc_timestamp.strftime('%Y-%m-%d %H:%M:%S')

                last_attendance = self.env['hr.attendance'].search([
                    ('employee_id', '=', employee.id)
                ], order='check_in desc', limit=1)

                if last_attendance and not last_attendance.check_out:
                    try:
                        last_attendance.write({'check_out': odoo_timestamp_str})
                        _logger.info("UPDATED Check-out for %s", employee.name)
                    except ValidationError as e:
                        _logger.error("Could not set Check-out for %s. Reason: %s", employee.name, e)
                else:
                    self.env['hr.attendance'].create({'employee_id': employee.id, 'check_in': odoo_timestamp_str})
                    _logger.info("CREATED Check-in for %s", employee.name)

                processed_count += 1

            # ATTENTION : La ligne suivante efface les pointages de la pointeuse.
            conn.clear_attendance()
            _logger.info("--> Attendance records cleared from device.")

            message = _("%s attendance records have been processed.") % processed_count
            raise UserError(message)

        except Exception as e:
            _logger.error("--> SYNCHRONIZATION ERROR: %s", e, exc_info=True)
            message = _("An error occurred during synchronization.\n\nDetails: %s") % e
            raise UserError(message)

        finally:
            if conn:
                conn.disconnect()
            _logger.info("--> Synchronization finished.")


class HrEmployee(models.Model):
    _inherit = 'hr.employee'
    biometric_id = fields.Char(string='Biometric ID', copy=False)


class ZkMachineDemoUdp(models.Model):
    _name = 'zk.machine.demo.udp'
    _description = 'ZK Attendance Machine Demo'
    name = fields.Char("Machine IP", required=True)
    port = fields.Integer("Port Number", default=4370)

    def try_connection(self):
        raise UserError(_("This demo function is not implemented."))