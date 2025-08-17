{
    'name': 'Custom Portal Pages',
    'version': '1.0',
    'category': 'Website',
    'summary': 'Portal pages for different employee types',
    'author': 'Kassem',
    'depends': ['portal','base', 'website','hr', 'hr_holidays', 'hr_attendance'],
    'data': [
        'security/portal_groups.xml',
        'views/portal_templates.xml',
        'views/employee_actions_templates.xml',
        'views/portal_sales.xml',
        'views/portal_attendance_templates.xml',
    ],
    'installable': True,
    'application': False,
}
