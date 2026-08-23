from odoo import models, fields, api, _
from datetime import timedelta

class ITAsset(models.Model):
    _name = 'it.asset'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'IT Asset'

    name = fields.Char(string='Asset Name', required=True, tracking=True)
    code = fields.Char(string='Asset Code', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    category_id = fields.Many2one('it.asset.category', string='Category', required=True, tracking=True)
    brand = fields.Char(string='Brand')
    model_name = fields.Char(string='Model')
    serial_number = fields.Char(string='Serial Number', tracking=True)
    
    purchase_date = fields.Date(string='Purchase Date')
    purchase_price = fields.Float(string='Purchase Price')
    vendor_id = fields.Many2one('res.partner', string='Vendor')
    warranty_start = fields.Date(string='Warranty Start Date')
    warranty_end = fields.Date(string='Warranty End Date', tracking=True)
    
    condition = fields.Selection([
        ('new', 'New'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor'),
        ('broken', 'Broken')
    ], string='Condition', default='new', tracking=True)
    
    status = fields.Selection([
        ('in_stock', 'In Stock'),
        ('assigned', 'Assigned'),
        ('maintenance', 'In Maintenance'),
        ('disposed', 'Disposed')
    ], string='Status', default='in_stock', tracking=True)
    
    location = fields.Char(string='Location')
    qr_code = fields.Char(string='QR Code', readonly=True)
    
    current_employee_id = fields.Many2one('hr.employee', string='Current Employee', compute='_compute_current_employee', store=True, tracking=True)
    assignment_ids = fields.One2many('it.asset.assignment', 'asset_id', string='Assignments')
    
    # account_asset_id = fields.Many2one('account.asset', string='Accounting Asset', help="Linked accounting asset for depreciation")
    # net_book_value = fields.Monetary(string='Net Book Value', related='account_asset_id.book_value', currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)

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

    @api.depends('assignment_ids', 'assignment_ids.state')
    def _compute_current_employee(self):
        for asset in self:
            active_assignment = asset.assignment_ids.filtered(lambda a: a.state == 'active')
            if active_assignment:
                asset.current_employee_id = active_assignment[0].employee_id
            else:
                asset.current_employee_id = False

    @api.model
    def _cron_warranty_reminder(self):
        today = fields.Date.today()
        # 30 days reminder
        warning_date_30 = today + timedelta(days=30)
        assets_30 = self.search([('warranty_end', '=', warning_date_30)])
        for asset in assets_30:
            asset.message_post(body=_("Warranty expires in 30 days (on %s).") % asset.warranty_end)
            
        # 7 days reminder
        warning_date_7 = today + timedelta(days=7)
        assets_7 = self.search([('warranty_end', '=', warning_date_7)])
        for asset in assets_7:
            asset.message_post(body=_("Warranty expires in 7 days (on %s).") % asset.warranty_end)





