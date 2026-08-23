from odoo import models, fields

class MaintenanceRequest(models.Model):
    _inherit = 'maintenance.request'

    it_asset_id = fields.Many2one('it.asset', string='IT Asset')




