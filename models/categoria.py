# -*- coding: utf-8 -*-
from odoo import models, fields, api


class Categoria(models.Model):
    _name = 'sweeterp.categoria'
    _description = 'Categoría de productos de repostería creativa'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    descripcion = fields.Text(string='Descripción')
    activa = fields.Boolean(string='Activa', default=True)

    # Relación One2many: una categoría agrupa varios productos
    producto_ids = fields.One2many(
        comodel_name='sweeterp.producto',
        inverse_name='categoria_id',
        string='Productos',
    )

    # Campo calculado: cantidad de productos asociados a la categoría
    numero_productos = fields.Integer(
        string='Número de productos',
        compute='_compute_numero_productos',
        store=True,
    )

    @api.depends('producto_ids')
    def _compute_numero_productos(self):
        for record in self:
            record.numero_productos = len(record.producto_ids)