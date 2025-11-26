"""فحص العقود الموجودة"""
import frappe

def check():
    contracts = frappe.db.get_all('Construction Contract', 
                                   fields=['name', 'creation', 'contract_name'], 
                                   order_by='creation')
    
    print(f"\n📊 عدد العقود: {len(contracts)}\n")
    
    if contracts:
        print("العقود الموجودة:")
        print("-" * 80)
        for c in contracts:
            print(f"  {c.name} - {c.contract_name or 'بدون اسم'} - {c.creation}")
    else:
        print("لا توجد عقود")
    
    # Check Series table
    series = frappe.db.sql("""
        SELECT name, current 
        FROM `tabSeries`
        WHERE name LIKE '%CON%' OR name LIKE '%2025%'
    """, as_dict=1)
    
    print(f"\n📈 السلاسل في قاعدة البيانات: {len(series)}\n")
    if series:
        for s in series:
            print(f"  {s.name}: {s.current}")
    
    return f"عدد العقود: {len(contracts)}"
