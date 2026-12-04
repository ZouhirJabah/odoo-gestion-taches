from odoo import api, fields, models


class GestionProjet(models.Model):
    _name = 'gestion.projet'
    _description = 'Projet de gestion projet'
    _order='date_debut desc'

    name = fields.Char(string='Nom du projet', required=True)
    description = fields.Text(string="Description")
    date_debut = fields.Date(string="Date de Début")
    date_fin =fields.Date(string="Date de Fin")
    
    tache_ids =fields.One2many('gestion.tache','projet_id',string='Tâches liées')
    
