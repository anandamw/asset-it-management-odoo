from odoo import models, fields, api, _

class ITAssetDisposal(models.Model):
    _name = 'it.asset.disposal'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'IT Asset Disposal'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    asset_id = fields.Many2one('it.asset', string='Asset', required=True, tracking=True)
    date = fields.Date(string='Disposal Date', default=fields.Date.context_today, required=True, tracking=True)
    reason = fields.Text(string='Reason for Disposal', required=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Waiting Approval'),
        ('approved', 'Approved'),
        ('done', 'Disposed'),
        ('cancel', 'Cancelled')
    ], string='Status', default='draft', tracking=True)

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
        self.write({'state': 'submitted'})

    def action_approve(self):
        self.write({'state': 'approved'})

    def action_dispose(self):
        for record in self:
            record.asset_id.write({'status': 'disposed'})
            # if record.asset_id.account_asset_id:
            #     record.asset_id.account_asset_id.message_post(body=_("Asset disposed via IT Management on %s") % record.date)
            record.write({'state': 'done'})




