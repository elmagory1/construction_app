// Copyright (c) 2025, Your Company and contributors
// For license information, please see license.txt

frappe.ui.form.on('Purchase Invoice BOQ Link', {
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
		}
		
		// Fetch project from BOQ
		if (frm.doc.boq) {
			frappe.db.get_value('BOQ', frm.doc.boq, 'project', function(r) {
				if (r && r.project) {
					frm.set_value('project', r.project);
				}
			});
		}
	},
	
	purchase_invoice: function(frm) {
		// Fetch invoice details when selected
		if (frm.doc.purchase_invoice && frm.doc.purchase_invoice_item) {
			fetch_invoice_details(frm);
		}
	},
	
	purchase_invoice_item: function(frm) {
		// Fetch invoice details when item row is selected
		if (frm.doc.purchase_invoice && frm.doc.purchase_invoice_item) {
			fetch_invoice_details(frm);
		}
	}
});

function fetch_invoice_details(frm) {
	frappe.call({
		method: 'frappe.client.get',
		args: {
			doctype: 'Purchase Invoice',
			name: frm.doc.purchase_invoice
		},
		callback: function(r) {
			if (r.message) {
				let pi = r.message;
				
				// Set project and posting date
				frm.set_value('project', pi.project);
				frm.set_value('posting_date', pi.posting_date);
				
				// Find the specific item
				if (frm.doc.purchase_invoice_item && pi.items) {
					let item_row = pi.items.find(item => item.idx == frm.doc.purchase_invoice_item);
					if (item_row) {
						frm.set_value('item_code', item_row.item_code);
						frm.set_value('item_name', item_row.item_name);
						frm.set_value('qty', item_row.qty);
						frm.set_value('uom', item_row.uom);
						frm.set_value('rate', item_row.rate);
						frm.set_value('amount', item_row.amount);
					}
				}
			}
		}
	});
}
