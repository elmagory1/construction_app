// Copyright (c) 2025, Mohamed Almagory and contributors
// For license information, please see license.txt

frappe.ui.form.on('BOQ', {
	refresh: function(frm) {
		// Add import/export buttons
		if (frm.doc.docstatus === 0) {
			frm.add_custom_button(__('Import from Excel'), function() {
				import_from_excel(frm);
			});
			
			frm.add_custom_button(__('Copy from Project'), function() {
				copy_from_project(frm);
			});
		}
		
		// Add approve button for submitted BOQs
		if (frm.doc.docstatus === 1 && frm.doc.status === 'Submitted') {
			frm.add_custom_button(__('Approve BOQ'), function() {
				approve_boq(frm);
			}, __('Actions'));
		}
		
		// Add export button
		frm.add_custom_button(__('Export to Excel'), function() {
			export_to_excel(frm);
		});
		
		// Add view by group button
		if (frm.doc.docstatus === 1) {
			frm.add_custom_button(__('View by Item Group'), function() {
				frappe.set_route('query-report', 'BOQ by Item Group', {boq: frm.doc.name});
			}, __('Reports'));
			
			// Add button to create new IPC from BOQ
			frm.add_custom_button(__('Create Interim Certificate'), function() {
				create_ipc_from_boq(frm);
			}, __('Create'));
			
			// Add button to create Manual Cost Entry
			frm.add_custom_button(__('Manual Cost Entry'), function() {
				frappe.new_doc('BOQ Manual Cost Entry', {
					boq: frm.doc.name
				});
			}, __('Create'));
			
			// Add button to create Cost Update
			frm.add_custom_button(__('Cost Update'), function() {
				frappe.new_doc('BOQ Cost Update', {
					boq: frm.doc.name
				});
			}, __('Create'));
		}
		
		// Set status indicator color
		if (frm.doc.status) {
			frm.set_indicator_formatter('status', function(doc) {
				let indicator = 'blue';
				if (doc.status === 'Approved') indicator = 'green';
				else if (doc.status === 'Submitted') indicator = 'orange';
				else if (doc.status === 'Cancelled') indicator = 'red';
				return indicator;
			});
		}
		
		// Add dashboard indicators
		add_boq_dashboard_indicators(frm);
	},
	
	contract: function(frm) {
		// Fetch project and currency from contract
		if (frm.doc.contract) {
			frappe.db.get_doc('Construction Contract', frm.doc.contract).then(contract => {
				frm.set_value('project', contract.project);
				frm.set_value('currency', contract.currency);
			});
		}
	},
	
	boq_structure_type: function(frm) {
		// Show appropriate section based on structure type
		if (frm.doc.boq_structure_type === 'Hierarchical (Main & Sub Items)') {
			frappe.msgprint({
				title: __('Hierarchical Structure'),
				message: __('You can now add Main Items with Sub Items. Each Main Item can contain multiple Sub Items.'),
				indicator: 'blue'
			});
		}
	}
});

frappe.ui.form.on('BOQ Item', {
	item_code: function(frm, cdt, cdn) {
		// Fetch default UOM from Item when item_code is selected
		let row = locals[cdt][cdn];
		if (row.item_code) {
			frappe.db.get_value('Item', row.item_code, 'stock_uom', function(r) {
				if (r && r.stock_uom) {
					frappe.model.set_value(cdt, cdn, 'uom', r.stock_uom);
				}
			});
		}
	},
	
	quantity: function(frm, cdt, cdn) {
		calculate_item_total(frm, cdt, cdn);
	},
	
	unit_rate: function(frm, cdt, cdn) {
		calculate_item_total(frm, cdt, cdn);
	},
	
	items_remove: function(frm) {
		calculate_boq_totals(frm);
	}
});

// Main BOQ Item handlers
frappe.ui.form.on('Main BOQ Item', {
	main_items_remove: function(frm) {
		calculate_boq_totals(frm);
	}
});

// Sub BOQ Item handlers
frappe.ui.form.on('Sub BOQ Item', {
	quantity: function(frm, cdt, cdn) {
		calculate_sub_item_total(frm, cdt, cdn);
	},
	
	unit_price: function(frm, cdt, cdn) {
		calculate_sub_item_total(frm, cdt, cdn);
	},
	
	sub_items_remove: function(frm, cdt, cdn) {
		// Recalculate main item totals
		let row = locals[cdt][cdn];
		if (row.parentfield === 'sub_items') {
			calculate_main_item_totals(frm);
		}
	}
});

