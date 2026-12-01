from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install', 'gestion_taches')
class TestGestionTache(TransactionCase):

    @classmethod
    def _creer_utilisateur(cls, login, groupes):
        champ = 'group_ids' if 'group_ids' in cls.env['res.users']._fields else 'groups_id'
        ids = [cls.env.ref(g).id for g in groupes]
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login,
            'login': login,
            'email': login + '@example.com',
            champ: [(6, 0, ids)],
        })

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Tache = cls.env['gestion.tache'].with_context(tracking_disable=True)
        cls.user_a = cls._creer_utilisateur(
            'test_user_a', ['base.group_user', 'gestion_taches.group_tache_user'])
        cls.user_b = cls._creer_utilisateur(
            'test_user_b', ['base.group_user', 'gestion_taches.group_tache_user'])
        cls.manager = cls._creer_utilisateur(
            'test_manager', ['base.group_user', 'gestion_taches.group_tache_manager'])
        cls.tache_a = cls.Tache.create({'name': 'Tâche A', 'user_id': cls.user_a.id})
        cls.tache_b = cls.Tache.create({'name': 'Tâche B', 'user_id': cls.user_b.id})

    # --- champ calculé en_retard -------------------------------------
    def test_en_retard_vrai_si_echeance_passee(self):
        passe = fields.Date.context_today(self.tache_a) - timedelta(days=3)
        tache = self.Tache.create({'name': 'Retard', 'date_echeance': passe, 'state': 'todo'})
        self.assertTrue(tache.en_retard)

    def test_en_retard_faux_si_terminee(self):
        passe = fields.Date.context_today(self.tache_a) - timedelta(days=3)
        tache = self.Tache.create({'name': 'Finie', 'date_echeance': passe, 'state': 'done'})
        self.assertFalse(tache.en_retard)

    def test_en_retard_faux_si_echeance_future(self):
        futur = fields.Date.context_today(self.tache_a) + timedelta(days=3)
        tache = self.Tache.create({'name': 'Futur', 'date_echeance': futur, 'state': 'todo'})
        self.assertFalse(tache.en_retard)

    # --- visibilité selon le rôle -------------------------------------
    def test_utilisateur_ne_voit_que_ses_taches(self):
        ids = [self.tache_a.id, self.tache_b.id]
        vues = self.Tache.with_user(self.user_a).search([('id', 'in', ids)])
        self.assertEqual(vues, self.tache_a)

    def test_manager_voit_toutes_les_taches(self):
        ids = [self.tache_a.id, self.tache_b.id]
        vues = self.Tache.with_user(self.manager).search([('id', 'in', ids)])
        self.assertEqual(vues, self.tache_a | self.tache_b)

    def test_utilisateur_ne_peut_pas_lire_la_tache_d_un_autre(self):
        with self.assertRaises(AccessError):
            self.tache_b.with_user(self.user_a).read(['name'])

    # --- statuts et annulation ----------------------------------------
    def test_utilisateur_peut_demarrer_sa_tache(self):
        self.tache_a.with_user(self.user_a).action_start()
        self.assertEqual(self.tache_a.state, 'progress')

    def test_utilisateur_ne_peut_pas_annuler(self):
        with self.assertRaises(UserError) as ctx:
            self.tache_a.with_user(self.user_a).write({'state': 'cancel'})
        # AccessError est aussi une UserError : on vérifie que c'est bien notre refus
        self.assertNotIsInstance(ctx.exception, AccessError)
        self.assertEqual(self.tache_a.state, 'todo')

    def test_manager_peut_annuler(self):
        self.tache_a.with_user(self.manager).write({'state': 'cancel'})
        self.assertEqual(self.tache_a.state, 'cancel')
