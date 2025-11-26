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
			"fieldname": "main_item_code",
			"label": _("Main Item Code"),
			"fieldtype": "Data",
			"width": 120
		},
		{
			"fieldname": "main_item_name",
			"label": _("Main Item Name"),
			"fieldtype": "Data",
			"width": 200
		},
		{
			"fieldname": "sub_item_code",
			"label": _("Sub Item Code"),
			"fieldtype": "Data",
			"width": 120
		},
		{
			"fieldname": "description",
			"label": _("Description"),
			"fieldtype": "Data",
			"width": 250
		},
		{
			"fieldname": "unit",
			"label": _("Unit"),
			"fieldtype": "Link",
			"options": "UOM",
			"width": 80
		},
		{
			"fieldname": "contract_qty",
			"label": _("Contract Qty"),
			"fieldtype": "Float",
			"width": 110
		},
		{
			"fieldname": "unit_price",
			"label": _("Unit Price"),
			"fieldtype": "Currency",
			"width": 110
		},
		{
			"fieldname": "contract_value",
			"label": _("Contract Value"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "executed_qty",
			"label": _("Executed Qty"),
			"fieldtype": "Float",
			"width": 110
		},
		{
			"fieldname": "executed_value",
			"label": _("Executed Value"),
			"fieldtype": "Currency",
			"width": 130
		},
		{
			"fieldname": "remaining_qty",
			"label": _("Remaining Qty"),
			"fieldtype": "Float",
			"width": 110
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
		}
	]

def get_data(filters):
	"""Get BOQ execution status data"""
	if not filters.get("boq"):
		frappe.throw(_("Please select a BOQ"))
	
	boq = frappe.get_doc("BOQ", filters.get("boq"))
	
	if boq.boq_structure_type != "Hierarchical (Main & Sub Items)":
		frappe.throw(_("This report is only for Hierarchical BOQ structure"))
	
	data = []
	
	for main_item in boq.main_items:
		# Add main item header row
		main_total_contract_value = 0
		main_total_executed_value = 0
		
		for sub_item in main_item.sub_items:
			# Get executed quantity for this sub item
			executed_data = frappe.db.sql("""
				SELECT 
					COALESCE(SUM(ipc_item.qty_this_ipc), 0) as executed_qty,
					COALESCE(SUM(ipc_item.value_this_ipc), 0) as executed_value
				FROM `tabIPC Item` ipc_item
				INNER JOIN `tabInterim Certificate` ipc 
					ON ipc.name = ipc_item.parent
				WHERE ipc_item.sub_boq_item = %s
					AND ipc.boq = %s
					AND ipc.docstatus = 1
			""", (sub_item.name, boq.name), as_dict=1)
			
			executed_qty = executed_data[0].executed_qty if executed_data else 0
			executed_value = executed_data[0].executed_value if executed_data else 0
			
			contract_value = flt(sub_item.quantity) * flt(sub_item.unit_price)
			remaining_qty = flt(sub_item.quantity) - executed_qty
			remaining_value = contract_value - executed_value
			
			completion_percentage = 0
			if contract_value > 0:
				completion_percentage = (executed_value / contract_value) * 100
			
			main_total_contract_value += contract_value
			main_total_executed_value += executed_value
			
			data.append({
				"main_item_code": main_item.item_code,
				"main_item_name": main_item.item_name,
				"sub_item_code": sub_item.item_code,
				"description": sub_item.description,
				"unit": sub_item.unit,
				"contract_qty": sub_item.quantity,
				"unit_price": sub_item.unit_price,
				"contract_value": contract_value,
				"executed_qty": executed_qty,
				"executed_value": executed_value,
				"remaining_qty": remaining_qty,
				"remaining_value": remaining_value,
				"completion_percentage": completion_percentage,
				"indent": 1
			})
		
		# Add main item summary
		main_completion = 0
		if main_total_contract_value > 0:
			main_completion = (main_total_executed_value / main_total_contract_value) * 100
		
		# Insert main item at the beginning of its sub items
		data.insert(len(data) - len(main_item.sub_items), {
			"main_item_code": main_item.item_code,
			"main_item_name": f"<b>{main_item.item_name}</b>",
			"sub_item_code": "",
			"description": "",
			"unit": "",
			"contract_qty": "",
			"unit_price": "",
			"contract_value": main_total_contract_value,
			"executed_qty": "",
			"executed_value": main_total_executed_value,
			"remaining_qty": "",
			"remaining_value": main_total_contract_value - main_total_executed_value,
			"completion_percentage": main_completion,
			"indent": 0
		})
	
	return data
