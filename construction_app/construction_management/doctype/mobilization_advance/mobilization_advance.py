# Copyright (c) 2025, Mohamed Almagory and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt


class MobilizationAdvance(Document):
	def validate(self):
		self.fetch_details_from_contract()
		self.calculate_balance()
	
	def fetch_details_from_contract(self):
		"""Fetch project and customer from contract"""
		if self.contract:
			contract = frappe.get_doc("Construction Contract", self.contract)
			self.project = contract.project
			self.customer = contract.customer
	
	def calculate_balance(self):
		"""Calculate balance based on recovered amounts"""
		# Get total recovered from Interim Certificates
		result = frappe.db.sql("""
			SELECT SUM(mobilization_recovery)
			FROM `tabInterim Certificate`
			WHERE contract = %s
				AND docstatus = 1
		""", (self.contract,))
		
		self.total_recovered = flt(result[0][0]) if result and result[0][0] else 0.0
		self.balance = flt(self.advance_amount) - flt(self.total_recovered)
		
		# Update status
		if self.balance <= 0 and self.status == "Active":
			self.status = "Fully Recovered"
	
	def on_submit(self):
		"""Update status on submit"""
		if self.status == "Draft":
			self.db_set("status", "Active")
	
	def on_cancel(self):
		"""Update status on cancel"""
		self.db_set("status", "Cancelled")
