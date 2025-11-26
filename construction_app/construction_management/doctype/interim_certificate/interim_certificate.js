// Copyright (c) 2025, Construction App and contributors
// For license information, please see license.txt

frappe.ui.form.on('Interim Certificate', {
	refresh: function(frm) {
		// Add custom buttons
		if (frm.doc.docstatus === 0 && frm.doc.boq) {
			frm.add_custom_button(__('Get BOQ Items'), function() {
				frm.call('get_boq_items').then(() => {
					frm.refresh_field('items');
					frappe.show_alert({
						message: __('BOQ Items loaded successfully'),
						indicator: 'green'
					});
				});
			});
		}
		
		// Add Create Sales Invoice button
		if (frm.doc.docstatus === 1 && !frm.doc.sales_invoice) {
			frm.add_custom_button(__('Create Sales Invoice'), function() {
				frappe.confirm(
					__('Are you sure you want to create a Sales Invoice?'),
					function() {
						frm.call('create_sales_invoice').then(r => {
							if (r.message) {
								frappe.show_alert({
									message: __('Sales Invoice created: {0}', [r.message]),
									indicator: 'green'
								});
								frm.reload_doc();
							}
						});
					}
				);
			});
		}
		
		// Show Sales Invoice link
		if (frm.doc.sales_invoice) {
			frm.add_custom_button(__('View Sales Invoice'), function() {
				frappe.set_route('Form', 'Sales Invoice', frm.doc.sales_invoice);
			});
		}
		
		// Add color indicators
		if (frm.doc.status === 'Approved') {
			frm.dashboard.set_headline_alert(__('This IPC is approved'), 'green');
		} else if (frm.doc.status === 'Rejected') {
			frm.dashboard.set_headline_alert(__('This IPC is rejected'), 'red');
		} else if (frm.doc.status === 'Under Review') {
			frm.dashboard.set_headline_alert(__('This IPC is under review'), 'orange');
		}
		
		// Add dashboard indicators
		add_ipc_dashboard_indicators(frm);
	},
	
	contract: function(frm) {
		if (frm.doc.contract) {
			// Fetch contract details
			frappe.call({
				method: 'frappe.client.get',
				args: {
					doctype: 'Construction Contract',
					name: frm.doc.contract
				},
				callback: function(r) {
					if (r.message) {
						frm.set_value('project', r.message.project);
						frm.set_value('currency', r.message.currency);
						frm.set_value('contract_value', r.message.contract_value);
						frm.set_value('retention_percent', r.message.retention_percent || 5);
					}
				}
			});
			
			// Get BOQs for this contract
			frappe.call({
				method: 'frappe.client.get_list',
				args: {
					doctype: 'BOQ',
					filters: {
						contract: frm.doc.contract,
						docstatus: 1
					},
					fields: ['name', 'boq_name']
				},
				callback: function(r) {
					if (r.message && r.message.length > 0) {
						// Set first BOQ as default
						if (!frm.doc.boq) {
							frm.set_value('boq', r.message[0].name);
						}
					}
				}
			});
		}
	},
	
	boq: function(frm) {
		if (frm.doc.boq && frm.doc.docstatus === 0) {
			frappe.msgprint({
				title: __('Load BOQ Items'),
				message: __('Click "Get BOQ Items" button to load items from the selected BOQ'),
				indicator: 'blue'
			});
		}
	},
	
	retention_percent: function(frm) {
		calculate_amounts(frm);
	},
	
	mobilization_recovery: function(frm) {
		calculate_amounts(frm);
	},
	
	tax_amount: function(frm) {
		calculate_amounts(frm);
	},
	
	other_deductions: function(frm) {
		calculate_amounts(frm);
	}
});

frappe.ui.form.on('IPC Item', {
	qty_this_ipc: function(frm, cdt, cdn) {
		let row = locals[cdt][cdn];
		
		// Calculate cumulative and remaining
		row.cumulative_qty = flt(row.previous_qty) + flt(row.qty_this_ipc);
		row.remaining_qty = flt(row.boq_qty) - row.cumulative_qty;
		
		// Calculate value
		row.value_this_ipc = flt(row.qty_this_ipc) * flt(row.unit_rate);
		
		// Validate not exceeding BOQ quantity
		if (row.cumulative_qty > row.boq_qty) {
			frappe.msgprint({
				title: __('Warning'),
				message: __('Cumulative quantity ({0}) exceeds contract quantity ({1}) for item {2}', 
					[row.cumulative_qty, row.boq_qty, row.item_code]),
				indicator: 'red'
			});
		}
		
		frm.refresh_field('items');
		calculate_amounts(frm);
	}
});

function calculate_amounts(frm) {
	let gross_amount = 0;
	
	// Calculate gross amount from items (skip group header rows)
	frm.doc.items.forEach(function(item) {
		// Skip group header rows (rows without boq_item)
		if (!item.boq_item) {
			return;
		}
		gross_amount += flt(item.value_this_ipc);
	});
	
	frm.set_value('gross_amount', gross_amount);
	frm.set_value('current_amount', gross_amount);
	
	// Calculate deductions
	let retention_amount = (gross_amount * flt(frm.doc.retention_percent)) / 100;
	frm.set_value('retention_amount', retention_amount);
	
	let total_deductions = retention_amount + 
		flt(frm.doc.mobilization_recovery) + 
		flt(frm.doc.tax_amount) + 
		flt(frm.doc.other_deductions);
	
	frm.set_value('total_deductions', total_deductions);
	
	// Calculate net payable
	let net_payable = gross_amount - total_deductions;
	frm.set_value('net_payable', net_payable);
	
	// Calculate completion percentage
	if (frm.doc.contract_value > 0) {
		let cumulative = flt(frm.doc.previous_approved_amount) + gross_amount;
		frm.set_value('cumulative_amount', cumulative);
		frm.set_value('remaining_value', frm.doc.contract_value - cumulative);
		frm.set_value('completion_percentage', (cumulative / frm.doc.contract_value) * 100);
	}
}

function add_ipc_dashboard_indicators(frm) {
	if (!frm.doc.docstatus) return;
	
	// Gross Amount
	if (frm.doc.gross_amount) {
		frm.dashboard.add_indicator(__('Gross Amount: {0}', 
			[format_currency(frm.doc.gross_amount, frm.doc.currency)]), 'blue');
	}
	
	// Net Payable
	if (frm.doc.net_payable) {
		frm.dashboard.add_indicator(__('Net Payable: {0}', 
			[format_currency(frm.doc.net_payable, frm.doc.currency)]), 'green');
	}
	
	// Deductions
	if (frm.doc.total_deductions) {
		frm.dashboard.add_indicator(__('Deductions: {0}', 
			[format_currency(frm.doc.total_deductions, frm.doc.currency)]), 'red');
	}
	
	// Completion Percentage
	if (frm.doc.completion_percentage) {
		let color = 'orange';
		if (frm.doc.completion_percentage >= 75) color = 'green';
		else if (frm.doc.completion_percentage < 25) color = 'red';
		
		frm.dashboard.add_indicator(__('Contract Completion: {0}%', 
			[frm.doc.completion_percentage.toFixed(2)]), color);
	}
	
	// Cumulative Amount
	if (frm.doc.cumulative_amount) {
		frm.dashboard.add_indicator(__('Cumulative: {0}', 
			[format_currency(frm.doc.cumulative_amount, frm.doc.currency)]), 'blue');
	}
}