function calculate_item_total(frm, cdt, cdn) {
	let item = frappe.get_doc(cdt, cdn);
	item.total_value = flt(item.quantity) * flt(item.unit_rate);
	frm.refresh_field('items');
	calculate_boq_totals(frm);
}

function calculate_sub_item_total(frm, cdt, cdn) {
	let sub_item = frappe.get_doc(cdt, cdn);
	sub_item.total_price = flt(sub_item.quantity) * flt(sub_item.unit_price);
	frm.refresh_field('main_items');
	calculate_main_item_totals(frm);
}

function calculate_main_item_totals(frm) {
	// Calculate totals for each main item
	if (frm.doc.main_items) {
		frm.doc.main_items.forEach(main_item => {
			let total_qty = 0;
			let total_value = 0;
			
			if (main_item.sub_items) {
				main_item.sub_items.forEach(sub_item => {
					total_value += flt(sub_item.total_price);
					total_qty += flt(sub_item.quantity);
				});
			}
			
			main_item.total_qty = total_qty;
			main_item.total_value = total_value;
		});
		
		frm.refresh_field('main_items');
	}
	
	calculate_boq_totals(frm);
}

function calculate_boq_totals(frm) {
	let total_value = 0;
	let total_cost = 0;
	
	// Calculate based on structure type
	if (frm.doc.boq_structure_type === 'Flat (Simple Items)') {
		frm.doc.items.forEach(item => {
			total_value += flt(item.total_value);
			total_cost += flt(item.estimated_cost);
		});
	} else {
		// Hierarchical structure
		if (frm.doc.main_items) {
			frm.doc.main_items.forEach(main_item => {
				total_value += flt(main_item.total_value);
			});
		}
	}
	
	frm.set_value('total_value', total_value);
	frm.set_value('total_estimated_cost', total_cost);
	frm.set_value('estimated_profit', total_value - total_cost);
	
	if (total_value) {
		frm.set_value('profit_percentage', ((total_value - total_cost) / total_value) * 100);
	}
}

function approve_boq(frm) {
	frappe.confirm(
		__('Are you sure you want to approve this BOQ?'),
		function() {
			frappe.call({
				method: 'construction_app.construction_management.doctype.boq.boq.approve_boq',
				args: {
					boq_name: frm.doc.name
				},
				callback: function(r) {
					frm.reload_doc();
				}
			});
		}
	);
}

function import_from_excel(frm) {
	// Check if BOQ is saved
	if (frm.is_new()) {
		frappe.msgprint({
			title: __('BOQ Not Saved'),
			message: __('Please save the BOQ first before importing items.'),
			indicator: 'orange'
		});
		return;
	}
	
	// Check if BOQ is in draft status
	if (frm.doc.docstatus !== 0) {
		frappe.msgprint({
			title: __('Cannot Import'),
			message: __('BOQ must be in Draft status to import items.'),
			indicator: 'red'
		});
		return;
	}
	
	// Create dialog for file upload
	let d = new frappe.ui.Dialog({
		title: __('Import BOQ from Excel'),
		fields: [
			{
				fieldtype: 'HTML',
				fieldname: 'instructions',
				options: `
					<div class="alert alert-info">
						<strong>📊 ${__('Import Instructions')}:</strong>
						<ol style="margin-top: 10px; margin-bottom: 10px;">
							<li><strong>${__('Download the Excel template below')}</strong></li>
							<li>${__('Open the Excel file')}</li>
							<li><span class="text-danger" style="font-weight: bold;">⚠️ ${__('DELETE all sample rows')} (${__('rows')} 2-6)</span></li>
							<li>${__('Add your actual BOQ items')}</li>
							<li>${__('Save the file')}</li>
							<li>${__('Upload and import the file')}</li>
						</ol>
						<div class="alert alert-warning" style="margin-top: 10px; padding: 8px;">
							<strong>⚠️ ${__('Important')}:</strong> ${__('Do not import the template file with sample data!')}
						</div>
					</div>
				`
			},
			{
				fieldtype: 'HTML',
				fieldname: 'download_template',
				options: `
					<div style="margin-bottom: 15px; padding: 10px; background-color: #f0f4f7; border-radius: 5px;">
						<button class="btn btn-sm btn-success" onclick="download_boq_template()" style="width: 100%;">
							<i class="fa fa-file-excel-o"></i> ${__('Download Excel Template')} (.xlsx)
						</button>
						<small class="text-muted" style="display: block; margin-top: 5px; text-align: center;">
							${__('Download a sample Excel file with instructions')}
						</small>
					</div>
				`
			},
			{
				label: __('Excel File (.xlsx)'),
				fieldname: 'excel_file',
				fieldtype: 'Attach',
				reqd: 1,
				description: __('Select the filled Excel template file to import')
			}
		],
		primary_action_label: __('Import'),
		primary_action(values) {
			if (!values.excel_file) {
				frappe.msgprint(__('Please select an Excel file'));
				return;
			}
			
			frappe.call({
				method: 'construction_app.construction_management.doctype.boq.boq.import_boq_from_excel',
				args: {
					boq_name: frm.doc.name,
					file_url: values.excel_file
				},
				callback: function(r) {
					if (r.message && r.message.success) {
						frappe.show_alert({
							message: __('Successfully imported {0} items', [r.message.items_count]),
							indicator: 'green'
						});
						frm.reload_doc();
						d.hide();
					}
				},
				error: function(r) {
					frappe.msgprint({
						title: __('Import Failed'),
						message: __('Error importing Excel file. Please check the file format.'),
						indicator: 'red'
					});
				}
			});
		}
	});
	
	d.show();
}

