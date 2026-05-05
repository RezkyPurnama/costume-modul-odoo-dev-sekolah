from odoo import models, fields

class Kelas(models.Model):
    _name = 'dev.sekolah.kelas'
    _description = 'Kelas'

    name = fields.Char(string='Nama Kelas', required=True)

    sekolah_id = fields.Many2one(
        'dev.sekolah',
        string='Sekolah',
        ondelete='cascade'
    )

    kapasitas = fields.Integer(string='Kapasitas')

    # Wali Kelas (Guru)
    guru_id = fields.Many2one(
        'res.partner',
        string='Wali Kelas',
        domain="[('is_guru','=',True)]"
    )