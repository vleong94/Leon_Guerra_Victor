# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Ingrediente(models.Model):
    _name = 'sweeterp.ingrediente'
    _description = 'Ingrediente o materia prima de pastelería'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    coste_kg = fields.Float(string='Coste por kg (€)', required=True, default=0.0)
    alergenico = fields.Boolean(string='Es alérgeno', default=False)
    es_decorativo = fields.Boolean(string='Uso decorativo creativo', default=False)

    # Relación Many2one con el modelo propio Proveedor
    proveedor_id = fields.Many2one(
        comodel_name='sweeterp.proveedor',
        string='Proveedor principal',
        ondelete='set null',
    )

    @api.constrains('coste_kg')
    def _check_coste_kg(self):
        for record in self:
            if record.coste_kg < 0:
                raise ValidationError('El coste por kg no puede ser negativo.')