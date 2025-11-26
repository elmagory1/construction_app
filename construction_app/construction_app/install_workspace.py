#!/usr/bin/env python3
"""
Script to install Construction Management Workspace
"""
import frappe
from frappe.desk.doctype.workspace.workspace import Workspace

def install_workspace():
    """Create Construction Management Workspace"""
    
    # Check if workspace already exists
    if frappe.db.exists("Workspace", "Construction Management"):
        print("Workspace already exists. Deleting...")
        frappe.delete_doc("Workspace", "Construction Management", force=True)
        frappe.db.commit()
    
    # Create new workspace
    workspace = frappe.new_doc("Workspace")
    workspace.name = "Construction Management"
    workspace.title = "Construction Management"
    workspace.icon = "construction"
    workspace.module = "Construction Management"
    workspace.public = 1
    workspace.sequence_id = 1
    
    # Add shortcuts
    shortcuts = [
        {"label": "Construction Contract", "link_to": "Construction Contract", "type": "DocType", "color": "Blue", "doc_view": "List"},
        {"label": "BOQ", "link_to": "BOQ", "type": "DocType", "color": "Green", "doc_view": "List"},
        {"label": "Measurement Book", "link_to": "Measurement Book Entry", "type": "DocType", "color": "Orange", "doc_view": "List"},
        {"label": "Variation Order", "link_to": "Variation Order", "type": "DocType", "color": "Purple", "doc_view": "List"},
        {"label": "Mobilization Advance", "link_to": "Mobilization Advance", "type": "DocType", "color": "Cyan", "doc_view": "List"},
        {"label": "Projects", "link_to": "Project", "type": "DocType", "color": "Grey", "doc_view": "List"},
        {"label": "Customers", "link_to": "Customer", "type": "DocType", "color": "Pink", "doc_view": "List"}
    ]
    
    for shortcut in shortcuts:
        workspace.append("shortcuts", shortcut)
    
    # Add links
    links = [
        {"label": "Construction Contract", "link_to": "Construction Contract", "link_type": "DocType", "type": "Link"},
        {"label": "BOQ", "link_to": "BOQ", "link_type": "DocType", "type": "Link"},
        {"label": "Variation Order", "link_to": "Variation Order", "link_type": "DocType", "type": "Link"},
        {"label": "Mobilization Advance", "link_to": "Mobilization Advance", "link_type": "DocType", "type": "Link"},
        {"label": "Measurement Book Entry", "link_to": "Measurement Book Entry", "link_type": "DocType", "type": "Link"}
    ]
    
    for link in links:
        workspace.append("links", link)
    
    # Save workspace
    workspace.insert(ignore_permissions=True)
    frappe.db.commit()
    
    print(f"✅ Workspace 'Construction Management' created successfully!")
    print(f"   Access it at: /app/construction-management")

if __name__ == "__main__":
    frappe.init(site="demo.erp.com.ly")
    frappe.connect()
    install_workspace()
    frappe.destroy()
