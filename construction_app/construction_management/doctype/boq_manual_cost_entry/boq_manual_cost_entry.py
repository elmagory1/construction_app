# Copyright (c) 2025, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt

class BOQManualCostEntry(Document):
	def validate(self):
		"""Validate the manual cost entry"""
		self.validate_boq_item()
		self.fetch_item_details()
		self.calculate_total_cost()
	
	def validate_boq_item(self):
		"""Validate that BOQ item belongs to the selected BOQ"""
		if self.boq and self.boq_item:
			boq_item_parent = frappe.db.get_value("BOQ Item", self.boq_item, "parent")
			if boq_item_parent != self.boq:
				frappe.throw(_("BOQ Item {0} does not belong to BOQ {1}").format(self.boq_item, self.boq))
	
	def fetch_item_details(self):
		"""Fetch details from BOQ Item"""
		if self.boq_item:
			boq_item = frappe.get_doc("BOQ Item", self.boq_item)
			self.item_code = boq_item.item_code
			self.uom = boq_item.uom
			
			# Fetch item name from Item master
			if boq_item.item_code:
				item_name = frappe.db.get_value("Item", boq_item.item_code, "item_name")
				if item_name:
					self.item_name = item_name
	
	def calculate_total_cost(self):
		"""Calculate total cost"""
		self.total_cost = flt(self.quantity) * flt(self.cost_per_unit)
	
	def on_submit(self):
		"""Update BOQ Item actual cost when entry is submitted"""
		self.update_boq_item_actual_cost()
		frappe.msgprint(_("Manual cost entry submitted successfully"), alert=True, indicator="green")
	
	def on_cancel(self):
		"""Recalculate BOQ Item actual cost when entry is cancelled"""
		self.update_boq_item_actual_cost()
		frappe.msgprint(_("Manual cost entry cancelled"), alert=True, indicator="orange")
	
	def update_boq_item_actual_cost(self):
		"""Update actual cost in BOQ Item based on all cost sources"""
		if self.boq_item:
			# Get all submitted manual entries for this BOQ item
			manual_entries = frappe.get_all("BOQ Manual Cost Entry",
				filters={
					"boq_item": self.boq_item,
					"docstatus": 1
				},
				fields=["quantity", "total_cost"]
			)
			
			# Get all submitted purchase invoice links for this BOQ item
			pi_links = frappe.get_all("Purchase Invoice BOQ Link",
				filters={
					"boq_item": self.boq_item,
					"allocated_to_boq": 1,
					"docstatus": 1
				},
				fields=["qty", "amount"]
			)
			
			# Calculate totals from both sources
			total_qty = 0
			total_amount = 0
			
			# Add manual entries
			for entry in manual_entries:
				total_qty += flt(entry.quantity)
				total_amount += flt(entry.total_cost)
			
			# Add purchase invoice links
			for link in pi_links:
				total_qty += flt(link.qty)
				total_amount += flt(link.amount)
			
			# Calculate actual cost per unit
			actual_cost = total_amount / total_qty if total_qty > 0 else 0
			
			# Update BOQ Item using db_set to avoid validation issues
			frappe.db.set_value("BOQ Item", self.boq_item, {
				"actual_cost": actual_cost,
				"total_actual_cost": total_amount
			}, update_modified=False)
			
			# Recalculate BOQ totals
			boq_doc = frappe.get_doc("BOQ", self.boq)
			boq_doc.calculate_item_totals()
			boq_doc.calculate_totals()
			
			# Update BOQ totals using db_set to avoid validation issues
			boq_doc.db_set("total_actual_cost", boq_doc.total_actual_cost, update_modified=False)
			boq_doc.db_set("actual_profit", boq_doc.actual_profit, update_modified=False)
			boq_doc.db_set("actual_profit_percentage", boq_doc.actual_profit_percentage, update_modified=False)
			boq_doc.db_set("cost_variance_total", boq_doc.cost_variance_total, update_modified=False)
			boq_doc.db_set("profit_variance", boq_doc.profit_variance, update_modified=False)


@frappe.whitelist()
def get_boq_item_details(boq_item):
	"""Get BOQ Item details for manual cost entry"""
	if not boq_item:
		return {}
	
	item = frappe.get_doc("BOQ Item", boq_item)
	
	# Get item name from Item master
	item_name = ""
	if item.item_code:
		item_name = frappe.db.get_value("Item", item.item_code, "item_name") or ""
	
	return {
		"item_code": item.item_code,
		"item_name": item_name,
		"uom": item.uom,
		"quantity": item.quantity,
		"unit_rate": item.unit_rate,
		"estimated_cost": item.estimated_cost
	}
