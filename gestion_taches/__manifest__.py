{
    'name': 'Gestion des tâches',
    'version': '20.0.1.0.0',
    'summary': 'Gestion simple des tâches',
    'category': 'Productivity',
    'author': 'Zouhir',
    'license': 'LGPL-3',
    'depends': ['base', 'hr'],
    'data': [
        'security/gestion_tache_security.xml',
        'security/ir.access.csv',
        'views/gestion_tache_views.xml',
        'views/gestion_tache_search.xml',
        'views/gestion_tache_analysis.xml',
        'views/gestion_tache_kanban.xml',
        'views/gestion_tache_hr.xml',
        'report/report_tache.xml',
    ], 
    'demo': [
        'demo/demo.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'gestion_taches/static/src/css/gestion_tache.css',
        ],
    },
    'installable': True,
    'application': True,
}
