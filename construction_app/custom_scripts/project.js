// Copyright (c) 2025, Construction App and contributors
// For license information, please see license.txt

frappe.ui.form.on('Project', {
    refresh: function(frm) {
        // Add button to refresh financial summary
        if (frm.doc.construction_contract) {
            frm.add_custom_button(__('Refresh Financial Summary'), function() {
                refresh_project_financials(frm);
            }, __('Actions'));
            
            // Add button to view project costs
            frm.add_custom_button(__('View Project Costs'), function() {
                view_project_costs(frm);
            }, __('Actions'));
            
            // Add button to add project cost
            frm.add_custom_button(__('Add Project Cost'), function() {
                add_project_cost(frm);
            }, __('Actions'));
        }
        
        // Set indicator colors
        set_financial_indicators(frm);
    },
    
    construction_contract: function(frm) {
        // Fetch contract details when contract is selected
        if (frm.doc.construction_contract) {
            frappe.db.get_doc('Construction Contract', frm.doc.construction_contract).then(contract => {
                frm.set_value('contract_value', contract.contract_value);
                frm.set_value('currency', contract.currency);
                refresh_project_financials(frm);
            });
        }
    }
});

function refresh_project_financials(frm) {
    frappe.call({
        method: 'construction_app.construction_management.doctype.project_updater.refresh_project_financials',
        args: {
            project_name: frm.doc.name
        },
        callback: function(r) {
            if (r.message) {
                frappe.show_alert({
                    message: __('Financial summary updated successfully'),
                    indicator: 'green'
                });
                frm.reload_doc();
            }
        }
    });
}

function view_project_costs(frm) {
    frappe.route_options = {
        "project": frm.doc.name
    };
    frappe.set_route("List", "Project Cost Entry");
}

function add_project_cost(frm) {
    let d = new frappe.ui.Dialog({
        title: __('Add Project Cost'),
        fields: [
            {
                fieldtype: 'Date',
                fieldname: 'posting_date',
                label: __('Date'),
                reqd: 1,
                default: frappe.datetime.get_today()
            },
            {
                fieldtype: 'Select',
                fieldname: 'cost_type',
                label: __('Cost Type'),
                options: [
                    'Direct Cost',
                    'Indirect Cost',
                    'Administrative Cost',
                    'Tender Cost',
                    'Commission',
                    'Other'
                ],
                reqd: 1
            },
            {
                fieldtype: 'Data',
                fieldname: 'cost_category',
                label: __('Cost Category'),
                description: __('e.g., Tender Documents, Consultant Fees')
            },
            {
                fieldtype: 'Small Text',
                fieldname: 'description',
                label: __('Description'),
                reqd: 1
            },
            {
                fieldtype: 'Currency',
                fieldname: 'amount',
                label: __('Amount'),
                reqd: 1
            }
        ],
        primary_action_label: __('Create'),
        primary_action(values) {
            frappe.call({
                method: 'frappe.client.insert',
                args: {
                    doc: {
                        doctype: 'Project Cost Entry',
                        project: frm.doc.name,
                        contract: frm.doc.construction_contract,
                        posting_date: values.posting_date,
                        cost_type: values.cost_type,
                        cost_category: values.cost_category,
                        description: values.description,
                        amount: values.amount,
                        currency: frm.doc.currency
                    }
                },
                callback: function(r) {
                    if (r.message) {
                        frappe.show_alert({
                            message: __('Project cost created: {0}', [r.message.name]),
                            indicator: 'green'
                        });
                        d.hide();
                        refresh_project_financials(frm);
                    }
                }
            });
        }
    });
    
    d.show();
}

function set_financial_indicators(frm) {
    // Set color indicators for financial fields
    if (frm.doc.execution_percentage) {
        let color = 'blue';
        if (frm.doc.execution_percentage >= 75) {
            color = 'green';
        } else if (frm.doc.execution_percentage >= 50) {
            color = 'orange';
        } else if (frm.doc.execution_percentage < 25) {
            color = 'red';
        }
        
        frm.dashboard.add_indicator(__('Execution: {0}%', [frm.doc.execution_percentage.toFixed(2)]), color);
    }
    
    if (frm.doc.pending_receipt && frm.doc.pending_receipt > 0) {
        frm.dashboard.add_indicator(__('Pending Receipt: {0}', [format_currency(frm.doc.pending_receipt, frm.doc.currency)]), 'orange');
    }
    
    if (frm.doc.total_project_costs && frm.doc.total_project_costs > 0) {
        frm.dashboard.add_indicator(__('Project Costs: {0}', [format_currency(frm.doc.total_project_costs, frm.doc.currency)]), 'red');
    }
}
