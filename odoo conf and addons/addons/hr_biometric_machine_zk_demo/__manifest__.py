{
    "name" : "ZK Teco Biometric Attendance ",
    "version" : "1.0",
    "author" : "NGUIMEYA PAOLA",
    "summary" : "Integrate Biometric Devices for Attendance",
    "description": "Module for the connection between odoo and zkteco devices for the control of employee assistance. This module is a demo version to test the compatibility of your device with our module.d Odoo.",
    'license': 'AGPL-3',
    "depends" : ["base","hr_attendance"],
    "data" : [
        "security/ir.model.access.csv",
        "security/res_groups.xml",
        "views/biometric_machine_view.xml",
],
"data" : [
    "security/ir.model.access.csv",
    "security/res_groups.xml",
    # Add the new view here
    "views/hr_employee_view.xml",  # <-- ADD THIS LINE
    "views/biometric_machine_view.xml",
  ],
	'images': ['static/images/zk_screenshot.jpg'],
    "active": True,
    "installable": True,
    "application": True,
"data" : [
    "security/ir.model.access.csv",
    "security/res_groups.xml",
    "data/ir_cron_data.xml",  # <-- AJOUTEZ CETTE LIGNE
    "views/hr_employee_view.xml",
    "views/biometric_machine_view.xml",
],
}
