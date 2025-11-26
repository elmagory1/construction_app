// Copyright (c) 2025, Mohamed Almagory and contributors
// For license information, please see license.txt

frappe.ui.form.on('BOQ Item', {
	item_code: function(frm) {
		if (frm.doc.item_code) {
			// Fetch item details when item is selected
			frappe.call({
				method: 'frappe.client.get',
				args: {
					doctype: 'Item',
					name: frm.doc.item_code
				},
				callback: function(r) {
					if (r.message) {
						let item = r.message;
						
						// Validate that it's a service item
						if (item.is_stock_item) {
							frappe.msgprint({
								title: __('Invalid Item'),
								message: __('Only service items are allowed in BOQ. Stock items cannot be used.'),
								indicator: 'red'
							});
							frm.set_value('item_code', '');
							return;
						}
						
						// Auto-fill fields if not already set
						if (!frm.doc.description) {
							frm.set_value('description', item.description || item.item_name);
						}
						
						if (!frm.doc.uom) {
							frm.set_value('uom', item.stock_uom);
						}
						
						if (!frm.doc.gl_account && item.expense_account) {
							frm.set_value('gl_account', item.expense_account);
						}
					}
				}
			});
		}
	},
	
	quantity: function(frm) {
		calculate_total_value(frm);
	},
	
	unit_rate: function(frm) {
		calculate_total_value(frm);
	}
});

function calculate_total_value(frm) {
	if (frm.doc.quantity && frm.doc.unit_rate) {
		let total = flt(frm.doc.quantity) * flt(frm.doc.unit_rate);
		frm.set_value('total_value', total);
	}
}

// Filter item_code to show only service items
frappe.ui.form.on('BOQ Item', {
	setup: function(frm) {
		frm.set_query('item_code', function() {
			return {
				filters: {
					'is_stock_item': 0,  // Only service items
					'disabled': 0        // Only active items
				}
			};
		});
	}
});
