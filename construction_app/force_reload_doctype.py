"""
إعادة تحميل DocType وإصلاح نظام الترقيم
Run: bench --site telal.erp.com.ly execute construction_app.force_reload_doctype.reload_contract
"""
import frappe
from frappe.modules.import_file import import_file_by_path

def reload_contract():
    """إعادة تحميل Construction Contract DocType"""
    
    print("\n" + "="*80)
    print("إعادة تحميل Construction Contract DocType")
    print("="*80 + "\n")
    
    try:
        # Clear cache
        frappe.clear_cache(doctype='Construction Contract')
        print("✅ تم مسح الذاكرة المؤقتة\n")
        
        # Reload DocType
        frappe.reload_doctype('Construction Contract', force=True)
        print("✅ تم إعادة تحميل DocType\n")
        
        # Check autoname setting
        meta = frappe.get_meta('Construction Contract')
        print(f"📋 إعدادات الترقيم:")
        print(f"   autoname: {meta.autoname}")
        print(f"   allow_rename: {meta.allow_rename}\n")
        
        # Clear all naming series for CON
        print("🔄 إعادة تعيين سلسلة الترقيم...")
        frappe.db.sql("""
            DELETE FROM `tabSeries` 
            WHERE name LIKE 'CON-%'
        """)
        frappe.db.commit()
        print("✅ تم إعادة تعيين سلسلة الترقيم\n")
        
        print("="*80)
        print("✅ اكتمل! جرب إنشاء عقد جديد الآن")
        print("="*80 + "\n")
        
        return "تم بنجاح"
        
    except Exception as e:
        print(f"❌ خطأ: {str(e)}")
        return str(e)


def reload_all_doctypes():
    """إعادة تحميل جميع DocTypes الرئيسية"""
    
    doctypes = [
        'Construction Contract',
        'BOQ',
        'Interim Certificate',
        'Measurement Book Entry',
        'Mobilization Advance',
        'Variation Order'
    ]
    
    print("\n" + "="*80)
    print("إعادة تحميل جميع DocTypes")
    print("="*80 + "\n")
    
    for doctype in doctypes:
        try:
            frappe.clear_cache(doctype=doctype)
            frappe.reload_doctype(doctype, force=True)
            
            meta = frappe.get_meta(doctype)
            print(f"✅ {doctype}")
            print(f"   autoname: {meta.autoname}\n")
            
        except Exception as e:
            print(f"❌ {doctype}: {str(e)}\n")
    
    # Clear all naming series
    print("🔄 إعادة تعيين جميع سلاسل الترقيم...")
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
    print("✅ تم إعادة تعيين جميع السلاسل\n")
    
    print("="*80)
    print("✅ اكتمل!")
    print("="*80 + "\n")
    
    return "تم بنجاح"


def test_naming():
    """اختبار نظام الترقيم"""
    
    print("\n" + "="*80)
    print("اختبار نظام الترقيم")
    print("="*80 + "\n")
    
    try:
        # Create a test contract
        print("📝 إنشاء عقد تجريبي...")
        
        contract = frappe.new_doc('Construction Contract')
        contract.contract_name = "عقد تجريبي للاختبار"
        contract.contract_value = 100000
        contract.currency = "LYD"
        contract.status = "Draft"
        
        # This will trigger autoname
        contract.insert(ignore_permissions=True)
        
        print(f"✅ تم إنشاء العقد: {contract.name}")
        print(f"   الرقم: {contract.name}")
        print(f"   الاسم: {contract.contract_name}\n")
        
        # Delete the test contract
        print("🗑️  حذف العقد التجريبي...")
        frappe.delete_doc('Construction Contract', contract.name, force=True)
        frappe.db.commit()
        print("✅ تم الحذف\n")
        
        # Check if naming worked correctly
        if contract.name.startswith('CON-2025-'):
            number = contract.name.split('-')[-1]
            print("="*80)
            print(f"✅ نظام الترقيم يعمل بشكل صحيح!")
            print(f"   الرقم التالي سيكون: CON-2025-{int(number):05d}")
            print("="*80 + "\n")
            return "نجح الاختبار"
        else:
            print("❌ الترقيم غير صحيح!")
            return "فشل الاختبار"
            
    except Exception as e:
        print(f"❌ خطأ: {str(e)}")
        import traceback
        traceback.print_exc()
        return str(e)
