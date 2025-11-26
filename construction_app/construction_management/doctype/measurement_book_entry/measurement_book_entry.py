# Copyright (c) 2025, Mohamed Almagory and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, now_datetime


class MeasurementBookEntry(Document):
	def validate(self):
		self.calculate_cumulative_quantities()
	
	def calculate_cumulative_quantities(self):
		"""Calculate cumulative and remaining quantities for each item"""
		if not self.boq:
			return
		
		# Get BOQ items for contract quantity
		boq_doc = frappe.get_doc("BOQ", self.boq)
		boq_items_dict = {item.item_code: item for item in boq_doc.items}
		
		for item in self.items:
			# Get previous measurements for this BOQ item
			previous_qty = self.get_previous_measured_qty(item.boq_item)
			item.previous_qty = previous_qty
			
			# Calculate cumulative quantity
			item.cumulative_qty = flt(previous_qty) + flt(item.measured_qty)
			
			# Get contract quantity from BOQ
			boq_item = boq_items_dict.get(item.boq_item)
			if boq_item:
				item.remaining_qty = flt(boq_item.quantity) - flt(item.cumulative_qty)
				
				# Warn if exceeding contract quantity
				if item.cumulative_qty > boq_item.quantity:
					frappe.msgprint(_(f"Warning: Cumulative quantity for {item.boq_item} exceeds contract quantity"))
	
	def get_previous_measured_qty(self, boq_item_code):
		"""Get total measured quantity from all approved MB entries for this BOQ item"""
		result = frappe.db.sql("""
			SELECT SUM(mbi.measured_qty)
			FROM `tabMB Item` mbi
			INNER JOIN `tabMeasurement Book Entry` mb ON mbi.parent = mb.name
			WHERE mb.boq = %s
				AND mbi.boq_item = %s
				AND mb.status = 'Approved'
				AND mb.docstatus = 1
				AND mb.name != %s
		""", (self.boq, boq_item_code, self.name))
		
		return flt(result[0][0]) if result and result[0][0] else 0.0
	
	def on_submit(self):
		"""Update status to Submitted"""
		if self.status == "Draft":
			self.db_set("status", "Submitted")
	
	def on_cancel(self):
		"""Update status to Cancelled"""
		self.db_set("status", "Cancelled")


@frappe.whitelist()
def approve_measurement(mb_name):
	"""Approve measurement book entry"""
	doc = frappe.get_doc("Measurement Book Entry", mb_name)
	
	if doc.status != "Submitted":
		frappe.throw(_("Only submitted measurements can be approved"))
	
	doc.status = "Approved"
	doc.approved_by = frappe.session.user
	doc.approved_on = now_datetime()
	doc.save()
	
	frappe.msgprint(_("Measurement approved successfully"))
	
	return doc


@frappe.whitelist()
def reject_measurement(mb_name, reason):
	"""Reject measurement book entry"""
	doc = frappe.get_doc("Measurement Book Entry", mb_name)
	
	if doc.status != "Submitted":
		frappe.throw(_("Only submitted measurements can be rejected"))
	
	doc.status = "Rejected"
	doc.rejected_by = frappe.session.user
	doc.rejected_on = now_datetime()
	doc.rejection_reason = reason
	doc.save()
	
	frappe.msgprint(_("Measurement rejected"))
	
	return doc


@frappe.whitelist()
def get_boq_items(boq):
	"""Get BOQ items for selection in Measurement Book"""
	if not boq:
		return []
	
	boq_doc = frappe.get_doc("BOQ", boq)
	items = []
	
	for item in boq_doc.items:
		items.append({
			"item_code": item.item_code,
			"description": item.description,
			"uom": item.uom,
			"contract_qty": item.quantity,
			"unit_rate": item.unit_rate
		})
	
	return items
