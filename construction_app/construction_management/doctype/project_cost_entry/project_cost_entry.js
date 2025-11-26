// Copyright (c) 2025, Construction App and contributors
// For license information, please see license.txt

frappe.ui.form.on('Project Cost Entry', {
    refresh: function(frm) {
        // Add button to create journal entry
        if (frm.doc.docstatus === 1 && !frm.doc.journal_entry) {
            frm.add_custom_button(__('Create Journal Entry'), function() {
                create_journal_entry(frm);
            });
        }
        
        // Add button to view journal entry
        if (frm.doc.journal_entry) {
            frm.add_custom_button(__('View Journal Entry'), function() {
                frappe.set_route('Form', 'Journal Entry', frm.doc.journal_entry);
            });
        }
        
        // Add dashboard indicators
        add_cost_entry_dashboard_indicators(frm);
    },
    
    project: function(frm) {
        // Fetch contract when project is selected
        if (frm.doc.project) {
            frappe.db.get_value('Project', frm.doc.project, ['construction_contract', 'currency'], function(r) {
                if (r) {
                    frm.set_value('contract', r.construction_contract);
                    frm.set_value('currency', r.currency);
                }
            });
        }
    },
    
    cost_type: function(frm) {
        // Set default category based on type
        if (frm.doc.cost_type && !frm.doc.cost_category) {
            let categories = {
                'Tender Cost': 'Tender Documents Purchase',
                'Commission': 'Sales Commission',
                'Administrative Cost': 'Office Expenses',
                'Direct Cost': 'Project Direct Cost',
                'Indirect Cost': 'Project Indirect Cost'
            };
            
            if (categories[frm.doc.cost_type]) {
                frm.set_value('cost_category', categories[frm.doc.cost_type]);
            }
        }
    }
});

function create_journal_entry(frm) {
    frappe.call({
        method: 'construction_app.construction_management.doctype.project_cost_entry.project_cost_entry.create_journal_entry',
        args: {
            cost_entry_name: frm.doc.name
        },
        callback: function(r) {
            if (r.message) {
                frappe.show_alert({
                    message: __('Journal Entry created: {0}', [r.message]),
                    indicator: 'green'
                });
                frm.reload_doc();
                frappe.set_route('Form', 'Journal Entry', r.message);
            }
        }
    });
}

function add_cost_entry_dashboard_indicators(frm) {
    if (!frm.doc.docstatus) return;
    
    // Amount
    if (frm.doc.amount) {
        let color = 'blue';
        if (frm.doc.cost_type === 'Tender Cost') color = 'orange';
        else if (frm.doc.cost_type === 'Commission') color = 'red';
        
        frm.dashboard.add_indicator(__('Amount: {0}', 
            [format_currency(frm.doc.amount, frm.doc.currency)]), color);
    }
    
    // Cost Type
    if (frm.doc.cost_type) {
        frm.dashboard.add_indicator(__('Type: {0}', [frm.doc.cost_type]), 'blue');
    }
    
    // Journal Entry Status
    if (frm.doc.journal_entry) {
        frm.dashboard.add_indicator(__('Journal Entry: {0}', [frm.doc.journal_entry]), 'green');
    } else if (frm.doc.docstatus === 1) {
        frm.dashboard.add_indicator(__('Journal Entry: Not Created'), 'orange');
    }
}
