# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data

def get_columns():
	"""Return report columns"""
	return [
		{
			"fieldname": "contract",
			"label": _("Contract"),
			"fieldtype": "Link",
			"options": "Construction Contract",
			"width": 150
		},
		{
			"fieldname": "contract_name",
			"label": _("Contract Name"),
			"fieldtype": "Data",
			"width": 200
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
			"fieldname": "contract_value",
			"label": _("Contract Value"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "approved_ipcs_value",
			"label": _("Approved IPCs"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "pending_ipcs_value",
			"label": _("Pending IPCs"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "total_claimed",
			"label": _("Total Claimed"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "remaining_value",
			"label": _("Remaining Value"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "completion_percentage",
			"label": _("Completion %"),
			"fieldtype": "Percent",
			"width": 100
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Data",
			"width": 100
		}
	]

def get_data(filters):
	"""Get contract summary data"""
	conditions = get_conditions(filters)
	
	# Get all contracts
	contracts = frappe.db.sql(f"""
		SELECT 
			name as contract,
			contract_name,
			project,
			customer,
			contract_value,
			status
		FROM `tabConstruction Contract`
		WHERE docstatus < 2
		{conditions}
		ORDER BY creation DESC
	""", filters, as_dict=1)
	
	data = []
	for contract in contracts:
		# Get approved IPCs value
		approved_ipcs = frappe.db.sql("""
			SELECT COALESCE(SUM(gross_amount), 0) as total
			FROM `tabInterim Certificate`
			WHERE contract = %s
				AND docstatus = 1
		""", (contract.contract,), as_dict=1)
		
		# Get pending IPCs value
		pending_ipcs = frappe.db.sql("""
			SELECT COALESCE(SUM(gross_amount), 0) as total
			FROM `tabInterim Certificate`
			WHERE contract = %s
				AND docstatus = 0
				AND status != 'Cancelled'
		""", (contract.contract,), as_dict=1)
		
		approved_value = approved_ipcs[0].total if approved_ipcs else 0
		pending_value = pending_ipcs[0].total if pending_ipcs else 0
		total_claimed = approved_value + pending_value
		remaining_value = flt(contract.contract_value) - approved_value
		
		completion_percentage = 0
		if contract.contract_value > 0:
			completion_percentage = (approved_value / contract.contract_value) * 100
		
		data.append({
			"contract": contract.contract,
			"contract_name": contract.contract_name,
			"project": contract.project,
			"customer": contract.customer,
			"contract_value": contract.contract_value,
			"approved_ipcs_value": approved_value,
			"pending_ipcs_value": pending_value,
			"total_claimed": total_claimed,
			"remaining_value": remaining_value,
			"completion_percentage": completion_percentage,
			"status": contract.status
		})
	
	return data

def get_conditions(filters):
	"""Build filter conditions"""
	conditions = ""
	
	if filters.get("contract"):
		conditions += " AND name = %(contract)s"
	
	if filters.get("project"):
		conditions += " AND project = %(project)s"
	
	if filters.get("customer"):
		conditions += " AND customer = %(customer)s"
	
	if filters.get("status"):
		conditions += " AND status = %(status)s"
	
	return conditions
