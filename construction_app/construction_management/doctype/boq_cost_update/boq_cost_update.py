# Copyright (c) 2025, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, nowdate, now

class BOQCostUpdate(Document):
	def validate(self):
		"""Validate the cost update"""
		self.validate_boq_item()
		self.fetch_current_cost()
		self.calculate_differences()
		self.validate_cost_change()
	
	def validate_boq_item(self):
		"""Validate that BOQ item belongs to the selected BOQ"""
		if self.boq and self.boq_item:
			boq_item_parent = frappe.db.get_value("BOQ Item", self.boq_item, "parent")
			if boq_item_parent != self.boq:
				frappe.throw(_("BOQ Item {0} does not belong to BOQ {1}").format(self.boq_item, self.boq))
	
	def fetch_current_cost(self):
		"""Fetch current estimated cost from BOQ Item"""
		if self.boq_item:
			boq_item = frappe.get_doc("BOQ Item", self.boq_item)
			self.old_estimated_cost = boq_item.estimated_cost
			self.item_code = boq_item.item_code
			
			# Calculate old profit
			if boq_item.total_value and boq_item.total_estimated_cost:
				self.old_profit = boq_item.total_value - boq_item.total_estimated_cost
	
	def calculate_differences(self):
		"""Calculate cost and profit differences"""
		if self.old_estimated_cost and self.new_estimated_cost:
			# Cost difference
			self.cost_difference = flt(self.new_estimated_cost) - flt(self.old_estimated_cost)
			
			# Cost difference percentage
			if self.old_estimated_cost:
				self.cost_difference_percentage = (self.cost_difference / self.old_estimated_cost) * 100
			
			# Get BOQ Item to calculate new profit
			if self.boq_item:
				boq_item = frappe.get_doc("BOQ Item", self.boq_item)
				
				# Calculate new total estimated cost
				new_total_estimated_cost = flt(boq_item.quantity) * flt(self.new_estimated_cost)
				
				# Calculate new profit
				if boq_item.total_value:
					self.new_profit = boq_item.total_value - new_total_estimated_cost
					
					# Profit impact
					self.profit_impact = self.new_profit - flt(self.old_profit)
					
					# Profit impact percentage
					if self.old_profit:
						self.profit_impact_percentage = (self.profit_impact / self.old_profit) * 100
	
	def validate_cost_change(self):
		"""Validate that there is actually a change"""
		if flt(self.old_estimated_cost) == flt(self.new_estimated_cost):
			frappe.throw(_("New cost must be different from old cost"))
	
	def before_submit(self):
		"""Before submit validation"""
		if self.status != "Approved":
			frappe.throw(_("Only approved cost updates can be submitted"))
	
	def on_submit(self):
		"""Apply the cost update to BOQ Item"""
		self.status = "Approved"
		self.approved_by = frappe.session.user
		self.approved_on = now()
		
		# Update BOQ Item
		self.update_boq_item_cost()
		
		frappe.msgprint(_("Cost update applied successfully"), alert=True, indicator="green")
	
	def on_cancel(self):
		"""Revert the cost update"""
		self.status = "Cancelled"
		
		# Get BOQ Item to recalculate total estimated cost
		boq_item = frappe.get_doc("BOQ Item", self.boq_item)
		total_estimated_cost = flt(boq_item.quantity) * flt(self.old_estimated_cost)
		
		# Revert BOQ Item cost to old value using db_set
		frappe.db.set_value("BOQ Item", self.boq_item, {
			"estimated_cost": self.old_estimated_cost,
			"total_estimated_cost": total_estimated_cost
		}, update_modified=False)
		
		# Recalculate BOQ
		boq_doc = frappe.get_doc("BOQ", self.boq)
		boq_doc.calculate_item_totals()
		boq_doc.calculate_totals()
		
		# Update BOQ totals using db_set to avoid validation issues
		boq_doc.db_set("total_estimated_cost", boq_doc.total_estimated_cost, update_modified=False)
		boq_doc.db_set("estimated_profit", boq_doc.estimated_profit, update_modified=False)
		boq_doc.db_set("profit_percentage", boq_doc.profit_percentage, update_modified=False)
		
		frappe.msgprint(_("Cost update reverted"), alert=True, indicator="orange")
	
	def update_boq_item_cost(self):
		"""Update the estimated cost in BOQ Item"""
		if self.boq_item and self.new_estimated_cost:
			# Get BOQ Item to recalculate total estimated cost
			boq_item = frappe.get_doc("BOQ Item", self.boq_item)
			total_estimated_cost = flt(boq_item.quantity) * flt(self.new_estimated_cost)
			
			# Update BOQ Item using db_set to avoid validation issues
			frappe.db.set_value("BOQ Item", self.boq_item, {
				"estimated_cost": self.new_estimated_cost,
				"total_estimated_cost": total_estimated_cost
			}, update_modified=False)
			
			# Recalculate BOQ totals
			boq_doc = frappe.get_doc("BOQ", self.boq)
			boq_doc.calculate_item_totals()
			boq_doc.calculate_totals()
			
			# Update BOQ totals using db_set to avoid validation issues
			boq_doc.db_set("total_estimated_cost", boq_doc.total_estimated_cost, update_modified=False)
			boq_doc.db_set("estimated_profit", boq_doc.estimated_profit, update_modified=False)
			boq_doc.db_set("profit_percentage", boq_doc.profit_percentage, update_modified=False)


@frappe.whitelist()
def approve_cost_update(cost_update_name):
	"""Approve a cost update request"""
	doc = frappe.get_doc("BOQ Cost Update", cost_update_name)
	
	if doc.docstatus != 0:
		frappe.throw(_("Only draft documents can be approved"))
	
	doc.status = "Approved"
	doc.approved_by = frappe.session.user
	doc.approved_on = now()
	doc.save()
	
	frappe.msgprint(_("Cost update approved. You can now submit it."), alert=True, indicator="green")
	
	return doc.name


@frappe.whitelist()
def reject_cost_update(cost_update_name, rejection_reason=None):
	"""Reject a cost update request"""
	doc = frappe.get_doc("BOQ Cost Update", cost_update_name)
	
	if doc.docstatus != 0:
		frappe.throw(_("Only draft documents can be rejected"))
	
	doc.status = "Rejected"
	if rejection_reason:
		doc.remarks = (doc.remarks or "") + "\n\nRejection Reason: " + rejection_reason
	doc.save()
	
	frappe.msgprint(_("Cost update rejected"), alert=True, indicator="red")
	
	return doc.name


@frappe.whitelist()
def get_boq_item_details(boq_item):
	"""Get BOQ Item details for cost update"""
	if not boq_item:
		return {}
	
	item = frappe.get_doc("BOQ Item", boq_item)
	
	return {
		"item_code": item.item_code,
		"old_estimated_cost": item.estimated_cost,
		"quantity": item.quantity,
		"unit_rate": item.unit_rate,
		"total_value": item.total_value,
		"total_estimated_cost": item.total_estimated_cost,
		"estimated_profit": item.estimated_profit
	}
