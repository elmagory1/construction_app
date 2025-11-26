"""
Script to fix Construction Management Workspace
Run with: bench --site telal.erp.com.ly execute construction_app.fix_workspace_simple.fix_workspace
"""
import frappe
import json

def fix_workspace():
    """Delete and recreate Construction Management Workspace"""
    
    # Delete existing workspace if it exists
    if frappe.db.exists("Workspace", "Construction Management"):
        print("Deleting existing workspace...")
        frappe.delete_doc("Workspace", "Construction Management", force=True)
        frappe.db.commit()
        print("✅ Workspace deleted")
    
    # Import the workspace from JSON file
    print("Importing workspace from JSON...")
    
    workspace_path = frappe.get_app_path("construction_app", "construction_app", "construction_management", "workspace", "construction_management", "construction_management.json")
    
    with open(workspace_path, 'r') as f:
        workspace_data = json.load(f)
    
    # Create new workspace
    workspace = frappe.new_doc("Workspace")
    workspace.update(workspace_data)
    workspace.insert(ignore_permissions=True)
    frappe.db.commit()
    
    print(f"✅ Workspace '{workspace.name}' created successfully!")
    print(f"   Access it at: /app/construction-management")
    
    return "Success"
