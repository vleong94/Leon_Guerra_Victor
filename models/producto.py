# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Producto(models.Model):
    _name = 'sweeterp.producto'
    _description = 'Producto de repostería creativa'
    _rec_name = 'nombre'

    # Campos obligatorios del enunciado
    nombre = fields.Char(string='Nombre', required=True)
    precio = fields.Float(string='Precio de venta (€)', required=True, default=0.0)
    stock = fields.Integer(string='Stock disponible', default=0)
    disponible = fields.Boolean(string='Disponible', default=True)
    fecha_creacion = fields.Date(
        string='Fecha de creación',
        default=fields.Date.context_today,
    )

    # Campos adaptados a la especialidad: Repostería Creativa
    nivel_creatividad = fields.Selection(
        selection=[
            ('basico', 'Básico'),
            ('intermedio', 'Intermedio'),
            ('artistico', 'Artístico / Alta Repostería'),
        ],
        string='Nivel de creatividad',
        default='intermedio',
        required=True,
    )
    tematica = fields.Char(string='Temática creativa')
    personalizable = fields.Boolean(string='Admite personalización', default=True)

    # Relaciones obligatorias
    categoria_id = fields.Many2one(
        comodel_name='sweeterp.categoria',
        string='Categoría',
        required=True,
        ondelete='restrict',
    )
    ingrediente_ids = fields.Many2many(
        comodel_name='sweeterp.ingrediente',
        string='Ingredientes',
    )

    # Campo calculado: suma del coste/kg de los ingredientes asociados
    coste_total = fields.Float(
        string='Coste estimado (€)',
        compute='_compute_coste_total',
        store=True,
    )

    @api.depends('ingrediente_ids.coste_kg')
    def _compute_coste_total(self):
        for record in self:
            record.coste_total = sum(record.ingrediente_ids.mapped('coste_kg'))

    @api.constrains('precio', 'stock')
    def _check_precio_stock(self):
        for record in self:
            if record.precio < 0:
                raise ValidationError('El precio del producto no puede ser negativo.')
            if record.stock < 0:
                raise ValidationError('El stock del producto no puede ser negativo.')

    # Método Python para botón en la vista Form
    def alternar_disponibilidad(self):
        for record in self:
            record.disponible = not record.disponible