// Copyright (c) 2025, Mohamed Almagory and contributors
// For license information, please see license.txt

frappe.ui.form.on('Measurement Book Entry', {
	refresh: function(frm) {
		// Add approval buttons
		if (frm.doc.docstatus === 1 && frm.doc.status === 'Submitted') {
			frm.add_custom_button(__('Approve'), function() {
				approve_measurement(frm);
			}, __('Actions'));
			
			frm.add_custom_button(__('Reject'), function() {
				reject_measurement(frm);
			}, __('Actions'));
		}
		
		// Add button to load BOQ items
		if (frm.doc.docstatus === 0 && frm.doc.boq) {
			frm.add_custom_button(__('Get BOQ Items'), function() {
				get_boq_items(frm);
			});
		}
	},
	
	contract: function(frm) {
		// Fetch project from contract
		if (frm.doc.contract) {
			frappe.db.get_value('Construction Contract', frm.doc.contract, 'project', (r) => {
				if (r && r.project) {
					frm.set_value('project', r.project);
				}
			});
		}
	}
});

frappe.ui.form.on('MB Item', {
	measured_qty: function(frm, cdt, cdn) {
		// Refresh field to show cumulative quantity
		frm.refresh_field('items');
	}
});

function get_boq_items(frm) {
	frappe.call({
		method: 'construction_app.construction_management.doctype.measurement_book_entry.measurement_book_entry.get_boq_items',
		args: {
			boq: frm.doc.boq
		},
		callback: function(r) {
			if (r.message) {
				let d = new frappe.ui.Dialog({
					title: __('Select BOQ Items'),
					fields: [
						{
							fieldname: 'items',
							fieldtype: 'HTML'
						}
					],
					primary_action_label: __('Add Selected'),
					primary_action: function() {
						let selected_items = [];
						d.$wrapper.find('input[type="checkbox"]:checked').each(function() {
							let item_code = $(this).data('item-code');
							selected_items.push(item_code);
						});
						
						selected_items.forEach(item_code => {
							let item_data = r.message.find(i => i.item_code === item_code);
							if (item_data) {
								let row = frm.add_child('items');
								row.boq_item = item_data.item_code;
								row.boq_item_code = item_data.item_code;
								row.description = item_data.description;
								row.uom = item_data.uom;
							}
						});
						
						frm.refresh_field('items');
						d.hide();
					}
				});
				
				// Build HTML table
				let html = '<table class="table table-bordered"><thead><tr>';
				html += '<th><input type="checkbox" id="select-all"></th>';
				html += '<th>Item Code</th><th>Description</th><th>UOM</th><th>Contract Qty</th></tr></thead><tbody>';
				
				r.message.forEach(item => {
					html += `<tr>
						<td><input type="checkbox" data-item-code="${item.item_code}"></td>
						<td>${item.item_code}</td>
						<td>${item.description || ''}</td>
						<td>${item.uom}</td>
						<td>${item.contract_qty}</td>
					</tr>`;
				});
				
				html += '</tbody></table>';
				
				d.fields_dict.items.$wrapper.html(html);
				
				// Select all functionality
				d.$wrapper.find('#select-all').on('click', function() {
					d.$wrapper.find('input[type="checkbox"]').prop('checked', $(this).prop('checked'));
				});
				
				d.show();
			}
		}
	});
}

function approve_measurement(frm) {
	frappe.confirm(
		__('Are you sure you want to approve this measurement?'),
		function() {
			frappe.call({
				method: 'construction_app.construction_management.doctype.measurement_book_entry.measurement_book_entry.approve_measurement',
				args: {
					mb_name: frm.doc.name
				},
				callback: function(r) {
					if (r.message) {
						frm.reload_doc();
					}
				}
			});
		}
	);
}

function reject_measurement(frm) {
	frappe.prompt([
		{
			fieldname: 'reason',
			label: __('Rejection Reason'),
			fieldtype: 'Text',
			reqd: 1
		}
	], function(values) {
		frappe.call({
			method: 'construction_app.construction_management.doctype.measurement_book_entry.measurement_book_entry.reject_measurement',
			args: {
				mb_name: frm.doc.name,
				reason: values.reason
			},
			callback: function(r) {
				if (r.message) {
					frm.reload_doc();
				}
			}
		});
	}, __('Reject Measurement'), __('Submit'));
}
