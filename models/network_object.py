from odoo import api, fields, models


class FabricqNetworkObject(models.Model):
    _name = 'fabricq.network.object'
    _description = 'Tīkla objekts'
    _order = 'complete_name'
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _parent_store = True
    _rec_name = "complete_name"

    name = fields.Char(string='Nosaukums', required=True, tracking=True)
    code = fields.Char(string='Kods')
    object_type = fields.Selection([('station', 'Stacija'), ('reservoir', 'Rezervuārs'), ('pump', 'Sūkņu stacija'), ('pipe', 'Cauruļvada posms'), ('chamber', 'Aka vai kamera'), ('hydrant', 'Hidrants'), ('property', 'Nekustamais īpašums')], string='Objekta veids')
    parent_id = fields.Many2one('fabricq.network.object', string='Augstāks objekts', index=True, ondelete='restrict')
    address = fields.Char(string='Adrese')
    length_m = fields.Float(string='Garums, m')
    diameter_mm = fields.Integer(string='Diametrs, mm')
    material = fields.Char(string='Materiāls')
    install_year = fields.Integer(string='Ierīkošanas gads')
    equipment_ids = fields.Many2many('maintenance.equipment', string='Iekārtas')
    active = fields.Boolean(string='Aktīvs', default=True)
    parent_path = fields.Char(index=True)
    child_ids = fields.One2many("fabricq.network.object", "parent_id", string="Ietilpstošie objekti")
    complete_name = fields.Char(string="Pilnais nosaukums", compute="_compute_complete_name", store=True, recursive=True)

    @api.depends("name", "parent_id.complete_name")
    def _compute_complete_name(self):
        for rec in self:
            rec.complete_name = "%s / %s" % (rec.parent_id.complete_name, rec.name) if rec.parent_id else rec.name
