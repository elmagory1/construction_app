# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class SubBOQItem(Document):
	def validate(self):
		"""Calculate total price"""
		if self.quantity and self.unit_price:
			self.total_price = self.quantity * self.unit_price
