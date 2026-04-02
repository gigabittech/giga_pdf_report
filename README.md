# Giga PDF Report Pro - Enhanced Edition

## Overview

Giga PDF Report Pro is a premium Odoo module that provides 10 beautifully designed, modern QWeb PDF report templates for Odoo 19. This enhanced edition includes a visual template selector with thumbnail previews, making it easier than ever to customize your document appearance.

## Features

### Core Functionality

- ✅ **10 Professional Templates**: Choose from 10 distinct design styles
- ✅ **4 Document Types**: Supports Sale Order/Quotation, Invoice, Purchase Order, and Delivery Slip
- ✅ **Automatic Integration**: Seamlessly replaces default Odoo reports
- ✅ **Customization Options**: Accent colors, logo position, font size, and custom footer text
- ✅ **Product Images**: Optional display of product thumbnails in line items

### New Enhancements (v2.0)

#### Visual Template Selector
- **Thumbnail Previews**: See exactly what each template looks like before selecting
- **Interactive Grid Layout**: Modern, responsive grid display of all templates
- **One-Click Selection**: Simply click on a template card to select it
- **Visual Feedback**: Clear indication of currently selected template
- **Keyboard Navigation**: Accessible keyboard controls for template selection
- **Hover Effects**: Smooth animations and transitions for better UX

#### Modern UI/UX
- **Clean Design**: Modern, minimalist interface
- **Responsive Layout**: Works perfectly on all screen sizes
- **Dark Mode Support**: Automatic adaptation to system preferences
- **Smooth Animations**: Polished transitions and micro-interactions
- **Accessibility**: WCAG-compliant with proper ARIA labels and keyboard support

## Template Styles

1. **Minimal Clean** - Clean and simple design for a professional look
2. **Corporate Blue** - Professional corporate style with blue accents
3. **Bold Modern** - Bold and contemporary design
4. **Elegant Serif** - Elegant design with gold accents
5. **Tech Startup** - Modern tech aesthetic
6. **Warm Professional** - Warm and inviting color scheme
7. **Classic Stripe** - Stripe-inspired design
8. **Compact Dense** - Space-efficient layout for detailed documents
9. **Dark Header** - Dark modern theme
10. **Colorful Accent** - Vibrant gradient design

## Installation

1. Purchase the module from the Odoo Apps Store
2. Download the module files
3. Copy the `giga_pdf_report` folder to your Odoo addons directory
4. Update your Odoo apps list: `./odoo-bin -u all -d your_database`
5. Install the module from Apps menu

## Configuration

### Accessing Settings

After installation:

1. Go to **Settings** > **General Settings**
2. Find the **"Giga PDF Reports"** section
3. Click on the section to expand configuration options

### Selecting a Template

1. In the **"Active Template"** setting, you'll see a grid of template cards
2. Each card shows:
   - A thumbnail preview of the template
   - Template name
   - Brief description
3. Click on any template card to select it
4. The selected template will be highlighted with a blue border and checkmark
5. Your selection is automatically saved

### Customization Options

- **Accent Color**: Choose your brand color using the color picker
- **Show Product Images**: Toggle to display product thumbnails in line items
- **Logo Position**: Select Left, Center, or Right alignment
- **Font Size**: Choose Small, Medium, or Large
- **Custom Footer Text**: Add bank details, terms, or other information

## Usage

Once configured, the module works automatically:

1. Navigate to any supported document (Invoice, Sale Order, etc.)
2. Click **"Print"** or **"Send by Email"**
3. The PDF will be generated using your selected template
4. All documents will consistently use your chosen design

## Technical Details

### File Structure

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
├── static/
│   ├── img/
│   │   ├── template_01_minimal.svg
│   │   ├── template_02_corporate.svg
│   │   ├── ... (all 10 template thumbnails)
│   └── src/
│       ├── css/
│       │   ├── giga_base.css
│       │   ├── template_01_minimal.css
│       │   ├── ... (all 10 template CSS files)
│       │   └── template_selector.css
│       └── js/
│           └── template_selector.js
├── views/
│   ├── giga_template_selector_view.xml
│   └── res_config_settings_views.xml
└── security/
    └── ir.model.access.csv
```

### Dependencies

- Odoo 19.0
- `sale` module
- `account` module
- `purchase` module
- `stock` module

### Browser Compatibility

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Accessibility Features

- **Keyboard Navigation**: Use arrow keys to navigate between templates
- **Screen Reader Support**: Proper ARIA labels and roles
- **Focus Indicators**: Clear visual focus states
- **Color Contrast**: WCAG AA compliant color ratios
- **Responsive Design**: Works with screen magnifiers

## Customization

### Adding New Templates

To add a new template:

1. Create a new CSS file in `static/src/css/`
2. Create a thumbnail SVG in `static/img/`
3. Add the template option to `models/res_company.py`
4. Update the visual selector in `views/giga_template_selector_view.xml`

### Modifying Existing Templates

Each template has its own CSS file. Modify the styles in the respective CSS file to customize the appearance.

## Troubleshooting

### Template Not Applying

- Ensure the module is properly installed
- Check that you've selected a template in settings
- Clear your browser cache
- Restart Odoo server

### Thumbnails Not Displaying

- Verify the SVG files exist in `static/img/`
- Check file permissions
- Ensure the assets are properly loaded

### Styles Not Loading

- Check the assets are included in `__manifest__.py`
- Clear Odoo cache: `./odoo-bin -u all -d your_database`
- Verify CSS files are not corrupted

## Support

For issues or questions:

- Email: support@gigabit.com
- Documentation: https://docs.gigabit.com/giga-pdf-report
- Community Forum: https://community.odoo.com

## Changelog

### Version 2.0.0 (Current)
- ✨ Added visual template selector with thumbnail previews
- ✨ Implemented interactive grid layout
- ✨ Added keyboard navigation support
- ✨ Improved accessibility with ARIA labels
- ✨ Enhanced responsive design
- ✨ Added smooth animations and transitions
- ✨ Improved dark mode support
- 🐛 Fixed template selection persistence
- 📝 Updated documentation

### Version 1.0.0
- Initial release with 10 templates
- Basic dropdown selector
- Core customization options

## License

OPL-1 (Odoo Proprietary License v1.0)

## Credits

Developed by Gigabit
Design by Gigabit Design Team

---

**Note**: This module requires a valid license. Please ensure you have purchased the module from the official Odoo Apps Store.
