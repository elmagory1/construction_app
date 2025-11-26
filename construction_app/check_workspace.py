"""Check workspace for Progress Billing references"""
import frappe

def check():
    try:
        ws = frappe.get_doc('Workspace', 'Construction Management')
        print(f'✅ Workspace found: {ws.name}')
        print(f'   Links: {len(ws.links)}')
        print(f'   Shortcuts: {len(ws.shortcuts)}')
        
        # Check for Progress Billing in links
        pb_links = [link for link in ws.links if 'Progress Billing' in str(link.label)]
        if pb_links:
            print(f'❌ Found {len(pb_links)} Progress Billing links:')
            for link in pb_links:
                print(f'   - {link.label}')
        else:
            print('✅ No Progress Billing links found')
        
        # Check for Progress Billing in shortcuts
        pb_shortcuts = [s for s in ws.shortcuts if 'Progress Billing' in str(s.label)]
        if pb_shortcuts:
            print(f'❌ Found {len(pb_shortcuts)} Progress Billing shortcuts:')
            for s in pb_shortcuts:
                print(f'   - {s.label}')
        else:
            print('✅ No Progress Billing shortcuts found')
            
        return "Check complete"
    except Exception as e:
        print(f'❌ Error: {e}')
        return str(e)
