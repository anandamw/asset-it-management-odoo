from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class ITAssetAssignment(models.Model):
    _name = 'it.asset.assignment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'IT Asset Assignment'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    asset_id = fields.Many2one('it.asset', string='Asset', required=True, tracking=True)
    employee_id = fields.Many2one('hr.employee', string='Employee', required=True, tracking=True)
    assign_date = fields.Date(string='Assign Date', default=fields.Date.context_today, required=True, tracking=True)
    return_date = fields.Date(string='Return Date', tracking=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('returned', 'Returned')
    ], string='Status', default='draft', tracking=True)

    condition_on_assign = fields.Selection([
        ('new', 'New'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor')
    ], string='Condition on Assign')
    
    condition_on_return = fields.Selection([
        ('new', 'New'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor'),
        ('broken', 'Broken')
    ], string='Condition on Return')

    notes = fields.Text(string='Notes')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if isinstance(vals, dict):
                if vals.get('name', _('New')) == _('New'):
                    if self._name == 'it.asset.assignment':
                        vals['name'] = self.env['ir.sequence'].next_by_code('it.asset.assignment.sequence') or _('New')
                    elif self._name == 'it.asset.damage.report':
                        vals['name'] = self.env['ir.sequence'].next_by_code('it.asset.damage.report.sequence') or _('New')
                    elif self._name == 'it.asset.audit':
                        vals['name'] = self.env['ir.sequence'].next_by_code('it.asset.audit.sequence') or _('New')
                    elif self._name == 'it.asset.disposal':
                        vals['name'] = self.env['ir.sequence'].next_by_code('it.asset.disposal.sequence') or _('New')
                if self._name == 'it.asset' and vals.get('code', _('New')) == _('New'):
                    vals['code'] = self.env['ir.sequence'].next_by_code('it.asset.sequence') or _('New')
                    vals['qr_code'] = vals.get('code')
        return super().create(vals_list)

    def action_assign(self):
        for record in self:
            if record.asset_id.status != 'in_stock':
                raise ValidationError(_("Only assets 'In Stock' can be assigned."))
            record.state = 'active'
            record.asset_id.status = 'assigned'
            record.condition_on_assign = record.asset_id.condition

    def action_return(self):
        for record in self:
            if not record.condition_on_return:
                raise ValidationError(_("Please specify condition on return."))
            record.state = 'returned'
            record.return_date = fields.Date.today()
            record.asset_id.status = 'in_stock'
            record.asset_id.condition = record.condition_on_return




