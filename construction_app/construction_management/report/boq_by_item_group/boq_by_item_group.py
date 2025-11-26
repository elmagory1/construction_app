# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data

def get_columns():
	"""Define report columns"""
	return [
		{
			"fieldname": "item_group",
			"label": _("Item Group"),
			"fieldtype": "Link",
			"options": "Item Group",
			"width": 200
		},
		{
			"fieldname": "item_code",
			"label": _("Item Code"),
			"fieldtype": "Link",
			"options": "Item",
			"width": 150
		},
		{
			"fieldname": "description",
			"label": _("Description"),
			"fieldtype": "Data",
			"width": 250
		},
		{
			"fieldname": "uom",
			"label": _("UOM"),
			"fieldtype": "Link",
			"options": "UOM",
			"width": 80
		},
		{
			"fieldname": "quantity",
			"label": _("Quantity"),
			"fieldtype": "Float",
			"width": 100,
			"precision": 2
		},
		{
			"fieldname": "unit_rate",
			"label": _("Unit Rate"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "total_value",
			"label": _("Total Value"),
			"fieldtype": "Currency",
			"width": 150
		},
		{
			"fieldname": "group_total",
			"label": _("Group Total"),
			"fieldtype": "Currency",
			"width": 150
		}
	]

def get_data(filters):
	"""Get BOQ data grouped by Item Group"""
	
	if not filters.get("boq"):
		frappe.throw(_("Please select a BOQ"))
	
	boq = frappe.get_doc("BOQ", filters.get("boq"))
	
	if not boq.items:
		return []
	
	# Group items by item_group
	grouped_data = {}
	group_totals = {}
	
	for item in boq.items:
		item_group = item.item_group or _("Uncategorized")
		
		if item_group not in grouped_data:
			grouped_data[item_group] = []
			group_totals[item_group] = 0
		
		grouped_data[item_group].append({
			"item_group": item_group,
			"item_code": item.item_code,
			"description": frappe.utils.strip_html(item.description or ""),
			"uom": item.uom,
			"quantity": item.quantity,
			"unit_rate": item.unit_rate,
			"total_value": item.total_value,
			"group_total": 0
		})
		
		group_totals[item_group] += item.total_value or 0
	
	# Build final data with group headers and totals
	data = []
	
	for group_name in sorted(grouped_data.keys()):
		# Add group header row
		data.append({
			"item_group": group_name,
			"item_code": "",
			"description": f"<b>{group_name}</b>",
			"uom": "",
			"quantity": "",
			"unit_rate": "",
			"total_value": "",
			"group_total": "",
			"indent": 0
		})
		
		# Add items in this group
		for item_data in grouped_data[group_name]:
			item_data["indent"] = 1
			data.append(item_data)
		
		# Add group total row
		data.append({
			"item_group": "",
			"item_code": "",
			"description": f"<b>إجمالي {group_name}</b>",
			"uom": "",
			"quantity": "",
			"unit_rate": "",
			"total_value": "",
			"group_total": group_totals[group_name],
			"indent": 1
		})
		
		# Add separator
		data.append({
			"item_group": "",
			"item_code": "",
			"description": "",
			"uom": "",
			"quantity": "",
			"unit_rate": "",
			"total_value": "",
			"group_total": "",
			"indent": 0
		})
	
	return data
