from odoo import models, fields, api, _

class ITAssetCategory(models.Model):
    _name = 'it.asset.category'
    _description = 'IT Asset Category'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code')
    active = fields.Boolean(default=True)
    description = fields.Text(string='Description')




