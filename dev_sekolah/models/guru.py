from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_guru = fields.Boolean(string='Guru')
    bidang_studi = fields.Char(string='Bidang Studi')