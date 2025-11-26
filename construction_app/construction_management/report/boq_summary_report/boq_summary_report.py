# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	chart = get_chart_data(data, filters)
	
	return columns, data, None, chart

def get_columns():
	"""Define report columns"""
	return [
		{
			"fieldname": "boq_number",
			"label": _("BOQ Number"),
			"fieldtype": "Link",
			"options": "BOQ",
			"width": 150
		},
		{
			"fieldname": "contract",
			"label": _("Contract"),
			"fieldtype": "Link",
			"options": "Construction Contract",
			"width": 180
		},
		{
			"fieldname": "project",
			"label": _("Project"),
			"fieldtype": "Link",
			"options": "Project",
			"width": 150
		},
		{
			"fieldname": "boq_date",
			"label": _("BOQ Date"),
			"fieldtype": "Date",
			"width": 100
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "total_items",
			"label": _("Total Items"),
			"fieldtype": "Int",
			"width": 100
		},
		{
			"fieldname": "total_quantity",
			"label": _("Total Quantity"),
			"fieldtype": "Float",
			"width": 120,
			"precision": 2
		},
		{
			"fieldname": "estimated_total",
			"label": _("Estimated Total"),
			"fieldtype": "Currency",
			"width": 150
		},
		{
			"fieldname": "total_value",
			"label": _("BOQ Total"),
			"fieldtype": "Currency",
			"width": 150
		},
		{
			"fieldname": "variance",
			"label": _("Variance"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "variance_percent",
			"label": _("Variance %"),
			"fieldtype": "Percent",
			"width": 100
		}
	]

def get_data(filters):
	"""Get report data"""
	conditions = get_conditions(filters)
	
	data = frappe.db.sql(f"""
		SELECT
			boq.name as boq_number,
			boq.contract,
			boq.project,
			boq.boq_date,
			boq.status,
			COUNT(item.name) as total_items,
			SUM(item.quantity) as total_quantity,
			SUM(item.estimated_cost * item.quantity) as estimated_total,
			boq.total_value,
			(boq.total_value - SUM(item.estimated_cost * item.quantity)) as variance,
			CASE 
				WHEN SUM(item.estimated_cost * item.quantity) > 0 
				THEN ((boq.total_value - SUM(item.estimated_cost * item.quantity)) / SUM(item.estimated_cost * item.quantity)) * 100
				ELSE 0
			END as variance_percent
		FROM
			`tabBOQ` boq
		LEFT JOIN
			`tabBOQ Item` item ON item.parent = boq.name
		WHERE
			boq.docstatus < 2
			{conditions}
		GROUP BY
			boq.name
		ORDER BY
			boq.boq_date DESC
	""", filters, as_dict=1)
	
	return data

def get_conditions(filters):
	"""Build filter conditions"""
	conditions = []
	
	if filters.get("contract"):
		conditions.append("AND boq.contract = %(contract)s")
	
	if filters.get("project"):
		conditions.append("AND boq.project = %(project)s")
	
	if filters.get("from_date"):
		conditions.append("AND boq.boq_date >= %(from_date)s")
	
	if filters.get("to_date"):
		conditions.append("AND boq.boq_date <= %(to_date)s")
	
	if filters.get("status"):
		conditions.append("AND boq.status = %(status)s")
	
	return " ".join(conditions)

def get_chart_data(data, filters):
	"""Generate chart data"""
	if not data:
		return None
	
	labels = []
	estimated_values = []
	actual_values = []
	variance_values = []
	
	for row in data[:10]:  # Limit to 10 BOQs for readability
		labels.append(row.get('boq_number') or '')
		estimated_values.append(float(row.get('estimated_total') or 0))
		actual_values.append(float(row.get('total_value') or 0))
		variance_values.append(float(row.get('variance') or 0))
	
	# Chart 1: Estimated vs Actual
	chart = {
		"data": {
			"labels": labels,
			"datasets": [
				{
					"name": _("Estimated Total"),
					"values": estimated_values
				},
				{
					"name": _("BOQ Total"),
					"values": actual_values
				}
			]
		},
		"type": "bar",
		"colors": ["#4CAF50", "#2196F3"],
		"height": 300,
		"axisOptions": {
			"xAxisMode": "tick",
			"xIsSeries": 1
		},
		"barOptions": {
			"spaceRatio": 0.3
		}
	}
	
	return chart
