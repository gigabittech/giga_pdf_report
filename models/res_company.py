from odoo import models, fields

class ResCompany(models.Model):
    _inherit = 'res.company'

    giga_report_template = fields.Selection([
        ('template_01_minimal', 'Minimal Clean'),
        ('template_02_corporate', 'Corporate Blue'),
        ('template_03_bold', 'Bold Modern'),
        ('template_04_elegant', 'Elegant Serif'),
        ('template_05_tech', 'Tech Startup'),
        ('template_06_warm', 'Warm Professional'),
        ('template_07_stripe', 'Classic Stripe'),
        ('template_08_compact', 'Compact Dense'),
        ('template_09_dark', 'Dark Header'),
        ('template_10_colorful', 'Colorful Accent'),
    ], string='Active Template', default='template_01_minimal')

    giga_accent_color = fields.Char(string='Accent Color', default='#2E86C1')
    giga_show_product_images = fields.Boolean(string='Show Product Images', default=False)
    giga_custom_footer_text = fields.Text(string='Custom Footer Text')
    
    giga_logo_position = fields.Selection([
        ('left', 'Left'),
        ('center', 'Center'),
        ('right', 'Right'),
    ], string='Logo Position', default='left')
    
    giga_font_size = fields.Selection([
        ('small', 'Small'),
        ('medium', 'Medium'),
        ('large', 'Large'),
    ], string='Font Size', default='medium')
