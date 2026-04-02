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
    'author': 'gigabit',
    'license': 'OPL-1',
    'price': 49.00,
    'currency': 'USD',
    'depends': ['sale', 'account', 'purchase', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/giga_template_selector_view.xml',
        'views/res_config_settings_views.xml',
        'report/giga_report_partials.xml',
        'report/giga_report_saleorder.xml',
        'report/giga_report_invoice.xml',
        'report/giga_report_purchaseorder.xml',
        'report/giga_report_deliveryslip.xml',
        'report/report_actions.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'giga_pdf_report/static/src/css/template_selector.css',
            'giga_pdf_report/static/src/js/template_selector.js',
        ],
        'web.assets_frontend': [
            'giga_pdf_report/static/src/css/template_selector.css',
        ],
    },
    'installable': True,
    'application': True,
}
