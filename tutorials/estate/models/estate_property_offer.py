from odoo import models, fields,api
from datetime import timedelta
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Real Estate Property Offer"
    price = fields.Float(string="Price")
    _order = "price desc"   # 👈 descending price


    _sql_constraints = [
        ('check_offer_price_positive',
         'CHECK(price > 0)',
         'The offer price must be strictly positive.'),
    ]
    partner_id = fields.Many2one("res.partner", string="Buyer", required=True)
    property_id = fields.Many2one("estate.property", required=True)
    
    validity = fields.Integer(
        string="Validity (days)",
        default=7
    )

    date_deadline = fields.Date(
        string="Deadline",
        compute="_compute_date_deadline",
        inverse="_inverse_date_deadline",
        store=True
    )
    status = fields.Selection([
        ('new', 'New'),
        ('accepted', 'Accepted'),
        ('refused', 'Refused'),
    ], default='new')

    _sql_constraints = [
        # Offer price strictly positive
        ('offer_price_positive', 'CHECK(price > 0)',
         'The offer price must be strictly positive.'),
    ]

    def action_accept(self):
        for offer in self:
            # Check if another offer is already accepted for the same property
            accepted = offer.property_id.offer_ids.filtered(lambda o: o.status == 'accepted')
            if accepted:
                raise UserError("An offer has already been accepted for this property.")
            offer.status = 'accepted'
            offer.property_id.buyer_id = offer.partner_id
            offer.property_id.selling_price = offer.price
            offer.property_id.state = 'sold'

    def action_refuse(self):
        for offer in self:
            if offer.status == 'accepted':
                raise UserError("You cannot refuse an already accepted offer.")
            offer.status = 'refused'



    @api.depends("create_date", "validity")
    def _compute_date_deadline(self):
        for record in self:
            # Fallback: use today if record has no create_date yet
            create_date = record.create_date or fields.Datetime.now()
            record.date_deadline = create_date.date() + timedelta(days=record.validity)
 
    def _inverse_date_deadline(self):
        for record in self:
            create_date = record.create_date or fields.Datetime.now()
            if record.date_deadline:
                delta = record.date_deadline - create_date.date()
                record.validity = delta.days
  

    
    status = fields.Selection(
        [('accepted', 'Accepted'), ('refused', 'Refused')],
        string="Status",
        copy=False
    )
    state = fields.Selection(
    [
        ('new', 'New'),
        ('accepted', 'Accepted'),
        ('refused', 'Refused'),
    ],
    string="Status",
    default='new',
    required=True
)

    
   
    