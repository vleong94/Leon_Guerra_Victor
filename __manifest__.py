# -*- coding: utf-8 -*-
{
    'name': 'SweetERP - Repostería Creativa',
    'version': '19.0.1.0.0',
    'summary': 'Gestión integral de pastelería artesanal especializada en Repostería Creativa y Proveedores',
    'description': """
        Módulo SweetERP desarrollado para Odoo 19 (SGE - 2º DAM).
        Especialidad asignada (DNI terminado en 9): Repostería Creativa.
        Funcionalidad extra (inicial primer apellido L): Gestión de Proveedores.

        Permite administrar categorías, productos creativos, ingredientes,
        pedidos con control de estados y proveedores de materias primas.
    """,
    'author': 'Víctor León Guerra',
    'category': 'Sales',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/categoria_views.xml',
        'views/proveedor_views.xml',
        'views/ingrediente_views.xml',
        'views/producto_views.xml',
        'views/pedido_views.xml',
        'views/menu_views.xml',
    ],
    'demo': [
        # En el Paso 5 añadiremos aquí los registros demo obligatorios y creativos
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}