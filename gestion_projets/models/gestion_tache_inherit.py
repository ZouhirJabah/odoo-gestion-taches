from odoo import fields, models

class GestionTacheInherit(models.Model):
    _inherit = 'gestion.tache'

    projet_id = fields.Many2one('gestion.projet', string='Projet')