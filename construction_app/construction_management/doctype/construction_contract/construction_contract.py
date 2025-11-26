# Copyright (c) 2025, Mohamed Almagory and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt


class ConstructionContract(Document):
	def validate(self):
		self.calculate_mobilization_amount()
		self.validate_dates()
	
	def calculate_mobilization_amount(self):
		"""Calculate mobilization amount based on contract value and percentage"""
		if self.mobilization_percent and self.contract_value:
			self.mobilization_amount = flt(self.contract_value) * flt(self.mobilization_percent) / 100
	
	def validate_dates(self):
		"""Validate that end date is after start date"""
		if self.start_date and self.end_date:
			if self.end_date < self.start_date:
				frappe.throw("End Date cannot be before Start Date")
		
		if self.actual_start_date and self.actual_end_date:
			if self.actual_end_date < self.actual_start_date:
				frappe.throw("Actual End Date cannot be before Actual Start Date")
	
	def on_submit(self):
		"""Update status to Active on submit"""
		if self.status == "Draft":
			self.db_set("status", "Active")
	
	def on_cancel(self):
		"""Update status to Cancelled"""
		self.db_set("status", "Cancelled")
