# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Pedido(models.Model):
    _name = 'sweeterp.pedido'
    _description = 'Pedido de cliente de repostería creativa'
    _rec_name = 'referencia'

    # Campos obligatorios del enunciado
    referencia = fields.Char(string='Referencia', required=True)
    fecha = fields.Date(
        string='Fecha del pedido',
        default=fields.Date.context_today,
        required=True,
    )
    estado = fields.Selection(
        selection=[
            ('borrador', 'Borrador'),
            ('confirmado', 'Confirmado'),
            ('preparado', 'Preparado'),
            ('entregado', 'Entregado'),
        ],
        string='Estado',
        default='borrador',
        required=True,
    )

    # Campos adicionales para encargos de repostería creativa
    cliente = fields.Char(string='Cliente', required=True)
    cantidad = fields.Integer(string='Cantidad', default=1, required=True)
    dedicatoria = fields.Text(string='Dedicatoria / Notas de diseño')
    fecha_entrega = fields.Date(string='Fecha de entrega')

    # Relación Many2one obligatoria hacia el producto principal
    producto_id = fields.Many2one(
        comodel_name='sweeterp.producto',
        string='Producto principal',
        required=True,
        ondelete='restrict',
    )

    # Campo calculado: importe total del pedido
    importe_total = fields.Float(
        string='Importe total (€)',
        compute='_compute_importe_total',
        store=True,
    )

    @api.depends('cantidad', 'producto_id.precio')
    def _compute_importe_total(self):
        for record in self:
            record.importe_total = record.cantidad * (record.producto_id.precio or 0.0)

    @api.constrains('cantidad', 'fecha', 'fecha_entrega')
    def _check_datos_pedido(self):
        for record in self:
            if record.cantidad <= 0:
                raise ValidationError('La cantidad del pedido debe ser mayor que cero.')
            if record.fecha_entrega and record.fecha and record.fecha_entrega < record.fecha:
                raise ValidationError('La fecha de entrega no puede ser anterior a la fecha del pedido.')

    # Métodos Python invocados desde botones en la vista Form
    def confirmar_pedido(self):
        for record in self:
            if record.estado != 'borrador':
                raise ValidationError('Solo se pueden confirmar pedidos en estado Borrador.')
            record.estado = 'confirmado'

    def marcar_preparado(self):
        for record in self:
            if record.estado != 'confirmado':
                raise ValidationError('Solo se pueden marcar como preparados los pedidos Confirmados.')
            record.estado = 'preparado'

    def marcar_entregado(self):
        for record in self:
            if record.estado != 'preparado':
                raise ValidationError('Solo se pueden marcar como entregados los pedidos Preparados.')
            record.estado = 'entregado'