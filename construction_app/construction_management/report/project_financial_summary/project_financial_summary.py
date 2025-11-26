# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data

def get_columns():
    """Define report columns"""
    return [
        {
            "fieldname": "project",
            "label": _("Project"),
            "fieldtype": "Link",
            "options": "Project",
            "width": 180
        },
        {
            "fieldname": "project_name",
            "label": _("Project Name"),
            "fieldtype": "Data",
            "width": 200
        },
        {
            "fieldname": "contract",
            "label": _("Contract"),
            "fieldtype": "Link",
            "options": "Construction Contract",
            "width": 150
        },
        {
            "fieldname": "contract_value",
            "label": _("Contract Value"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "total_boq_value",
            "label": _("BOQ Value"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "approved_ipcs",
            "label": _("Approved IPCs"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "pending_ipcs",
            "label": _("Pending IPCs"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "received_amount",
            "label": _("Received"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "pending_receipt",
            "label": _("Pending Receipt"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "project_costs",
            "label": _("Project Costs"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "net_value",
            "label": _("Net Value"),
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "fieldname": "execution_percent",
            "label": _("Execution %"),
            "fieldtype": "Percent",
            "width": 100
        },
        {
            "fieldname": "status",
            "label": _("Status"),
            "fieldtype": "Data",
            "width": 100
        }
    ]

def get_data(filters):
    """Get project financial data"""
    
    conditions = []
    if filters.get("project"):
        conditions.append(f"p.name = '{filters.get('project')}'")
    if filters.get("contract"):
        conditions.append(f"p.construction_contract = '{filters.get('contract')}'")
    if filters.get("status"):
        conditions.append(f"p.status = '{filters.get('status')}'")
    
    where_clause = " AND ".join(conditions) if conditions else "1=1"
    
    query = f"""
        SELECT 
            p.name as project,
            p.project_name,
            p.construction_contract as contract,
            p.contract_value,
            p.total_boq_value,
            p.approved_ipcs_value as approved_ipcs,
            p.pending_ipcs_value as pending_ipcs,
            p.received_amount,
            p.pending_receipt,
            p.total_project_costs as project_costs,
            p.net_project_value as net_value,
            p.execution_percentage as execution_percent,
            p.status
        FROM `tabProject` p
        WHERE {where_clause}
            AND p.construction_contract IS NOT NULL
            AND p.construction_contract != ''
        ORDER BY p.name
    """
    
    data = frappe.db.sql(query, as_dict=1)
    
    return data


def get_chart_data(data):
    """Generate chart data"""
    if not data:
        return None
    
    labels = [d.get("project_name") for d in data]
    contract_values = [flt(d.get("contract_value")) for d in data]
    approved_ipcs = [flt(d.get("approved_ipcs")) for d in data]
    project_costs = [flt(d.get("project_costs")) for d in data]
    
    return {
        "data": {
            "labels": labels,
            "datasets": [
                {
                    "name": _("Contract Value"),
                    "values": contract_values
                },
                {
                    "name": _("Approved IPCs"),
                    "values": approved_ipcs
                },
                {
                    "name": _("Project Costs"),
                    "values": project_costs
                }
            ]
        },
        "type": "bar",
        "colors": ["#4CAF50", "#2196F3", "#FF9800"]
    }
