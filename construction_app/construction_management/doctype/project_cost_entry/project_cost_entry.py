# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt

class ProjectCostEntry(Document):
    def validate(self):
        """Validate project cost entry"""
        self.validate_project()
        self.validate_amount()
    
    def validate_project(self):
        """Validate project exists and is active"""
        if self.project:
            project = frappe.get_doc("Project", self.project)
            if project.status == "Cancelled":
                frappe.throw(f"Cannot add costs to cancelled project {self.project}")
    
    def validate_amount(self):
        """Validate amount is positive"""
        if flt(self.amount) <= 0:
            frappe.throw("Amount must be greater than zero")
    
    def on_submit(self):
        """Update project costs on submit"""
        self.update_project_costs()
    
    def on_cancel(self):
        """Update project costs on cancel"""
        self.update_project_costs()
    
    def update_project_costs(self):
        """Update project total costs"""
        if self.project:
            project = frappe.get_doc("Project", self.project)
            
            # Calculate total costs from all submitted cost entries
            total_costs = frappe.db.sql("""
                SELECT COALESCE(SUM(amount), 0) as total
                FROM `tabProject Cost Entry`
                WHERE project = %s
                    AND docstatus = 1
            """, self.project)[0][0]
            
            # Update project
            project.db_set("total_project_costs", total_costs, update_modified=False)
            
            # Calculate net project value
            contract_value = flt(project.estimated_costing)
            net_value = contract_value - flt(total_costs)
            project.db_set("net_project_value", net_value, update_modified=False)


@frappe.whitelist()
def get_project_costs(project):
    """Get all costs for a project grouped by type"""
    costs = frappe.db.sql("""
        SELECT 
            cost_type,
            cost_category,
            SUM(amount) as total_amount,
            COUNT(*) as count
        FROM `tabProject Cost Entry`
        WHERE project = %s
            AND docstatus = 1
        GROUP BY cost_type, cost_category
        ORDER BY cost_type, cost_category
    """, project, as_dict=1)
    
    return costs


@frappe.whitelist()
def create_journal_entry(cost_entry_name):
    """Create journal entry for project cost"""
    cost_entry = frappe.get_doc("Project Cost Entry", cost_entry_name)
    
    if cost_entry.journal_entry:
        frappe.throw("Journal Entry already created")
    
    # Get project
    project = frappe.get_doc("Project", cost_entry.project)
    
    # Create Journal Entry
    je = frappe.new_doc("Journal Entry")
    je.voucher_type = "Journal Entry"
    je.posting_date = cost_entry.posting_date
    je.company = project.company
    je.user_remark = f"Project Cost: {cost_entry.description}"
    
    # Debit: Project Cost Account
    je.append("accounts", {
        "account": frappe.db.get_single_value("Construction Settings", "project_cost_account"),
        "debit_in_account_currency": cost_entry.amount,
        "project": cost_entry.project,
        "cost_center": project.cost_center
    })
    
    # Credit: Cash/Bank Account (to be selected by user)
    je.append("accounts", {
        "account": "",  # User will select
        "credit_in_account_currency": cost_entry.amount
    })
    
    je.insert()
    
    # Link back to cost entry
    cost_entry.db_set("journal_entry", je.name)
    
    return je.name
