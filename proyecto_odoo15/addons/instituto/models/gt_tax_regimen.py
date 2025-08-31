from odoo import api, fields, models, _


class GTTaxRegimen(models.Model):
    _name = "gt.tax.regimen"
    _description = "Régimen Fiscal Guatemala"
    _order = "sequence, name"

    name = fields.Char("Nombre", required=True, translate=True)
    code = fields.Char(
        "Código", help="Identificador corto, p. ej. PC, IVA-GEN, ISR-ING")
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)

    # Clasificación general y parámetros útiles
    scope = fields.Selection([
        ("iva", "IVA"),
        ("isr", "ISR"),
        ("mixto", "Mixto (IVA/ISR)"),
        ("otro", "Otro"),
    ], string="Ámbito", default="mixto", required=True)

    rate = fields.Float(
        "Tasa (%)", help="Si aplica tasa fija orientativa (p. ej. 5, 7, 12, 25).")
    income_threshold = fields.Monetary(
        "Límite de ingresos/anual",
        currency_field="company_currency_id",
        help="Ej.: Q150,000 para Pequeño Contribuyente."
    )
    periodicity = fields.Selection([
        ("mensual", "Mensual"),
        ("trimestral", "Trimestral"),
        ("anual", "Anual"),
        ("variable", "Variable/Retención"),
    ], string="Periodicidad")

    notes = fields.Text("Notas / Reglas")
    company_currency_id = fields.Many2one(
        "res.currency", string="Moneda",
        default=lambda self: self.env.company.currency_id.id,
        readonly=True
    )
