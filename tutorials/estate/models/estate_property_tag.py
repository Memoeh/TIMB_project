from odoo import models, fields

class EstatePropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Property Tag"
    name = fields.Char(required=True)
    _order = "name"         
    color = fields.Integer(string="Color")

    _sql_constraints = [
        ('unique_tag_name',
         'unique(name)',
         'Tag name must be unique.'),
    ]


