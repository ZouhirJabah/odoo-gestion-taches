{
    'name': 'Gestion des Projets',
    'version': '1.0',
    'summary': 'Module de gestion de projets',
    'author': 'zouhir',
    'category': 'Productivity',
    'license': 'LGPL-3',
    'depends': ['base', 'gestion_taches'],
    'data': [
        'security/ir.access.csv',
        'views/projet_views.xml',
    ],
    'installable': True,
    'application': True,
}