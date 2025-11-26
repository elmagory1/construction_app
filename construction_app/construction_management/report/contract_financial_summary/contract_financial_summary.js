// Copyright (c) 2025, Construction App and contributors
// For license information, please see license.txt

frappe.query_reports["Contract Financial Summary"] = {
	"filters": [
		{
			"fieldname": "project",
			"label": __("Project"),
			"fieldtype": "Link",
			"options": "Project",
			"width": 100
		},
		{
			"fieldname": "customer",
			"label": __("Customer"),
			"fieldtype": "Link",
			"options": "Customer",
			"width": 100
		},
		{
			"fieldname": "from_date",
			"label": __("From Date"),
			"fieldtype": "Date",
			"width": 100
		},
		{
			"fieldname": "to_date",
			"label": __("To Date"),
			"fieldtype": "Date",
			"width": 100
		},
		{
			"fieldname": "status",
			"label": __("Status"),
			"fieldtype": "Select",
			"options": [
				"",
				{label: __("Draft"), value: "Draft"},
				{label: __("Active"), value: "Active"},
				{label: __("Suspended"), value: "Suspended"},
				{label: __("Completed"), value: "Completed"},
				{label: __("Closed"), value: "Closed"}
			],
			"width": 100
		}
	],
	
	"formatter": function(value, row, column, data, default_formatter) {
		value = default_formatter(value, row, column, data);
		
		// Color code status and translate
		if (column.fieldname == "status" && data) {
			let status_translations = {
				'Draft': __('Draft'),
				'Active': __('Active'),
				'Suspended': __('Suspended'),
				'Completed': __('Completed'),
				'Closed': __('Closed')
			};
			let status_colors = {
				'Draft': '#9e9e9e',
				'Active': '#4caf50',
				'Suspended': '#ff9800',
				'Completed': '#2196f3',
				'Closed': '#607d8b'
			};
			let translated_value = status_translations[data.status] || data.status;
			let color = status_colors[data.status] || '#000';
			value = `<span style="color: ${color}; font-weight: bold;">${translated_value}</span>`;
		}
		
		// Color code remaining amount
		if (column.fieldname == "remaining_amount" && data) {
			let remaining = data.remaining_amount || 0;
			let contract_value = data.contract_value || 0;
			let percentage = contract_value > 0 ? (remaining / contract_value) * 100 : 0;
			
			let color = '#000';
			if (percentage > 70) {
				color = '#4caf50'; // Green - most work remaining
			} else if (percentage > 30) {
				color = '#ff9800'; // Orange
			} else {
				color = '#f44336'; // Red - almost complete
			}
			value = `<span style="color: ${color}; font-weight: bold;">${value}</span>`;
		}
		
		// Color code completion percentage
		if (column.fieldname == "completion_percentage" && data) {
			let percentage = data.completion_percentage || 0;
			let color = '#000';
			
			if (percentage >= 90) {
				color = '#4caf50'; // Green
			} else if (percentage >= 50) {
				color = '#2196f3'; // Blue
			} else if (percentage >= 25) {
				color = '#ff9800'; // Orange
			} else {
				color = '#f44336'; // Red
			}
			value = `<span style="color: ${color}; font-weight: bold;">${value}</span>`;
		}
		
		// Color code billing percentage
		if (column.fieldname == "billing_percentage" && data) {
			let percentage = data.billing_percentage || 0;
			let color = '#000';
			
			if (percentage >= 90) {
				color = '#ff9800'; // Orange - high billing
			} else if (percentage >= 50) {
				color = '#2196f3'; // Blue
			} else {
				color = '#4caf50'; // Green - room to bill
			}
			value = `<span style="color: ${color}; font-weight: bold;">${value}</span>`;
		}
		
		return value;
	}
};
