// Copyright (c) 2025, Your Company and contributors
// For license information, please see license.txt

frappe.ui.form.on('BOQ Manual Cost Entry', {
	refresh: function(frm) {
		// Set indicator colors based on docstatus
		if (frm.doc.docstatus === 1) {
			frm.set_indicator_formatter('cost_type', function(doc) {
				return 'green';
			});
		}
	},
	
	setup: function(frm) {
		// Setup query for BOQ Item to filter by selected BOQ
		frm.set_query('boq_item', function() {
			if (!frm.doc.boq) {
				frappe.msgprint(__('Please select BOQ first'));
				return;
			}
			return {
				filters: {
					'parent': frm.doc.boq,
					'parenttype': 'BOQ'
				}
			};
		});
	},
	
	boq: function(frm) {
		// Clear BOQ Item when BOQ changes
		if (frm.doc.boq_item) {
			frm.set_value('boq_item', '');
			frm.set_value('item_code', '');
			frm.set_value('item_name', '');
			frm.set_value('uom', '');
		}
	},
	
	boq_item: function(frm) {
		// Fetch BOQ Item details when selected
		if (frm.doc.boq_item) {
			frappe.call({
				method: 'construction_app.construction_management.doctype.boq_manual_cost_entry.boq_manual_cost_entry.get_boq_item_details',
				args: {
					boq_item: frm.doc.boq_item
				},
				callback: function(r) {
					if (r.message) {
						frm.set_value('item_code', r.message.item_code);
						frm.set_value('item_name', r.message.item_name);
						frm.set_value('uom', r.message.uom);
						frm.refresh_field('item_code');
						frm.refresh_field('item_name');
						frm.refresh_field('uom');
						
						// Show estimated cost as reference
						if (r.message.estimated_cost) {
							frappe.msgprint({
								title: __('Reference'),
								indicator: 'blue',
								message: __('Estimated Cost: {0}', [format_currency(r.message.estimated_cost)])
							});
						}
					}
				}
			});
		}
	},
	
	quantity: function(frm) {
		calculate_total(frm);
	},
	
	cost_per_unit: function(frm) {
		calculate_total(frm);
	}
});

function calculate_total(frm) {
	if (frm.doc.quantity && frm.doc.cost_per_unit) {
		let total = frm.doc.quantity * frm.doc.cost_per_unit;
		frm.set_value('total_cost', total);
	}
}
