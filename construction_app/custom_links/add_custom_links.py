# Copyright (c) 2025, Construction App and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def add_construction_contract_links():
    """Add custom links to Construction Contract"""
    
    links = [
        {
            "doctype": "DocType Link",
            "parent": "Construction Contract",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "BOQ & IPCs",
            "link_doctype": "BOQ",
            "link_fieldname": "contract"
        },
        {
            "doctype": "DocType Link",
            "parent": "Construction Contract",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "BOQ & IPCs",
            "link_doctype": "Interim Certificate",
            "link_fieldname": "contract"
        },
        {
            "doctype": "DocType Link",
            "parent": "Construction Contract",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "Related",
            "link_doctype": "Project",
            "link_fieldname": "construction_contract"
        },
        {
            "doctype": "DocType Link",
            "parent": "Construction Contract",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "Costs",
            "link_doctype": "Project Cost Entry",
            "link_fieldname": "contract"
        }
    ]
    
    # Remove existing links
    frappe.db.delete("DocType Link", {
        "parent": "Construction Contract",
        "parenttype": "DocType"
    })
    
    # Add new links
    for link in links:
        if not frappe.db.exists("DocType Link", {
            "parent": link["parent"],
            "link_doctype": link["link_doctype"],
            "link_fieldname": link["link_fieldname"]
        }):
            doc = frappe.get_doc(link)
            doc.insert(ignore_permissions=True)
    
    frappe.db.commit()
    print("✅ Construction Contract links added")


def add_project_links():
    """Add custom links to Project"""
    
    links = [
        {
            "doctype": "DocType Link",
            "parent": "Project",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "Construction",
            "link_doctype": "Construction Contract",
            "link_fieldname": "project"
        },
        {
            "doctype": "DocType Link",
            "parent": "Project",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "Construction",
            "link_doctype": "BOQ",
            "link_fieldname": "project"
        },
        {
            "doctype": "DocType Link",
            "parent": "Project",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "Construction",
            "link_doctype": "Interim Certificate",
            "link_fieldname": "project"
        },
        {
            "doctype": "DocType Link",
            "parent": "Project",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "Costs",
            "link_doctype": "Project Cost Entry",
            "link_fieldname": "project"
        }
    ]
    
    # Remove existing construction links
    frappe.db.delete("DocType Link", {
        "parent": "Project",
        "parenttype": "DocType",
        "link_doctype": ["in", ["Construction Contract", "BOQ", "Interim Certificate", "Project Cost Entry"]]
    })
    
    # Add new links
    for link in links:
        if not frappe.db.exists("DocType Link", {
            "parent": link["parent"],
            "link_doctype": link["link_doctype"],
            "link_fieldname": link["link_fieldname"]
        }):
            doc = frappe.get_doc(link)
            doc.insert(ignore_permissions=True)
    
    frappe.db.commit()
    print("✅ Project links added")


def add_boq_links():
    """Add custom links to BOQ"""
    
    # Remove existing links
    frappe.db.delete("DocType Link", {
        "parent": "BOQ",
        "parenttype": "DocType"
    })
    
    # Only add IPC link (others will be added via custom_links)
    # The IPC link is already in JSON, no need to add here
    
    frappe.db.commit()
    print("✅ BOQ links configured")


def add_interim_certificate_links():
    """Add custom links to Interim Certificate"""
    
    links = [
        {
            "doctype": "DocType Link",
            "parent": "Interim Certificate",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "مرتبط",
            "link_doctype": "BOQ",
            "link_fieldname": "boq"
        },
        {
            "doctype": "DocType Link",
            "parent": "Interim Certificate",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "مرتبط",
            "link_doctype": "Construction Contract",
            "link_fieldname": "contract"
        },
        {
            "doctype": "DocType Link",
            "parent": "Interim Certificate",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "مرتبط",
            "link_doctype": "Project",
            "link_fieldname": "project"
        },
        {
            "doctype": "DocType Link",
            "parent": "Interim Certificate",
            "parentfield": "links",
            "parenttype": "DocType",
            "group": "المحاسبة",
            "link_doctype": "Sales Invoice",
            "link_fieldname": "sales_invoice"
        }
    ]
    
    # Remove existing links
    frappe.db.delete("DocType Link", {
        "parent": "Interim Certificate",
        "parenttype": "DocType"
    })
    
    # Add new links
    for link in links:
        if not frappe.db.exists("DocType Link", {
            "parent": link["parent"],
            "link_doctype": link["link_doctype"],
            "link_fieldname": link["link_fieldname"]
        }):
            doc = frappe.get_doc(link)
            doc.insert(ignore_permissions=True)
    
    frappe.db.commit()
    print("✅ Interim Certificate links added")


def add_all_custom_links():
    """Add all custom links"""
    try:
        add_construction_contract_links()
        add_project_links()
        add_boq_links()
        add_interim_certificate_links()
        print("\n✅ All custom links added successfully!")
    except Exception as e:
        print(f"\n❌ Error adding links: {str(e)}")
        frappe.log_error(f"Error adding custom links: {str(e)}")


def execute():
    """Execute on migrate"""
    add_all_custom_links()
