#!/usr/bin/env python3
"""
Quick script to fix BOQ and IPC links
Run: bench --site telal.erp.com.ly console < fix_links.py
"""

import frappe

def fix_links():
    """Fix links for BOQ and Interim Certificate"""
    
    print("\n🔧 Fixing links...")
    
    # Import the function
    from construction_app.custom_links.add_custom_links import add_boq_links, add_interim_certificate_links
    
    # Fix BOQ links
    print("\n1. Fixing BOQ links...")
    add_boq_links()
    
    # Fix IPC links
    print("\n2. Fixing Interim Certificate links...")
    add_interim_certificate_links()
    
    # Commit
    frappe.db.commit()
    
    print("\n✅ Links fixed successfully!")
    print("\nPlease run:")
    print("  bench build --app construction_app")
    print("  bench --site telal.erp.com.ly clear-cache")
    print("  bench restart")

if __name__ == "__main__":
    fix_links()
