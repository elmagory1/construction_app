# Copyright (c) 2025, Mohamed Almagory and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt


class BOQItem(Document):
	def validate(self):
		self.validate_service_item()
		self.fetch_item_details()
		self.calculate_total_value()
	
	def validate_service_item(self):
		"""Validate that selected item is a service item, not stock item"""
		if self.item_code:
			item = frappe.get_doc("Item", self.item_code)
			
			# Check if item is a service item (not stock item)
			if item.is_stock_item:
				frappe.throw(_(
					"Item {0} is a stock item. Only service items are allowed in BOQ."
				).format(self.item_code))
			
			# Check if item group is appropriate for construction services
			if not item.item_group:
				frappe.throw(_(
					"Item {0} must have an item group assigned."
				).format(self.item_code))
	
	def fetch_item_details(self):
		"""Fetch item details from Item master"""
		if self.item_code:
			item = frappe.get_doc("Item", self.item_code)
			
			# Update description if not manually entered
			if not self.description:
				self.description = item.description or item.item_name
			
			# Update UOM if not set
			if not self.uom:
				self.uom = item.stock_uom
			
			# Update GL account if available
			if not self.gl_account and item.expense_account:
				self.gl_account = item.expense_account
	
	def calculate_total_value(self):
		"""Calculate total value from quantity and unit rate"""
		self.total_value = flt(self.quantity) * flt(self.unit_rate)
