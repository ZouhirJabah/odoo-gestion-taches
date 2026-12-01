from odoo.tests.common import TransactionCase
from odoo.exceptions import UserError

class TestGestionTache(TransactionCase):

    def setUp(self):
        super(TestGestionTache, self).setUp()
        
        # 1. Créer les utilisateurs de test
        self.user_simple = self.env['res.users'].create({
            'name': 'Utilisateur Simple',
            'login': 'user_simple_test',
            'email': 'simple@test.com',
            'group_ids': [(6, 0, [self.env.ref('base.group_user').id])]
        })
        
        self.user_manager = self.env['res.users'].create({
            'name': 'Manager Test',
            'login': 'manager_test',
            'email': 'manager@test.com',
            'group_ids': [(6, 0, [
                self.env.ref('base.group_user').id,
                self.env.ref('gestion_taches.group_tache_manager').id
            ])]
        })

        # 2. Créer une tâche de test assignée à l'utilisateur simple
        self.tache = self.env['gestion.tache'].create({
            'name': 'Tâche de test',
            'user_id': self.user_simple.id,
            'state': 'todo',
        })

    def test_01_user_cannot_cancel(self):
        """Test : Un utilisateur simple ne peut pas annuler une tâche"""
        tache_user = self.tache.with_user(self.user_simple)
        with self.assertRaises(UserError):
            tache_user.action_cancel()

    def test_02_manager_can_cancel(self):
        """Test : Un manager peut annuler une tâche"""
        tache_manager = self.tache.with_user(self.user_manager)
        tache_manager.action_cancel()
        self.assertEqual(tache_manager.state, 'cancel', "La tâche aurait dû être annulée.")

    def test_03_compute_en_retard(self):
        """Test : Le champ 'en_retard' se calcule correctement"""
        from datetime import date, timedelta
        
        hier = date.today() - timedelta(days=1)
        self.tache.write({
            'date_echeance': hier,
            'state': 'progress'
        })
        
        self.tache._compute_en_retard()
        self.assertTrue(self.tache.en_retard, "La tâche devrait être en retard.")