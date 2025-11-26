// Copyright (c) 2025, Construction App and contributors
// For license information, please see license.txt

frappe.query_reports["BOQ by Item Group"] = {
	"filters": [
		{
			"fieldname": "project",
			"label": __("Project"),
			"fieldtype": "Link",
			"options": "Project"
		},
		{
			"fieldname": "contract",
			"label": __("Contract"),
			"fieldtype": "Link",
			"options": "Construction Contract",
			"get_query": function() {
				let project = frappe.query_report.get_filter_value('project');
				if (project) {
					return {
						filters: {
							'project': project
						}
					};
				}
			}
		},
		{
			"fieldname": "boq",
			"label": __("BOQ"),
			"fieldtype": "Link",
			"options": "BOQ",
			"reqd": 1,
			"get_query": function() {
				let contract = frappe.query_report.get_filter_value('contract');
				let project = frappe.query_report.get_filter_value('project');
				
				let filters = {};
				if (contract) {
					filters['contract'] = contract;
				}
				if (project) {
					filters['project'] = project;
				}
				
				return {
					filters: filters
				};
			}
		}
	]
};
