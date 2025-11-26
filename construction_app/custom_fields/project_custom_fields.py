# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def create_project_custom_fields():
    """Create custom fields for Project doctype"""
    
    custom_fields = {
        "Project": [
            # Contract Link
            {
                "fieldname": "construction_contract",
                "label": "Construction Contract",
                "fieldtype": "Link",
                "options": "Construction Contract",
                "insert_after": "project_name",
                "in_list_view": 0,
                "in_standard_filter": 1
            },
            
            # Section: Financial Summary
            {
                "fieldname": "financial_summary_section",
                "label": "Financial Summary",
                "fieldtype": "Section Break",
                "insert_after": "percent_complete",
                "collapsible": 1
            },
            
            # Contract Value
            {
                "fieldname": "contract_value",
                "label": "Contract Value",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "financial_summary_section",
                "read_only": 1,
                "fetch_from": "construction_contract.contract_value"
            },
            
            # Column Break
            {
                "fieldname": "column_break_financial_1",
                "fieldtype": "Column Break",
                "insert_after": "contract_value"
            },
            
            # Currency
            {
                "fieldname": "currency",
                "label": "Currency",
                "fieldtype": "Link",
                "options": "Currency",
                "insert_after": "column_break_financial_1",
                "fetch_from": "construction_contract.currency"
            },
            
            # Section: BOQ Summary
            {
                "fieldname": "boq_summary_section",
                "label": "BOQ Summary",
                "fieldtype": "Section Break",
                "insert_after": "currency",
                "collapsible": 1
            },
            
            # Total BOQ Value
            {
                "fieldname": "total_boq_value",
                "label": "Total BOQ Value",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "boq_summary_section",
                "read_only": 1,
                "description": "Sum of all approved BOQs"
            },
            
            # Total Executed Value
            {
                "fieldname": "total_executed_value",
                "label": "Total Executed Value",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "total_boq_value",
                "read_only": 1,
                "description": "Sum of all approved IPCs"
            },
            
            # Column Break
            {
                "fieldname": "column_break_boq",
                "fieldtype": "Column Break",
                "insert_after": "total_executed_value"
            },
            
            # Remaining BOQ Value
            {
                "fieldname": "remaining_boq_value",
                "label": "Remaining BOQ Value",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "column_break_boq",
                "read_only": 1
            },
            
            # Execution Percentage
            {
                "fieldname": "execution_percentage",
                "label": "Execution %",
                "fieldtype": "Percent",
                "insert_after": "remaining_boq_value",
                "read_only": 1
            },
            
            # Section: IPC Summary
            {
                "fieldname": "ipc_summary_section",
                "label": "IPC Summary",
                "fieldtype": "Section Break",
                "insert_after": "execution_percentage",
                "collapsible": 1
            },
            
            # Approved IPCs Value
            {
                "fieldname": "approved_ipcs_value",
                "label": "Approved IPCs Value",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "ipc_summary_section",
                "read_only": 1
            },
            
            # Pending IPCs Value
            {
                "fieldname": "pending_ipcs_value",
                "label": "Pending IPCs Value",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "approved_ipcs_value",
                "read_only": 1
            },
            
            # Column Break
            {
                "fieldname": "column_break_ipc",
                "fieldtype": "Column Break",
                "insert_after": "pending_ipcs_value"
            },
            
            # Received Amount
            {
                "fieldname": "received_amount",
                "label": "Received Amount",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "column_break_ipc",
                "read_only": 1,
                "description": "Amount received from invoices"
            },
            
            # Pending Receipt
            {
                "fieldname": "pending_receipt",
                "label": "Pending Receipt",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "received_amount",
                "read_only": 1
            },
            
            # Section: Project Costs
            {
                "fieldname": "project_costs_section",
                "label": "Project Costs",
                "fieldtype": "Section Break",
                "insert_after": "pending_receipt",
                "collapsible": 1
            },
            
            # Total Project Costs
            {
                "fieldname": "total_project_costs",
                "label": "Total Project Costs",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "project_costs_section",
                "read_only": 1,
                "description": "Tender costs, commissions, etc."
            },
            
            # Column Break
            {
                "fieldname": "column_break_costs",
                "fieldtype": "Column Break",
                "insert_after": "total_project_costs"
            },
            
            # Net Project Value
            {
                "fieldname": "net_project_value",
                "label": "Net Project Value",
                "fieldtype": "Currency",
                "options": "currency",
                "insert_after": "column_break_costs",
                "read_only": 1,
                "description": "Contract Value - Project Costs"
            }
        ]
    }
    
    create_custom_fields(custom_fields, update=True)
    frappe.db.commit()


def execute():
    """Execute on migrate"""
    create_project_custom_fields()
