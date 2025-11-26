# Copyright (c) 2025, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt

class PurchaseInvoiceBOQLink(Document):
	def validate(self):
		"""Validate the link"""
		self.validate_boq_item()
		self.fetch_invoice_details()
	
	def validate_boq_item(self):
		"""Validate that BOQ item belongs to the selected BOQ"""
		if self.boq and self.boq_item:
			boq_item_parent = frappe.db.get_value("BOQ Item", self.boq_item, "parent")
			if boq_item_parent != self.boq:
				frappe.throw(f"BOQ Item {self.boq_item} does not belong to BOQ {self.boq}")
	
	def fetch_invoice_details(self):
		"""Fetch details from Purchase Invoice"""
		if self.purchase_invoice:
			pi = frappe.get_doc("Purchase Invoice", self.purchase_invoice)
			self.posting_date = pi.posting_date
			self.project = pi.project or self.project
	
	def on_submit(self):
		"""Update BOQ Item actual cost when link is submitted"""
		self.update_boq_item_actual_cost()
	
	def on_cancel(self):
		"""Recalculate BOQ Item actual cost when link is cancelled"""
		self.update_boq_item_actual_cost()
	
	def update_boq_item_actual_cost(self):
		"""Update actual cost in BOQ Item based on all cost sources (invoices + manual entries)"""
		if self.boq_item and self.allocated_to_boq:
			# Get all submitted purchase invoice links for this BOQ item
			pi_links = frappe.get_all("Purchase Invoice BOQ Link",
				filters={
					"boq_item": self.boq_item,
					"allocated_to_boq": 1,
					"docstatus": 1
				},
				fields=["qty", "amount"]
			)
			
			# Get all submitted manual cost entries for this BOQ item
			manual_entries = frappe.get_all("BOQ Manual Cost Entry",
				filters={
					"boq_item": self.boq_item,
					"docstatus": 1
				},
				fields=["quantity", "total_cost"]
			)
			
			# Calculate totals from both sources
			total_qty = 0
			total_amount = 0
			
			# Add purchase invoice links
			for link in pi_links:
				total_qty += flt(link.qty)
				total_amount += flt(link.amount)
			
			# Add manual entries
			for entry in manual_entries:
				total_qty += flt(entry.quantity)
				total_amount += flt(entry.total_cost)
			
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
			
			frappe.msgprint(f"تم تحديث التكلفة الفعلية للبند في المقايسة", alert=True)


@frappe.whitelist()
def create_links_from_purchase_invoice(purchase_invoice):
	"""Create BOQ links from Purchase Invoice items"""
	pi = frappe.get_doc("Purchase Invoice", purchase_invoice)
	
	if not pi.project:
		frappe.throw("يجب تحديد المشروع في فاتورة الشراء")
	
	# Get BOQ for this project
	boq = frappe.get_value("BOQ", {"project": pi.project, "docstatus": 1}, "name")
	
	if not boq:
		frappe.throw(f"لا توجد مقايسة معتمدة للمشروع {pi.project}")
	
	created_links = []
	
	for item in pi.items:
		# Check if BOQ has this item
		boq_item = frappe.get_value("BOQ Item", {
			"parent": boq,
			"item_code": item.item_code
		}, "name")
		
		if boq_item:
			# Check if link already exists
			existing_link = frappe.db.exists("Purchase Invoice BOQ Link", {
				"purchase_invoice": purchase_invoice,
				"purchase_invoice_item": item.idx,
				"boq_item": boq_item
			})
			
			if not existing_link:
				# Create new link
				link = frappe.new_doc("Purchase Invoice BOQ Link")
				link.purchase_invoice = purchase_invoice
				link.purchase_invoice_item = item.idx
				link.boq = boq
				link.boq_item = boq_item
				link.project = pi.project
				link.item_code = item.item_code
				link.item_name = item.item_name
				link.qty = item.qty
				link.uom = item.uom
				link.rate = item.rate
				link.amount = item.amount
				link.posting_date = pi.posting_date
				link.insert()
				link.submit()
				
				created_links.append(link.name)
	
	if created_links:
		frappe.msgprint(f"تم إنشاء {len(created_links)} روابط بنجاح", alert=True, indicator="green")
		return created_links
	else:
		frappe.msgprint("لم يتم العثور على بنود مطابقة في المقايسة", alert=True, indicator="orange")
		return []


def auto_create_boq_links(doc, method):
	"""Auto create BOQ links when Purchase Invoice is submitted"""
	# Only process if project is set
	if not doc.project:
		return
	
	# Check if BOQ exists for this project
	boq = frappe.get_value("BOQ", {"project": doc.project, "docstatus": 1}, "name")
	
	if not boq:
		return
	
	created_count = 0
	
	for item in doc.items:
		# Check if BOQ has this item
		boq_item = frappe.get_value("BOQ Item", {
			"parent": boq,
			"item_code": item.item_code
		}, "name")
		
		if boq_item:
			# Check if link already exists
			existing_link = frappe.db.exists("Purchase Invoice BOQ Link", {
				"purchase_invoice": doc.name,
				"purchase_invoice_item": item.idx,
				"boq_item": boq_item
			})
			
			if not existing_link:
				try:
					# Create new link
					link = frappe.new_doc("Purchase Invoice BOQ Link")
					link.purchase_invoice = doc.name
					link.purchase_invoice_item = item.idx
					link.boq = boq
					link.boq_item = boq_item
					link.project = doc.project
					link.item_code = item.item_code
					link.item_name = item.item_name
					link.qty = item.qty
					link.uom = item.uom
					link.rate = item.rate
					link.amount = item.amount
					link.posting_date = doc.posting_date
					link.flags.ignore_permissions = True
					link.insert()
					link.submit()
					
					created_count += 1
				except Exception as e:
					frappe.log_error(f"Error creating BOQ link: {str(e)}", "Auto BOQ Link")
	
	if created_count > 0:
		frappe.msgprint(f"تم ربط {created_count} بند تلقائياً بالمقايسة", alert=True, indicator="green")


def cancel_boq_links(doc, method):
	"""Cancel BOQ links when Purchase Invoice is cancelled"""
	# Get all links for this invoice
	links = frappe.get_all("Purchase Invoice BOQ Link",
		filters={
			"purchase_invoice": doc.name,
			"docstatus": 1
		},
		pluck="name"
	)
	
	# Cancel each link
	for link_name in links:
		try:
			link = frappe.get_doc("Purchase Invoice BOQ Link", link_name)
			link.flags.ignore_permissions = True
			link.cancel()
		except Exception as e:
			frappe.log_error(f"Error cancelling BOQ link: {str(e)}", "Cancel BOQ Link")
