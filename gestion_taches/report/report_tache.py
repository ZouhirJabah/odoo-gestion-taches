from odoo import api, models

class ReportTache(models.AbstractModel):
    _name = 'report.gestion_taches.report_tache_pdf'
    _description = 'Rapport de Tache'

@api.model
def _get_report_values(self,docids,data=None):
    docs=self.env['gestion.tache'].browse(docids)
    return {
        'doc_ids':docids,
        'doc_model':'gestion_tache',
        'docs':docs,
    }