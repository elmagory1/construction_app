// Copyright (c) 2025, Mohamed Almagory and contributors
// For license information, please see license.txt

frappe.ui.form.on('Construction Contract', {
	refresh: function(frm) {
		// Add dashboard links
		if (frm.doc.docstatus === 1) {
			frm.add_custom_button(__('Create BOQ'), function() {
				frappe.new_doc('BOQ', {
					contract: frm.doc.name,
					project: frm.doc.project
				});
			}, __('Create'));
			
			frm.add_custom_button(__('Create Mobilization Advance'), function() {
				frappe.new_doc('Mobilization Advance', {
					contract: frm.doc.name,
					project: frm.doc.project
				});
			}, __('Create'));
			
			frm.add_custom_button(__('Create Variation Order'), function() {
				frappe.new_doc('Variation Order', {
					contract: frm.doc.name,
					project: frm.doc.project
				});
			}, __('Create'));
		}
	},
	
	mobilization_percent: function(frm) {
		calculate_mobilization_amount(frm);
	},
	
	contract_value: function(frm) {
		calculate_mobilization_amount(frm);
	}
});

function calculate_mobilization_amount(frm) {
	if (frm.doc.mobilization_percent && frm.doc.contract_value) {
		let amount = flt(frm.doc.contract_value) * flt(frm.doc.mobilization_percent) / 100;
		frm.set_value('mobilization_amount', amount);
	}
}
