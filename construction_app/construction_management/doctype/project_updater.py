# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import flt

def update_project_financials(project_name):
    """Update all financial fields for a project"""
    
    if not project_name:
        return
    
    # 1. Get Contract Value from Construction Contracts linked to this project
    contract_value = frappe.db.sql("""
        SELECT COALESCE(SUM(contract_value), 0)
        FROM `tabConstruction Contract`
        WHERE project = %s
            AND docstatus = 1
    """, project_name)[0][0]
    
    # 2. Get Total BOQ Value
    total_boq_value = frappe.db.sql("""
        SELECT COALESCE(SUM(total_value), 0)
        FROM `tabBOQ`
        WHERE project = %s
            AND docstatus = 1
    """, project_name)[0][0]
    
    # 3. Get Approved IPCs Value
    approved_ipcs = frappe.db.sql("""
        SELECT COALESCE(SUM(gross_amount), 0)
        FROM `tabInterim Certificate`
        WHERE project = %s
            AND docstatus = 1
    """, project_name)[0][0]
    
    # 4. Get Pending IPCs Value
    pending_ipcs = frappe.db.sql("""
        SELECT COALESCE(SUM(gross_amount), 0)
        FROM `tabInterim Certificate`
        WHERE project = %s
            AND docstatus = 0
    """, project_name)[0][0]
    
    # 5. Calculate Execution
    total_executed_value = approved_ipcs
    remaining_boq_value = flt(total_boq_value) - flt(total_executed_value)
    execution_percentage = 0
    if flt(total_boq_value) > 0:
        execution_percentage = (flt(total_executed_value) / flt(total_boq_value)) * 100
    
    # 6. Get Received Amount from Sales Invoices
    received_amount = frappe.db.sql("""
        SELECT COALESCE(SUM(si.grand_total), 0)
        FROM `tabSales Invoice` si
        INNER JOIN `tabInterim Certificate` ipc ON ipc.sales_invoice = si.name
        WHERE ipc.project = %s
            AND si.docstatus = 1
            AND si.status = 'Paid'
    """, project_name)[0][0]
    
    # 7. Calculate Pending Receipt
    pending_receipt = flt(approved_ipcs) - flt(received_amount)
    
    # 8. Get Total Project Costs
    total_project_costs = frappe.db.sql("""
        SELECT COALESCE(SUM(amount), 0)
        FROM `tabProject Cost Entry`
        WHERE project = %s
            AND docstatus = 1
    """, project_name)[0][0]
    
    # 9. Calculate Net Project Value
    net_project_value = flt(contract_value) - flt(total_project_costs)
    
    # Note: We don't update Project doctype fields as they may not exist
    # This function just calculates and returns the values
    # You can use these values in reports or dashboards
    
    return {
        "contract_value": contract_value,
        "total_boq_value": total_boq_value,
        "total_executed_value": total_executed_value,
        "remaining_boq_value": remaining_boq_value,
        "execution_percentage": execution_percentage,
        "approved_ipcs_value": approved_ipcs,
        "pending_ipcs_value": pending_ipcs,
        "received_amount": received_amount,
        "pending_receipt": pending_receipt,
        "total_project_costs": total_project_costs,
        "net_project_value": net_project_value
    }


@frappe.whitelist()
def refresh_project_financials(project_name):
    """API method to refresh project financials"""
    return update_project_financials(project_name)


def update_all_projects():
    """Update financials for all projects with contracts"""
    # Get all projects that have construction contracts
    projects = frappe.db.sql("""
        SELECT DISTINCT project
        FROM `tabConstruction Contract`
        WHERE project IS NOT NULL
            AND project != ''
    """, as_dict=1)
    
    count = 0
    for row in projects:
        try:
            update_project_financials(row.project)
            count += 1
        except Exception as e:
            frappe.log_error(f"Error updating project {row.project}: {str(e)}")
    
    return count
