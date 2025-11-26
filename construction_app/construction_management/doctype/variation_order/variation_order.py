# Copyright (c) 2025, Mohamed Almagory and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, now_datetime


class VariationOrder(Document):
	def validate(self):
		self.fetch_project_from_contract()
	
	def fetch_project_from_contract(self):
		"""Fetch project from contract"""
		if self.contract:
			contract = frappe.get_doc("Construction Contract", self.contract)
			self.project = contract.project
	
	def on_submit(self):
		"""Update contract value on submit"""
		if self.status == "Draft":
			self.db_set("status", "Submitted")
	
	def on_cancel(self):
		"""Update status on cancel"""
		self.db_set("status", "Cancelled")


@frappe.whitelist()
def approve_variation_order(vo_name):
	"""Approve variation order and update contract value"""
	doc = frappe.get_doc("Variation Order", vo_name)
	
	if doc.status != "Submitted":
		frappe.throw(_("Only submitted variation orders can be approved"))
	
	# Update contract value
	contract = frappe.get_doc("Construction Contract", doc.contract)
	new_value = flt(contract.contract_value) + flt(doc.delta_value)
	contract.db_set("contract_value", new_value)
	
	# Update time extension if applicable
	if doc.time_extension_days and contract.end_date:
		from frappe.utils import add_days
		new_end_date = add_days(contract.end_date, doc.time_extension_days)
		contract.db_set("end_date", new_end_date)
	
	# Update VO status
	doc.status = "Approved"
	doc.approved_by = frappe.session.user
	doc.approved_on = now_datetime()
	doc.save()
	
	frappe.msgprint(_("Variation Order approved. Contract value updated to {0}").format(new_value))
	
	return doc
