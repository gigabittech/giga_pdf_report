# Quick Fix for Odoo Upgrade Error

## Error: FileNotFoundError for giga_template_selector_view.xml

This error occurs because Odoo has cached the old file reference. Follow these steps to fix it:

## Solution Steps

### Step 1: Stop Odoo Server
Stop your Odoo server completely.

### Step 2: Clear Odoo Cache
Delete the cache directory:
```
Windows: Delete the folder: C:\Program Files\Odoo 19.0.20260328\server\.cache
Linux: rm -rf ~/.local/share/Odoo/cache
```

### Step 3: Verify Files
Make sure these files exist in your module:
- ✅ `__manifest__.py`
- ✅ `views/res_config_settings_views.xml`
- ✅ `static/src/css/template_selector.css`
- ✅ `static/src/js/template_selector.js`
- ✅ All 10 SVG files in `static/img/`

Make sure this file does NOT exist (it was deleted):
- ❌ `views/giga_template_selector_view.xml`

### Step 4: Restart Odoo Server
Start your Odoo server again.

### Step 5: Update Module
1. Go to Apps menu
2. Search for "Giga PDF Report"
3. Click "Upgrade" button
4. Wait for upgrade to complete

### Step 6: Test
1. Go to Settings > General Settings
2. Find "Giga PDF Reports" section
3. Verify visual template selector displays

## Alternative Solution (If Above Doesn't Work)

### Force Module Reinstall
1. Go to Apps menu
2. Remove "Giga PDF Report" module
3. Update Apps list
4. Reinstall "Giga PDF Report" module

## Verify Manifest
Your `__manifest__.py` should look like this:

```python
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
            'giga_pdf_report_pro/static/src/css/template_selector.css',
            'giga_pdf_report_pro/static/src/js/template_selector.js',
        ],
        'web.assets_frontend': [
            'giga_pdf_report_pro/static/src/css/template_selector.css',
        ],
    },
    'installable': True,
    'application': True,
}
```

## Check File Structure

Your module should have this structure:

```
giga_pdf_report/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── res_company.py
│   └── res_config_settings.py
├── report/
│   ├── giga_report_partials.xml
│   ├── giga_report_saleorder.xml
│   ├── giga_report_invoice.xml
│   ├── giga_report_purchaseorder.xml
│   ├── giga_report_deliveryslip.xml
│   └── report_actions.xml
├── security/
│   └── ir.model.access.csv
├── static/
│   ├── img/
│   │   ├── template_01_minimal.svg
│   │   ├── template_02_corporate.svg
│   │   ├── template_03_bold.svg
│   │   ├── template_04_elegant.svg
│   │   ├── template_05_tech.svg
│   │   ├── template_06_warm.svg
│   │   ├── template_07_stripe.svg
│   │   ├── template_08_compact.svg
│   │   ├── template_09_dark.svg
│   │   └── template_10_colorful.svg
│   └── src/
│       ├── css/
│       │   ├── giga_base.css
│       │   ├── template_01_minimal.css
│       │   ├── template_02_corporate.css
│       │   ├── template_03_bold.css
│       │   ├── template_04_elegant.css
│       │   ├── template_05_tech.css
│       │   ├── template_06_warm.css
│       │   ├── template_07_stripe.css
│       │   ├── template_08_compact.css
│       │   ├── template_09_dark.css
│       │   ├── template_10_colorful.css
│       │   └── template_selector.css
│       └── js/
│           └── template_selector.js
└── views/
    ├── res_config_settings_view.xml
    └── res_config_settings_views.xml
```

## If Problem Persists

1. Check Odoo logs for more details
2. Ensure you have write permissions on the module directory
3. Try updating from command line:
   ```
   ./odoo-bin -u giga_pdf_report -d your_database --stop-after-init
   ```

## Support

If you still encounter issues, please provide:
- Full error traceback
- Odoo version
- Python version
- Operating system

---

**Last Updated**: 2026-04-02
**Module Version**: 2.0.0
