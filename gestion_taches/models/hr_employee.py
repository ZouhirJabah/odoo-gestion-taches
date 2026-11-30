from odoo import api, fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    gestion_tache_ids = fields.One2many(
        'gestion.tache', 'employee_id',
        string='Tâches',
        groups='gestion_taches.group_tache_user',
    )
    gestion_tache_count = fields.Integer(
        string='Nombre de tâches',
        compute='_compute_gestion_tache_count',
        groups='gestion_taches.group_tache_user',
    )

    @api.depends('gestion_tache_ids')
    def _compute_gestion_tache_count(self):
        for employe in self:
            employe.gestion_tache_count = len(employe.gestion_tache_ids)

    def action_open_gestion_taches(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Tâches',
            'res_model': 'gestion.tache',
            'view_mode': 'list,kanban,form',
            'domain': [('employee_id', '=', self.id)],
            'context': {'default_employee_id': self.id},
        }
