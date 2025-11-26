"""
عرض نظام الترقيم الحالي لجميع المستندات
Run: bench --site telal.erp.com.ly execute construction_app.show_naming.show
"""
import frappe
import json
from frappe.utils import get_url

def show():
    """عرض نظام الترقيم لجميع المستندات"""
    
    doctypes = [
        'Construction Contract',
        'BOQ',
        'Interim Certificate',
        'Measurement Book Entry',
        'Mobilization Advance',
        'Variation Order',
        'Project Cost Entry'
    ]
    
    print("\n" + "="*80)
    print("نظام الترقيم التلقائي للمستندات")
    print("="*80 + "\n")
    
    for doctype in doctypes:
        try:
            meta = frappe.get_meta(doctype)
            autoname = meta.autoname or "لا يوجد"
            
            # Get last document
            last_doc = frappe.db.get_list(
                doctype,
                fields=['name'],
                order_by='creation desc',
                limit=1
            )
            
            last_name = last_doc[0].name if last_doc else "لا توجد مستندات"
            
            # Get count
            count = frappe.db.count(doctype)
            
            print(f"📄 {doctype}")
            print(f"   الترقيم: {autoname}")
            print(f"   آخر مستند: {last_name}")
            print(f"   العدد الكلي: {count}")
            print()
            
        except Exception as e:
            print(f"❌ {doctype}: {str(e)}\n")
    
    print("="*80)
    print("\nأمثلة على الترقيم:")
    print("-" * 80)
    print("CON-2025-00001  → عقد الإنشاءات")
    print("BOQ-2025-00001  → مقايسة الكميات")
    print("IPC-2025-00001  → المستخلص")
    print("MB-2025-00001   → سجل القياسات")
    print("MA-2025-00001   → سلفة الجاهزية")
    print("VO-2025-00001   → أمر التغيير")
    print("="*80 + "\n")
    
    return "تم العرض بنجاح"
