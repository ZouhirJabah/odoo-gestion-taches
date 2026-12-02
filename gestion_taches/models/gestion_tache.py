from odoo import api, fields, models
from odoo.exceptions import UserError


class GestionTache(models.Model):
    _name = 'gestion.tache'
    _description = 'Tâche'
    _order = 'priorite desc, date_echeance, id desc'

    name = fields.Char(string='Titre', required=True)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    description = fields.Text(string='Description')
    date_echeance = fields.Date(string="Date d'échéance")
    priorite = fields.Selection(
        [('0', 'Basse'), ('1', 'Normale'), ('2', 'Haute')],
        string='Priorité',
        default='1',
    )
    state = fields.Selection(
        [('todo', 'À faire'), ('progress', 'En cours'),
         ('done', 'Terminée'), ('cancel', 'Annulée')],
        string='Statut',
        group_expand=True,
        default='todo',
        required=True,
    )
    user_id = fields.Many2one(
        'res.users',
        string='Responsable',
        default=lambda self: self.env.user,
    )
    active = fields.Boolean(default=True)
    employee_id = fields.Many2one(
        'hr.employee',
        string='Employé',
        ondelete='set null',
        index=True,
    )
    en_retard = fields.Boolean(string='En retard', compute='_compute_en_retard')

    @api.depends('date_echeance', 'state')
    def _compute_en_retard(self):
        today = fields.Date.context_today(self)
        for tache in self:
            tache.en_retard = bool(
                tache.date_echeance
                and tache.date_echeance < today
                and tache.state in ('todo', 'progress')
            )

    def write(self, vals):
        if vals.get('state') == 'cancel' and not self.env.su:
            est_manager = self.env.user.has_group('gestion_taches.group_tache_manager')
            if not est_manager and any(t.state != 'cancel' for t in self):
                raise UserError(self.env._("Seul un manager peut annuler une tâche."))
        return super().write(vals)

    def action_start(self):
        self.write({'state': 'progress'})

    def action_done(self):
        self.write({'state': 'done'})

    def action_cancel(self):
        self.write({'state': 'cancel'})

    def action_reset(self):
        self.write({'state': 'todo'})