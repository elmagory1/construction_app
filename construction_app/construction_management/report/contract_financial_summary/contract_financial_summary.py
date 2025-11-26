# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	chart = get_chart_data(data, filters)
	summary = get_report_summary(data)
	
	return columns, data, None, chart, summary

def get_columns():
	"""Define report columns"""
	return [
		{
			"fieldname": "contract_number",
			"label": _("Contract Number"),
			"fieldtype": "Link",
			"options": "Construction Contract",
			"width": 150
		},
		{
			"fieldname": "project",
			"label": _("Project"),
			"fieldtype": "Link",
			"options": "Project",
			"width": 150
		},
		{
			"fieldname": "customer",
			"label": _("Customer"),
			"fieldtype": "Link",
			"options": "Customer",
			"width": 150
		},
		{
			"fieldname": "start_date",
			"label": _("Start Date"),
			"fieldtype": "Date",
			"width": 100
		},
		{
			"fieldname": "end_date",
			"label": _("End Date"),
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
			"fieldname": "contract_value",
			"label": _("Contract Value"),
			"fieldtype": "Currency",
			"width": 150
		},
		{
			"fieldname": "billed_amount",
			"label": _("Billed Amount"),
			"fieldtype": "Currency",
			"width": 150
		},
		{
			"fieldname": "paid_amount",
			"label": _("Paid Amount"),
			"fieldtype": "Currency",
			"width": 150
		},
		{
			"fieldname": "retention_amount",
			"label": _("Retention"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "remaining_amount",
			"label": _("Remaining Amount"),
			"fieldtype": "Currency",
			"width": 150
		},
		{
			"fieldname": "completion_percentage",
			"label": _("Completion %"),
			"fieldtype": "Percent",
			"width": 100
		},
		{
			"fieldname": "billing_percentage",
			"label": _("Billing %"),
			"fieldtype": "Percent",
			"width": 100
		}
	]

def get_data(filters):
	"""Get report data"""
	conditions = get_conditions(filters)
	
	data = frappe.db.sql(f"""
		SELECT
			c.name as contract_number,
			c.project,
			c.customer,
			c.start_date,
			c.end_date,
			c.status,
			c.contract_value,
			COALESCE((
				SELECT SUM(ipc.gross_amount)
				FROM `tabInterim Certificate` ipc
				WHERE ipc.contract = c.name
				AND ipc.docstatus = 1
			), 0) as billed_amount,
			COALESCE((
				SELECT SUM(ipc.net_payable)
				FROM `tabInterim Certificate` ipc
				WHERE ipc.contract = c.name
				AND ipc.docstatus = 1
				AND ipc.status = 'Approved'
			), 0) as paid_amount,
			c.retention_percent * c.contract_value / 100 as retention_amount,
			c.contract_value - COALESCE((
				SELECT SUM(ipc.gross_amount)
				FROM `tabInterim Certificate` ipc
				WHERE ipc.contract = c.name
				AND ipc.docstatus = 1
			), 0) as remaining_amount
		FROM
			`tabConstruction Contract` c
		WHERE
			c.docstatus < 2
			{conditions}
		ORDER BY
			c.start_date DESC
	""", filters, as_dict=1)
	
	# Calculate percentages
	for row in data:
		contract_value = flt(row.contract_value)
		if contract_value > 0:
			row['billing_percentage'] = (flt(row.billed_amount) / contract_value) * 100
			row['completion_percentage'] = (flt(row.paid_amount) / contract_value) * 100
		else:
			row['billing_percentage'] = 0
			row['completion_percentage'] = 0
	
	return data

def get_conditions(filters):
	"""Build filter conditions"""
	conditions = []
	
	if filters.get("project"):
		conditions.append("AND c.project = %(project)s")
	
	if filters.get("customer"):
		conditions.append("AND c.customer = %(customer)s")
	
	if filters.get("from_date"):
		conditions.append("AND c.start_date >= %(from_date)s")
	
	if filters.get("to_date"):
		conditions.append("AND c.end_date <= %(to_date)s")
	
	if filters.get("status"):
		conditions.append("AND c.status = %(status)s")
	
	return " ".join(conditions)

def get_chart_data(data, filters):
	"""Generate chart data - Pie chart for contract distribution"""
	if not data:
		return None
	
	# If single contract is selected, show its breakdown
	if filters.get("contract_number") or len(data) == 1:
		row = data[0] if len(data) == 1 else data[0]
		
		labels = [_("Billed"), _("Retention"), _("Remaining")]
		values = [
			float(row.get('billed_amount') or 0),
			float(row.get('retention_amount') or 0),
			float(row.get('remaining_amount') or 0)
		]
		
		chart = {
			"data": {
				"labels": labels,
				"datasets": [
					{
						"name": _("Contract Breakdown"),
						"values": values
					}
				]
			},
			"type": "pie",
			"colors": ["#2196F3", "#ff9800", "#4CAF50"],
			"height": 300
		}
	else:
		# Multiple contracts - show comparison
		labels = []
		contract_values = []
		billed_amounts = []
		
		for row in data[:10]:  # Limit to 10 contracts
			labels.append(row.get('contract_number') or '')
			contract_values.append(float(row.get('contract_value') or 0))
			billed_amounts.append(float(row.get('billed_amount') or 0))
		
		chart = {
			"data": {
				"labels": labels,
				"datasets": [
					{
						"name": _("Contract Value"),
						"values": contract_values
					},
					{
						"name": _("Billed Amount"),
						"values": billed_amounts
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

def get_report_summary(data):
	"""Generate report summary"""
	if not data:
		return []
	
	total_contract_value = sum([flt(row.get('contract_value', 0)) for row in data])
	total_billed = sum([flt(row.get('billed_amount', 0)) for row in data])
	total_paid = sum([flt(row.get('paid_amount', 0)) for row in data])
	total_remaining = sum([flt(row.get('remaining_amount', 0)) for row in data])
	
	avg_completion = 0
	if len(data) > 0:
		avg_completion = sum([flt(row.get('completion_percentage', 0)) for row in data]) / len(data)
	
	return [
		{
			"value": total_contract_value,
			"label": _("Total Contract Value"),
			"datatype": "Currency",
			"indicator": "Blue"
		},
		{
			"value": total_billed,
			"label": _("Total Billed Amount"),
			"datatype": "Currency",
			"indicator": "Orange"
		},
		{
			"value": total_paid,
			"label": _("Total Paid Amount"),
			"datatype": "Currency",
			"indicator": "Green"
		},
		{
			"value": total_remaining,
			"label": _("Total Remaining"),
			"datatype": "Currency",
			"indicator": "Red"
		},
		{
			"value": avg_completion,
			"label": _("Avg Completion %"),
			"datatype": "Percent",
			"indicator": "Gray"
		}
	]
