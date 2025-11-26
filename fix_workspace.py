#!/usr/bin/env python3
"""
Script to fix Construction Management Workspace by removing Progress Billing references
"""
import frappe
from frappe.desk.doctype.workspace.workspace import Workspace

def fix_workspace():
    """Delete and recreate Construction Management Workspace"""
    
    frappe.init(site="telal.erp.com.ly")
    frappe.connect()
    
    try:
        # Delete existing workspace if it exists
        if frappe.db.exists("Workspace", "Construction Management"):
            print("Deleting existing workspace...")
            frappe.delete_doc("Workspace", "Construction Management", force=True)
            frappe.db.commit()
            print("✅ Workspace deleted")
        
        # Import the workspace from JSON file
        print("Importing workspace from JSON...")
        import json
        import os
        
        workspace_path = "/home/erpnext/frappe-bench/apps/construction_app/construction_app/construction_management/workspace/construction_management/construction_management.json"
        
        with open(workspace_path, 'r') as f:
            workspace_data = json.load(f)
        
        # Create new workspace
        workspace = frappe.new_doc("Workspace")
        workspace.update(workspace_data)
        workspace.insert(ignore_permissions=True)
        frappe.db.commit()
        
        print(f"✅ Workspace '{workspace.name}' created successfully!")
        print(f"   Access it at: /app/construction-management")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        frappe.db.rollback()
    finally:
        frappe.destroy()

if __name__ == "__main__":
    fix_workspace()
