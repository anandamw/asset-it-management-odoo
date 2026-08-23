from odoo import models, fields, api, _

class ITAssetAudit(models.Model):
    _name = 'it.asset.audit'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'IT Asset Audit'

    name = fields.Char(string='Audit Reference', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    audit_date = fields.Date(string='Date', default=fields.Date.context_today, required=True, tracking=True)
    auditor_id = fields.Many2one('res.users', string='Auditor', default=lambda self: self.env.user, required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], string='Status', default='draft', tracking=True)
    
    line_ids = fields.One2many('it.asset.audit.line', 'audit_id', string='Audit Lines')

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

    def action_start(self):
        self.write({'state': 'in_progress'})
        
    def action_done(self):
        self.write({'state': 'done'})


class ITAssetAuditLine(models.Model):
    _name = 'it.asset.audit.line'
    _description = 'IT Asset Audit Line'

    audit_id = fields.Many2one('it.asset.audit', string='Audit', required=True, ondelete='cascade')
    asset_id = fields.Many2one('it.asset', string='Asset', required=True)
    expected_location = fields.Char(related='asset_id.location', string='Expected Location', store=True)
    expected_employee_id = fields.Many2one('hr.employee', related='asset_id.current_employee_id', string='Expected Employee', store=True)
    
    is_found = fields.Boolean(string='Found?', default=False)
    actual_location = fields.Char(string='Actual Location')
    condition = fields.Selection([
        ('new', 'New'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor'),
        ('broken', 'Broken')
    ], string='Actual Condition')
    notes = fields.Text(string='Notes')




