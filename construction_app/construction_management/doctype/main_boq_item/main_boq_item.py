# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class MainBOQItem(Document):
	def validate(self):
		"""Calculate totals from sub items"""
		self.calculate_totals()
	
	def calculate_totals(self):
		"""Calculate total quantity and value from sub items"""
		total_qty = 0
		total_value = 0
		
		for sub_item in self.sub_items:
			if sub_item.quantity and sub_item.unit_price:
				sub_item.total_price = sub_item.quantity * sub_item.unit_price
				total_value += sub_item.total_price
				total_qty += sub_item.quantity
		
		self.total_qty = total_qty
		self.total_value = total_value
	
	def calculate_execution_summary(self):
		"""Calculate execution summary from IPCs"""
		# This will be called from BOQ level
		executed_value = 0
		
		for sub_item in self.sub_items:
			# Get executed quantity from IPC Items
			executed_qty = frappe.db.sql("""
				SELECT COALESCE(SUM(ipc_item.qty_this_ipc), 0) as total_executed
				FROM `tabIPC Item` ipc_item
				INNER JOIN `tabInterim Certificate` ipc 
					ON ipc.name = ipc_item.parent
				WHERE ipc_item.sub_boq_item = %s
					AND ipc.docstatus = 1
			""", (sub_item.name,), as_dict=1)
			
			if executed_qty:
				sub_item.executed_qty = executed_qty[0].total_executed
				sub_item.executed_value = sub_item.executed_qty * sub_item.unit_price
				executed_value += sub_item.executed_value
		
		self.executed_value = executed_value
		self.remaining_value = self.total_value - self.executed_value
		
		if self.total_value > 0:
			self.completion_percentage = (self.executed_value / self.total_value) * 100
