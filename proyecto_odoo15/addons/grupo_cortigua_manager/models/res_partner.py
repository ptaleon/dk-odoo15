from odoo import models, fields, api, _


class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Información contable
    tipo_proveedor = fields.Selection([
        ('servicios', 'Servicios'),
        ('productos', 'Productos'),
        ('ambos', 'Ambos')], string="Tipo de Proveedor")
    # branch_id = fields.Many2one(
    #    'res.branch', string="Rama")
    tipo_alcance_proveedor = fields.Selection(
        [('general', 'General'),
         ('caja chica', 'Caja Chica'),
         ('otros', 'Otros')], string="Tipo de Alcance Proveedor")

    gt_tax_regimen_id = fields.Many2one(
        "gt.tax.regimen",
        string="Régimen Fiscal (GT)",
        help="Seleccione el régimen fiscal aplicable para este contacto."
    )
