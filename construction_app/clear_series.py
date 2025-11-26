"""حذف جميع سلاسل الترقيم"""
import frappe

def clear():
    """حذف جميع سلاسل الترقيم للعقود"""
    
    # Delete all series
    result = frappe.db.sql("""
        DELETE FROM `tabSeries` 
        WHERE name LIKE 'CON-%'
    """)
    
    frappe.db.commit()
    
    print("✅ تم حذف جميع سلاسل CON")
    
    # Show remaining series
    series = frappe.db.sql("""
        SELECT name, current 
        FROM `tabSeries`
        WHERE name LIKE 'CON%'
    """, as_dict=1)
    
    if series:
        print(f"\n⚠️  لا تزال هناك {len(series)} سلسلة:")
        for s in series:
            print(f"  {s.name}: {s.current}")
    else:
        print("\n✅ لا توجد سلاسل CON في قاعدة البيانات")
        print("العقد التالي سيكون: CON-2025-00001")
    
    return "تم"
