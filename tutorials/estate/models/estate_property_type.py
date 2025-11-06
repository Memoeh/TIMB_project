from odoo import models, fields

class EstatePropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Real Estate Property Type"
    name = fields.Char(string="Name", required=True)
    _order = "name"   # 👈 alphabetical by name
    sequence = fields.Integer(string="Sequence", default=10)
    property_ids = fields.One2many(
        "estate.property",   # related model
        "property_type_id",  # inverse field
        string="Properties"
    )
    _sql_constraints = [
        ('property_type_name_unique', 'UNIQUE(name)',
         'The property type name must be unique.'),
    ]
    _sql_constraints = [
        ('unique_tag_name',
         'unique(name)',
         'Tag name must be unique.'),
    ]
    property_type_id = fields.Many2one(string="Name", required=True)

