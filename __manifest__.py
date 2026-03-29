{
    'name': 'Giga PDF Report Pro',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': '10 beautifully designed, modern QWeb PDF report templates for Odoo 19',
    'description': """
Giga PDF Report Pro ships 10 beautifully designed, modern QWeb PDF report templates for Odoo 19's four core document types: 
Sale Order/Quotation, Invoice, Purchase Order, and Delivery Slip. 
Install, select your style from settings, and every printed/emailed document instantly looks professional.
    """,
    'author': 'Sajib / Giga',
    'license': 'OPL-1',
    'price': 49.00,
    'currency': 'USD',
    'depends': ['sale', 'account', 'purchase', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings_views.xml',
        'report/giga_report_partials.xml',
        'report/giga_report_saleorder.xml',
        'report/giga_report_invoice.xml',
        'report/giga_report_purchaseorder.xml',
        'report/giga_report_deliveryslip.xml',
        'report/report_actions.xml',
    ],
    'assets': {
        'web.report_assets_common': [
            'giga_pdf_report_pro/static/src/css/giga_base.css',
            'giga_pdf_report_pro/static/src/css/template_01_minimal.css',
            'giga_pdf_report_pro/static/src/css/template_02_corporate.css',
            'giga_pdf_report_pro/static/src/css/template_03_bold.css',
            'giga_pdf_report_pro/static/src/css/template_04_elegant.css',
            'giga_pdf_report_pro/static/src/css/template_05_tech.css',
            'giga_pdf_report_pro/static/src/css/template_06_warm.css',
            'giga_pdf_report_pro/static/src/css/template_07_stripe.css',
            'giga_pdf_report_pro/static/src/css/template_08_compact.css',
            'giga_pdf_report_pro/static/src/css/template_09_dark.css',
            'giga_pdf_report_pro/static/src/css/template_10_colorful.css',
        ],
    },
    'installable': True,
    'application': True,
}