// Global function for template download
window.download_boq_template = function() {
	// Call server method to generate Excel template
	window.open(
		frappe.urllib.get_full_url(
			'/api/method/construction_app.construction_management.doctype.boq.boq.download_boq_template'
		),
		'_blank'
	);
}

function copy_from_project(frm) {
	frappe.msgprint(__('Copy from project functionality will be available in next update'));
	// TODO: Implement copy functionality
}

function export_to_excel(frm) {
	// Export BOQ items to Excel
	let data = [];
	
	// Add headers
	data.push(['Seq', 'Item Code', 'Description', 'UOM', 'Quantity', 'Unit Rate', 'Total Value', 'Estimated Cost']);
	
	// Add items
	frm.doc.items.forEach(item => {
		data.push([
			item.sequence_no,
			item.item_code,
			item.description,
			item.uom,
			item.quantity,
			item.unit_rate,
			item.total_value,
			item.estimated_cost
		]);
	});
	
	// Convert to CSV
	let csv = data.map(row => row.join(',')).join('\\n');
	
	// Download
	let blob = new Blob([csv], { type: 'text/csv' });
	let url = window.URL.createObjectURL(blob);
	let a = document.createElement('a');
	a.href = url;
	a.download = `BOQ_${frm.doc.name}.csv`;
	a.click();
}

function add_boq_dashboard_indicators(frm) {
	// Clear existing indicators
	frm.dashboard.clear_headline();
	
	if (frm.doc.docstatus === 1) {
		// Total Value
		frm.dashboard.add_indicator(__('Total Value: {0}', 
			[format_currency(frm.doc.total_value, frm.doc.currency)]), 'blue');
		
		// Execution Status
		if (frm.doc.execution_percentage) {
			let color = 'orange';
			if (frm.doc.execution_percentage >= 75) color = 'green';
			else if (frm.doc.execution_percentage < 25) color = 'red';
			
			frm.dashboard.add_indicator(__('Execution: {0}%', 
				[frm.doc.execution_percentage.toFixed(2)]), color);
		}
		
		// Executed Value
		if (frm.doc.total_executed_value) {
			frm.dashboard.add_indicator(__('Executed: {0}', 
				[format_currency(frm.doc.total_executed_value, frm.doc.currency)]), 'green');
		}
		
		// Remaining Value
		if (frm.doc.total_remaining_value) {
			frm.dashboard.add_indicator(__('Remaining: {0}', 
				[format_currency(frm.doc.total_remaining_value, frm.doc.currency)]), 'orange');
		}
		
		// Get IPC count
		frappe.call({
			method: 'frappe.client.get_count',
			args: {
				doctype: 'Interim Certificate',
				filters: {
					boq: frm.doc.name,
					docstatus: 1
				}
			},
			callback: function(r) {
				if (r.message) {
					frm.dashboard.add_indicator(__('Approved IPCs: {0}', [r.message]), 'blue');
				}
			}
		});
	}
}

// Create new Interim Certificate from BOQ
function create_ipc_from_boq(frm) {
	frappe.model.with_doctype('Interim Certificate', function() {
		let ipc = frappe.model.get_new_doc('Interim Certificate');
		
		// Copy data from BOQ
		ipc.boq = frm.doc.name;
		ipc.contract = frm.doc.contract;
		ipc.project = frm.doc.project;
		ipc.currency = frm.doc.currency;
		ipc.ipc_date = frappe.datetime.get_today();
		
		frappe.set_route('Form', 'Interim Certificate', ipc.name);
		
		frappe.show_alert({
			message: __('Interim Certificate created from BOQ {0}', [frm.doc.name]),
			indicator: 'green'
		}, 5);
	});
}
