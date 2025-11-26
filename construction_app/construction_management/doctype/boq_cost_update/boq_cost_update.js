// Copyright (c) 2025, Your Company and contributors
// For license information, please see license.txt

frappe.ui.form.on('BOQ Cost Update', {
	refresh: function(frm) {
		// Add custom buttons based on status
		if (frm.doc.docstatus === 0) {
			if (frm.doc.status === "Draft" || frm.doc.status === "Pending Approval") {
				// Approve button
				frm.add_custom_button(__('Approve'), function() {
					frappe.call({
						method: 'construction_app.construction_management.doctype.boq_cost_update.boq_cost_update.approve_cost_update',
						args: {
							cost_update_name: frm.doc.name
						},
						callback: function(r) {
							frm.reload_doc();
						}
					});
				}, __('Actions'));
				
				// Reject button
				frm.add_custom_button(__('Reject'), function() {
					frappe.prompt({
						label: __('Rejection Reason'),
						fieldname: 'reason',
						fieldtype: 'Small Text',
						reqd: 1
					}, function(values) {
						frappe.call({
							method: 'construction_app.construction_management.doctype.boq_cost_update.boq_cost_update.reject_cost_update',
							args: {
								cost_update_name: frm.doc.name,
								rejection_reason: values.reason
							},
							callback: function(r) {
								frm.reload_doc();
							}
						});
					}, __('Reject Cost Update'));
				}, __('Actions'));
			}
		}
		
		// Set indicator colors
		frm.set_indicator_formatter('status', function(doc) {
			let indicator = 'orange';
			if (doc.status === 'Approved') {
				indicator = 'green';
			} else if (doc.status === 'Rejected') {
				indicator = 'red';
			} else if (doc.status === 'Cancelled') {
				indicator = 'gray';
			}
			return indicator;
		});
	},
	
	boq_item: function(frm) {
		// Fetch BOQ Item details when selected
		if (frm.doc.boq_item) {
			frappe.call({
				method: 'construction_app.construction_management.doctype.boq_cost_update.boq_cost_update.get_boq_item_details',
				args: {
					boq_item: frm.doc.boq_item
				},
				callback: function(r) {
					if (r.message) {
						frm.set_value('item_code', r.message.item_code);
						frm.set_value('old_estimated_cost', r.message.old_estimated_cost);
						frm.refresh_field('item_code');
						frm.refresh_field('old_estimated_cost');
					}
				}
			});
		}
	},
	
	new_estimated_cost: function(frm) {
		// Calculate differences when new cost is entered
		calculate_impact(frm);
	}
});

function calculate_impact(frm) {
	if (frm.doc.old_estimated_cost && frm.doc.new_estimated_cost) {
		// Cost difference
		let cost_diff = frm.doc.new_estimated_cost - frm.doc.old_estimated_cost;
		frm.set_value('cost_difference', cost_diff);
		
		// Cost difference percentage
		if (frm.doc.old_estimated_cost) {
			let cost_diff_pct = (cost_diff / frm.doc.old_estimated_cost) * 100;
			frm.set_value('cost_difference_percentage', cost_diff_pct);
		}
		
		// Show warning if cost increase is significant
		if (cost_diff > 0) {
			let pct = (cost_diff / frm.doc.old_estimated_cost) * 100;
			if (pct > 10) {
				frappe.msgprint({
					title: __('Warning'),
					indicator: 'orange',
					message: __('Cost increase is {0}%. Please provide detailed justification.', [pct.toFixed(2)])
				});
			}
		}
	}
}
