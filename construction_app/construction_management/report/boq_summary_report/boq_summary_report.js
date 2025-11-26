// Copyright (c) 2025, Construction App and contributors
// For license information, please see license.txt

frappe.query_reports["BOQ Summary Report"] = {
	"filters": [
		{
			"fieldname": "contract",
			"label": __("Contract"),
			"fieldtype": "Link",
			"options": "Construction Contract",
			"width": 100
		},
		{
			"fieldname": "project",
			"label": __("Project"),
			"fieldtype": "Link",
			"options": "Project",
			"width": 100
		},
		{
			"fieldname": "from_date",
			"label": __("From Date"),
			"fieldtype": "Date",
			"default": frappe.datetime.add_months(frappe.datetime.get_today(), -3),
			"width": 100
		},
		{
			"fieldname": "to_date",
			"label": __("To Date"),
			"fieldtype": "Date",
			"default": frappe.datetime.get_today(),
			"width": 100
		},
		{
			"fieldname": "status",
			"label": __("Status"),
			"fieldtype": "Select",
			"options": [
				"",
				{label: __("Draft"), value: "Draft"},
				{label: __("Submitted"), value: "Submitted"},
				{label: __("Approved"), value: "Approved"},
				{label: __("Cancelled"), value: "Cancelled"}
			],
			"width": 100
		}
	],
	
	"formatter": function(value, row, column, data, default_formatter) {
		value = default_formatter(value, row, column, data);
		
		// Color code variance
		if (column.fieldname == "variance" && data) {
			let variance = data.variance || 0;
			if (variance > 0) {
				value = `<span style="color: #f44336; font-weight: bold;">${value}</span>`;
			} else if (variance < 0) {
				value = `<span style="color: #4caf50; font-weight: bold;">${value}</span>`;
			}
		}
		
		// Color code variance percent
		if (column.fieldname == "variance_percent" && data) {
			let variance_pct = data.variance_percent || 0;
			if (variance_pct > 10) {
				value = `<span style="color: #f44336; font-weight: bold;">${value}</span>`;
			} else if (variance_pct < -10) {
				value = `<span style="color: #4caf50; font-weight: bold;">${value}</span>`;
			}
		}
		
		// Color code status and translate
		if (column.fieldname == "status" && data) {
			let status_translations = {
				'Draft': __('Draft'),
				'Submitted': __('Submitted'),
				'Approved': __('Approved'),
				'Cancelled': __('Cancelled')
			};
			let status_colors = {
				'Draft': '#9e9e9e',
				'Submitted': '#ff9800',
				'Approved': '#4caf50',
				'Cancelled': '#f44336'
			};
			let translated_value = status_translations[data.status] || data.status;
			let color = status_colors[data.status] || '#000';
			value = `<span style="color: ${color}; font-weight: bold;">${translated_value}</span>`;
		}
		
		return value;
	}
};
