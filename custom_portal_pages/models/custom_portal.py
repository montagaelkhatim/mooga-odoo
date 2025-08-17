from odoo import models, fields, api

class ResUsers(models.Model):
    _inherit = 'res.users'

    custom_portal_groups = fields.Many2many(
        'res.groups',
        'res_users_custom_portal_group_rel',
        'user_id', 'group_id',
        string='Portal Extra Groups'
    )

    @api.onchange('custom_portal_groups')
    def _onchange_custom_portal_groups(self):
        """ خلي المجموعات الإضافية تتسجل مع groups_id """
        for rec in self:
            if rec.has_group('base.group_portal'):
                rec.groups_id |= rec.custom_portal_groups
