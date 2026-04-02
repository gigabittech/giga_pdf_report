/** @odoo-module **/

import { browser } from "@web/core/browser/browser";

/**
 * Giga PDF Report - Modern Odoo 19 Template Selector
 * Using ES6 modules and modern Odoo framework.
 */

function initTemplateSelector() {
    // We use standard DOM event delegation which is very safe in Odoo 19
    document.addEventListener('click', (e) => {
        const card = e.target.closest('.giga-template-card');
        if (card) {
            const template = card.getAttribute('data-template');
            const select = document.querySelector('select[name="giga_report_template"]');
            
            if (select) {
                // Update the field value
                select.value = template;
                
                // Important: Dispatch change event for Odoo's framework (OWL) to pick it up
                select.dispatchEvent(new Event('change', { bubbles: true, cancelable: true }));
                
                // Visual feedback
                document.querySelectorAll('.giga-template-card').forEach(c => {
                    c.classList.remove('selected');
                    c.setAttribute('aria-selected', 'false');
                });
                card.classList.add('selected');
                card.setAttribute('aria-selected', 'true');
                
                console.log('Giga Report: Template selected -', template);
            }
        }
    });

    // Initial sync
    syncState();
}

function syncState() {
    const select = document.querySelector('select[name="giga_report_template"]');
    if (select) {
        const currentVal = select.value;
        if (currentVal) {
            document.querySelectorAll('.giga-template-card').forEach(c => {
                c.classList.remove('selected');
                c.setAttribute('aria-selected', 'false');
            });
            const activeCard = document.querySelector('.giga-template-card[data-template="' + currentVal + '"]');
            if (activeCard) {
                activeCard.classList.add('selected');
                activeCard.setAttribute('aria-selected', 'true');
            }
        }
    }
}

// Wait for the UI to be ready
browser.setTimeout(() => {
    initTemplateSelector();
    
    // In Odoo, settings views are dynamic. We watch for changes to keep the grid synced.
    const observer = new MutationObserver(() => syncState());
    const target = document.querySelector('.o_content') || document.body;
    if (target) {
        observer.observe(target, { childList: true, subtree: true });
    }
}, 1000);

// We export an empty object to satisfy the module loader
export default {};
