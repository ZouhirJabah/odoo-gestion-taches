from odoo import api, fields, models


class GestionProjet(models.Model):
    _name = 'gestion.projet'
    _description = 'Projet de gestion projet'
    _order = 'date_debut desc'

    name = fields.Char(string='Nom du projet', required=True)
    description = fields.Text(string="Description")
    date_debut = fields.Date(string="Date de Début")
    date_fin = fields.Date(string="Date de Fin")
    
    state = fields.Selection([
        ('nouveau', 'Nouveau'),
        ('en_cours', 'En cours'),
        ('termine', 'Terminé')
    ], string='État', default='nouveau', group_expand=True)
     
    tache_ids = fields.One2many('gestion.tache', 'projet_id', string='Tâches liées')
    
    tache_count = fields.Integer(string='Nombre de Tâches', compute='_compute_tache_count')

    @api.depends('tache_ids')
    def _compute_tache_count(self):
        for projet in self:
            projet.tache_count = len(projet.tache_ids)

    def action_view_taches(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Tâches du projet',
            'view_mode': 'list,form',
            'res_model': 'gestion.tache',
            'domain': [('projet_id', '=', self.id)],
            'context': "{'default_projet_id': %s}" % self.id,
        }