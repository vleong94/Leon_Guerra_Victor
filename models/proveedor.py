# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Proveedor(models.Model):
    _name = 'sweeterp.proveedor'
    _description = 'Proveedor de materias primas y decoración creativa'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre comercial', required=True)
    cif = fields.Char(string='CIF / NIF', required=True)
    telefono = fields.Char(string='Teléfono')
    email = fields.Char(string='Correo electrónico')
    especialidad = fields.Selection(
        selection=[
            ('materias_primas', 'Materias primas básicas'),
            ('decoracion', 'Decoración creativa y fondant'),
            ('chocolateria', 'Coberturas y chocolate'),
            ('packaging', 'Packaging personalizado'),
        ],
        string='Especialidad',
        default='materias_primas',
        required=True,
    )
    plazo_entrega_dias = fields.Integer(string='Plazo de entrega (días)', default=2)
    activo = fields.Boolean(string='Activo', default=True)

    # Relación One2many: un proveedor suministra varios ingredientes
    ingrediente_ids = fields.One2many(
        comodel_name='sweeterp.ingrediente',
        inverse_name='proveedor_id',
        string='Ingredientes suministrados',
    )

    # Campo calculado: número total de ingredientes que suministra
    numero_ingredientes = fields.Integer(
        string='Número de ingredientes',
        compute='_compute_numero_ingredientes',
        store=True,
    )

    @api.depends('ingrediente_ids')
    def _compute_numero_ingredientes(self):
        for record in self:
            record.numero_ingredientes = len(record.ingrediente_ids)

    @api.constrains('plazo_entrega_dias')
    def _check_plazo_entrega(self):
        for record in self:
            if record.plazo_entrega_dias < 0:
                raise ValidationError('El plazo de entrega no puede ser negativo.')