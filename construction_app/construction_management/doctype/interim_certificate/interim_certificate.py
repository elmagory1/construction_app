# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, nowdate, now

class InterimCertificate(Document):
	def validate(self):
		"""Validate IPC before saving"""
		self.validate_dates()
		self.fetch_contract_details()
		self.calculate_amounts()
	
	def before_submit(self):
		"""Before submitting IPC"""
		# Validate that there are items with quantities
		self.validate_items_before_submit()
		
		if self.status == "Draft":
			self.status = "Submitted"
	
	def validate_items_before_submit(self):
		"""Validate items before submission"""
		# Check if there are any items
		if not self.items:
			frappe.throw(_("Cannot submit IPC without any items. Please add items first."))
		
		# Check if there are items with quantities
		has_qty = False
		for item in self.items:
			# Skip group header rows
			if not item.boq_item:
				continue
			
			if item.qty_this_ipc and item.qty_this_ipc > 0:
				has_qty = True
				break
		
		if not has_qty:
			frappe.throw(_("Cannot submit IPC without any executed quantities. Please enter quantities for at least one item."))
		
		# Check if gross amount is greater than zero
		if not self.gross_amount or self.gross_amount <= 0:
			frappe.throw(_("Cannot submit IPC with zero or negative gross amount. Current amount: {0}").format(self.gross_amount))
	
	def on_submit(self):
		"""On submit, update status"""
		self.status = "Approved"
		self.approval_date = nowdate()
		self.update_project_financials()
		self.update_boq_execution_summary()
	
	def on_cancel(self):
		"""On cancel"""
		self.status = "Cancelled"
		self.update_project_financials()
		self.update_boq_execution_summary()
	
	def update_project_financials(self):
		"""Update project financial summary"""
		if self.project:
			from construction_app.construction_management.doctype.project_updater import update_project_financials
			update_project_financials(self.project)
	
	def update_boq_execution_summary(self):
		"""Update BOQ execution summary after IPC submit/cancel"""
		if self.boq:
			try:
				boq_doc = frappe.get_doc("BOQ", self.boq)
				boq_doc.calculate_execution_summary()
				
				# Update each field separately using db_set
				boq_doc.db_set("total_executed_value", boq_doc.total_executed_value, update_modified=False)
				boq_doc.db_set("total_remaining_value", boq_doc.total_remaining_value, update_modified=False)
				boq_doc.db_set("execution_percentage", boq_doc.execution_percentage, update_modified=False)
				
				frappe.msgprint(_("BOQ execution summary updated successfully"), alert=True)
			except Exception as e:
				frappe.log_error(f"Error updating BOQ execution summary: {str(e)}", "IPC BOQ Update")
	
	def validate_dates(self):
		"""Validate period dates"""
		if self.period_from and self.period_to:
			if self.period_from > self.period_to:
				frappe.throw(_("Period From cannot be after Period To"))
	
	def fetch_contract_details(self):
		"""Fetch contract and BOQ details"""
		if self.contract:
			contract = frappe.get_doc("Construction Contract", self.contract)
			self.project = contract.project
			self.currency = contract.currency
			self.contract_value = contract.contract_value
			self.retention_percent = contract.retention_percent or 5
	
	def calculate_amounts(self):
		"""Calculate all amounts"""
		# Calculate gross amount from items
		gross_amount = 0
		for item in self.items:
			# Skip group header rows (rows without boq_item)
			if not item.boq_item:
				continue
			
			if item.qty_this_ipc and item.unit_rate:
				item.value_this_ipc = flt(item.qty_this_ipc) * flt(item.unit_rate)
				gross_amount += item.value_this_ipc
		
		self.gross_amount = gross_amount
		self.current_amount = gross_amount
		
		# Get previous approved amount
		previous_ipcs = frappe.db.sql("""
			SELECT COALESCE(SUM(gross_amount), 0) as total
			FROM `tabInterim Certificate`
			WHERE contract = %s
				AND name != %s
				AND docstatus = 1
		""", (self.contract, self.name), as_dict=1)
		
		self.previous_approved_amount = previous_ipcs[0].total if previous_ipcs else 0
		self.cumulative_amount = self.previous_approved_amount + self.current_amount
		
		# Calculate remaining
		if self.contract_value:
			self.remaining_value = self.contract_value - self.cumulative_amount
			self.completion_percentage = (self.cumulative_amount / self.contract_value) * 100
		
		# Calculate deductions
		self.retention_amount = (self.gross_amount * flt(self.retention_percent)) / 100
		
		self.total_deductions = (
			flt(self.retention_amount) +
			flt(self.mobilization_recovery) +
			flt(self.tax_amount) +
			flt(self.other_deductions)
		)
		
		# Calculate net payable
		self.net_payable = self.gross_amount - self.total_deductions
	
	@frappe.whitelist()
	def get_boq_items(self):
		"""Get items from BOQ grouped by item_group"""
		if not self.boq:
			frappe.throw(_("Please select a BOQ first"))
		
		# Clear existing items
		self.items = []
		
		# Get all items from BOQ
		boq_doc = frappe.get_doc("BOQ", self.boq)
		
		# Group items by item_group
		grouped_items = {}
		for boq_item in boq_doc.items:
			item_group = boq_item.item_group or _("Uncategorized")
			if item_group not in grouped_items:
				grouped_items[item_group] = []
			grouped_items[item_group].append(boq_item)
		
		# Add items grouped by item_group
		for group_name in sorted(grouped_items.keys()):
			# Add group header as a separator row
			self.append("items", {
				"boq_item": None,
				"item_code": f"--- {group_name} ---",
				"item_group": group_name,
				"description": f"<b>{group_name}</b>",
				"uom": "",
				"boq_qty": 0,
				"unit_rate": 0,
				"previous_qty": 0,
				"qty_this_ipc": 0,
				"cumulative_qty": 0,
				"remaining_qty": 0
			})
			
			# Add items in this group
			for boq_item in grouped_items[group_name]:
				# Get previous executed quantity
				prev_qty = self.get_previous_executed_qty(boq_item.name)
				
				# Add to IPC items
				self.append("items", {
					"sequence_no": boq_item.sequence_no,
					"boq_item": boq_item.name,
					"item_code": boq_item.item_code,
					"item_group": boq_item.item_group,
					"description": boq_item.description,
					"uom": boq_item.uom,
					"boq_qty": boq_item.quantity,
					"unit_rate": boq_item.unit_rate,
					"previous_qty": prev_qty,
					"qty_this_ipc": 0,
					"cumulative_qty": prev_qty,
					"remaining_qty": boq_item.quantity - prev_qty
				})
		
		return True
	
	def get_previous_executed_qty(self, boq_item_name):
		"""Get previously executed quantity for a BOQ item"""
		result = frappe.db.sql("""
			SELECT COALESCE(SUM(ipc_item.qty_this_ipc), 0) as total
			FROM `tabIPC Item` ipc_item
			INNER JOIN `tabInterim Certificate` ipc 
				ON ipc.name = ipc_item.parent
			WHERE ipc_item.boq_item = %s
				AND ipc.boq = %s
				AND ipc.name != %s
				AND ipc.docstatus = 1
		""", (boq_item_name, self.boq, self.name), as_dict=1)
		
		return result[0].total if result else 0
	
	@frappe.whitelist()
	def create_sales_invoice(self):
		"""Create Sales Invoice from IPC"""
		if self.sales_invoice:
			frappe.throw(_("Sales Invoice already created: {0}").format(self.sales_invoice))
		
		if self.docstatus != 1:
			frappe.throw(_("Please submit the IPC first"))
		
		# Check if there's any amount to invoice
		if not self.gross_amount or self.gross_amount <= 0:
			frappe.throw(_("Cannot create invoice with zero or negative amount"))
		
		# Get contract details
		contract = frappe.get_doc("Construction Contract", self.contract)
		
		# Create Sales Invoice
		si = frappe.new_doc("Sales Invoice")
		si.customer = contract.customer
		si.posting_date = self.ipc_date
		si.due_date = self.ipc_date
		si.project = self.project
		si.currency = self.currency
		
		# Check if we have items with value
		has_items = False
		if self.items:
			for ipc_item in self.items:
				# Skip group header rows
				if not ipc_item.boq_item:
					continue
				
				if ipc_item.value_this_ipc > 0:
					si.append("items", {
						"item_code": ipc_item.item_code,
						"item_name": ipc_item.item_code,
						"description": ipc_item.description or ipc_item.item_code,
						"qty": ipc_item.qty_this_ipc,
						"uom": ipc_item.uom,
						"rate": ipc_item.unit_rate,
						"amount": ipc_item.value_this_ipc
					})
					has_items = True
		
		# If no items with value, use fallback
		if not has_items:
			service_item = self.get_or_create_service_item()
			si.append("items", {
				"item_code": service_item,
				"description": f"Interim Certificate {self.name} - Period: {self.period_from} to {self.period_to}",
				"qty": 1,
				"rate": self.gross_amount,
				"amount": self.gross_amount
			})
		
		# Note: Retention and other deductions should be handled manually
		# or through Payment Entry, not in Sales Invoice
		# The net_payable amount is for reference only
		
		si.insert()
		
		# Update IPC
		self.db_set("sales_invoice", si.name)
		
		frappe.msgprint(_("Sales Invoice {0} created successfully").format(si.name))
		
		return si.name
	
	def get_or_create_service_item(self):
		"""Get or create Construction Services item"""
		item_code = "CONST-SERVICE"
		
		if not frappe.db.exists("Item", item_code):
			# Create the item
			item = frappe.new_doc("Item")
			item.item_code = item_code
			item.item_name = "Construction Services"
			item.item_group = "Services"
			item.stock_uom = "Nos"
			item.is_stock_item = 0
			item.is_sales_item = 1
			item.is_service_item = 1
			item.insert(ignore_permissions=True)
			frappe.db.commit()
		
		return item_code
