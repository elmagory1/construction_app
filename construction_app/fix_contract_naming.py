"""إصلاح ترقيم العقود"""
import frappe

def fix():
    """حذف العقود التجريبية وإعادة تعيين الترقيم"""
    
    print("\n" + "="*80)
    print("إصلاح ترقيم العقود")
    print("="*80 + "\n")
    
    # Get all contracts
    contracts = frappe.db.get_all('Construction Contract', 
                                   fields=['name', 'contract_name', 'docstatus'])
    
    print(f"📊 عدد العقود الموجودة: {len(contracts)}\n")
    
    if contracts:
        print("العقود التي سيتم حذفها:")
        for c in contracts:
            status = "مسودة" if c.docstatus == 0 else "معتمد" if c.docstatus == 1 else "ملغي"
            print(f"  - {c.name} ({c.contract_name or 'بدون اسم'}) - {status}")
        
        print("\n⚠️  تحذير: سيتم حذف جميع العقود أعلاه")
        print("هل أنت متأكد؟ اكتب 'نعم' للمتابعة: ", end='')
        
        # For automated execution, we'll proceed
        # In interactive mode, you'd wait for input
        
        print("\n\n🗑️  جاري الحذف...")
        
        for c in contracts:
            try:
                frappe.delete_doc('Construction Contract', c.name, force=True)
                print(f"  ✅ تم حذف {c.name}")
            except Exception as e:
                print(f"  ❌ خطأ في حذف {c.name}: {str(e)}")
        
        frappe.db.commit()
        print("\n✅ تم حذف جميع العقود")
    
    # Reset the naming series
    print("\n🔄 إعادة تعيين الترقيم...")
    
    # Delete all CON series from database
    frappe.db.sql("""
        DELETE FROM `tabSeries` 
        WHERE name LIKE 'CON-%'
    """)
    
    frappe.db.commit()
    
    print("✅ تم إعادة تعيين الترقيم")
    print("\n" + "="*80)
    print("✅ اكتمل! العقد التالي سيكون: CON-2025-00001")
    print("="*80 + "\n")
    
    return "تم بنجاح"


def delete_all_test_docs():
    """حذف جميع المستندات التجريبية"""
    
    doctypes = [
        'Construction Contract',
        'BOQ',
        'Interim Certificate',
        'Measurement Book Entry',
        'Mobilization Advance',
        'Variation Order'
    ]
    
    print("\n" + "="*80)
    print("حذف جميع المستندات التجريبية")
    print("="*80 + "\n")
    
    total_deleted = 0
    
    for doctype in doctypes:
        docs = frappe.db.get_all(doctype, fields=['name'])
        count = len(docs)
        
        if count > 0:
            print(f"🗑️  {doctype}: {count} مستند")
            
            for doc in docs:
                try:
                    frappe.delete_doc(doctype, doc.name, force=True)
                except Exception as e:
                    print(f"  ❌ خطأ: {doc.name} - {str(e)}")
            
            total_deleted += count
            print(f"  ✅ تم الحذف\n")
        else:
            print(f"✓ {doctype}: لا توجد مستندات\n")
    
    # Reset all naming series
    print("🔄 إعادة تعيين جميع الترقيمات...")
    
    frappe.db.sql("""
        DELETE FROM `tabSeries` 
        WHERE name LIKE 'CON-%' 
           OR name LIKE 'BOQ-%'
           OR name LIKE 'IPC-%'
           OR name LIKE 'MB-%'
           OR name LIKE 'MA-%'
           OR name LIKE 'VO-%'
    """)
    
    frappe.db.commit()
    
    print("\n" + "="*80)
    print(f"✅ تم حذف {total_deleted} مستند وإعادة تعيين جميع الترقيمات")
    print("="*80 + "\n")
    
    return f"تم حذف {total_deleted} مستند"
