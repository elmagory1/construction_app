# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt

class IPCItem(Document):
	def validate(self):
		"""Calculate cumulative and remaining quantities"""
		# Skip validation for group header rows (rows without boq_item)
		if not self.boq_item:
			return
		
		if self.qty_this_ipc:
			self.cumulative_qty = flt(self.previous_qty) + flt(self.qty_this_ipc)
			self.remaining_qty = flt(self.boq_qty) - self.cumulative_qty
			
			# Calculate value
			if self.unit_rate:
				self.value_this_ipc = flt(self.qty_this_ipc) * flt(self.unit_rate)
			
			# Validate not exceeding BOQ quantity
			if self.cumulative_qty > self.boq_qty:
				frappe.throw(
					f"Cumulative quantity ({self.cumulative_qty}) cannot exceed contract quantity ({self.boq_qty}) "
					f"for item {self.item_code}"
				)
