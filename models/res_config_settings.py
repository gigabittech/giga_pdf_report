from odoo import models, fields

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    giga_report_template = fields.Selection(related='company_id.giga_report_template', readonly=False)
    giga_accent_color = fields.Char(related='company_id.giga_accent_color', readonly=False)
    giga_show_product_images = fields.Boolean(related='company_id.giga_show_product_images', readonly=False)
    giga_custom_footer_text = fields.Text(related='company_id.giga_custom_footer_text', readonly=False)
    giga_logo_position = fields.Selection(related='company_id.giga_logo_position', readonly=False)
    giga_font_size = fields.Selection(related='company_id.giga_font_size', readonly=False)