from odoo import models, fields, api, _

class ITAssetDamageReport(models.Model):
    _name = 'it.asset.damage.report'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'IT Asset Damage Report'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    asset_id = fields.Many2one('it.asset', string='Asset', required=True, tracking=True)
    employee_id = fields.Many2one('hr.employee', string='Reported By', required=True, default=lambda self: self.env.user.employee_id)
    report_date = fields.Date(string='Report Date', default=fields.Date.context_today, required=True)
    description = fields.Text(string='Issue Description', required=True, tracking=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved')
    ], string='Status', default='draft', tracking=True)
    
    maintenance_request_id = fields.Many2one('maintenance.request', string='Maintenance Request', readonly=True)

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

    def action_submit(self):
        for record in self:
            # Create maintenance request
            maintenance_req = self.env['maintenance.request'].create({
                'name': f'Repair: {record.asset_id.name} - {record.name}',
                'it_asset_id': record.asset_id.id,
                'description': record.description,
                'maintenance_type': 'corrective',
                'employee_id': record.employee_id.id,
            })
            record.maintenance_request_id = maintenance_req.id
            record.state = 'submitted'
            record.asset_id.status = 'maintenance'
            
    def action_resolve(self):
        for record in self:
            record.state = 'resolved'
            record.asset_id.status = 'in_stock' # or assigned if returned to employee




