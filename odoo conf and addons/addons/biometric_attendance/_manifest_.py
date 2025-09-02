{
    'name': 'Custom Biometric Attendance',
    'version': '1.0',
    'summary': 'Custom Integration for Biometric Devices ',
    'description': 'Module to sync attendance data from biometric devices to Odoo',
    'author': 'NGUIMEYA Paola',
    'depends': ['hr_attendance'],
    'data': [
        'security/ir.model.access.csv',
        'views/biometric_device_views.xml',
        'views/attendance_views.xml',
    ],
    'installable': True,
    'application': True,
}
