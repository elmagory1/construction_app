"""اختبار نظام الترقيم الجديد مع naming_series"""
import frappe
from frappe.utils import nowdate, add_days

def test():
    """اختبار إنشاء عقد بنظام naming_series"""
    
    print("\n" + "="*80)
    print("اختبار نظام الترقيم الجديد")
    print("="*80 + "\n")
    
    try:
        # Check if naming_series field exists
        meta = frappe.get_meta('Construction Contract')
        naming_field = meta.get_field('naming_series')
        
        if naming_field:
            print("✅ حقل naming_series موجود")
            print(f"   Options: {naming_field.options}")
            print(f"   Default: {naming_field.default}\n")
        else:
            print("❌ حقل naming_series غير موجود!\n")
            return "فشل"
        
        # Create test contract
        print("📝 إنشاء عقد تجريبي...")
        
        # First, create a test project and customer if they don't exist
        if not frappe.db.exists("Project", "مشروع تجريبي"):
            project = frappe.new_doc("Project")
            project.project_name = "مشروع تجريبي"
            project.insert(ignore_permissions=True)
            print(f"  ✅ تم إنشاء مشروع: {project.name}")
        else:
            project_name = "مشروع تجريبي"
            print(f"  ✅ استخدام مشروع موجود: {project_name}")
        
        if not frappe.db.exists("Customer", "عميل تجريبي"):
            customer = frappe.new_doc("Customer")
            customer.customer_name = "عميل تجريبي"
            customer.customer_type = "Company"
            customer.insert(ignore_permissions=True)
            print(f"  ✅ تم إنشاء عميل: {customer.name}")
        else:
            customer_name = "عميل تجريبي"
            print(f"  ✅ استخدام عميل موجود: {customer_name}")
        
        # Create contract
        contract = frappe.new_doc('Construction Contract')
        contract.naming_series = "CON-.YYYY.-.#####"
        contract.contract_name = "عقد تجريبي للاختبار"
        contract.project = frappe.db.get_value("Project", {"project_name": "مشروع تجريبي"}, "name")
        contract.customer = frappe.db.get_value("Customer", {"customer_name": "عميل تجريبي"}, "name")
        contract.contract_value = 100000
        contract.currency = "LYD"
        contract.status = "Draft"
        contract.start_date = nowdate()
        contract.end_date = add_days(nowdate(), 365)
        
        contract.insert(ignore_permissions=True)
        
        print(f"\n✅ تم إنشاء العقد بنجاح!")
        print(f"   الرقم: {contract.name}")
        print(f"   الاسم: {contract.contract_name}")
        print(f"   المشروع: {contract.project}")
        print(f"   العميل: {contract.customer}\n")
        
        # Check if naming is correct
        if contract.name.startswith('CON-2025-'):
            number = contract.name.split('-')[-1]
            print("="*80)
            print(f"🎉 نظام الترقيم يعمل بشكل صحيح!")
            print(f"   الرقم: {contract.name}")
            print(f"   النمط: CON-YYYY-#####")
            
            # Delete test contract
            print(f"\n🗑️  حذف العقد التجريبي...")
            frappe.delete_doc('Construction Contract', contract.name, force=True)
            frappe.db.commit()
            print("✅ تم الحذف")
            
            print("\n" + "="*80)
            print(f"✅ العقد التالي سيكون: CON-2025-{int(number):05d}")
            print("="*80 + "\n")
            
            return "نجح الاختبار"
        else:
            print(f"❌ الترقيم غير صحيح: {contract.name}")
            return "فشل الاختبار"
            
    except Exception as e:
        print(f"\n❌ خطأ: {str(e)}")
        import traceback
        traceback.print_exc()
        return str(e)


def show_naming_info():
    """عرض معلومات نظام الترقيم"""
    
    print("\n" + "="*80)
    print("معلومات نظام الترقيم")
    print("="*80 + "\n")
    
    meta = frappe.get_meta('Construction Contract')
    
    print(f"📋 DocType: Construction Contract")
    print(f"   autoname: {meta.autoname}")
    
    naming_field = meta.get_field('naming_series')
    if naming_field:
        print(f"\n✅ حقل naming_series:")
        print(f"   Label: {naming_field.label}")
        print(f"   Type: {naming_field.fieldtype}")
        print(f"   Options: {naming_field.options}")
        print(f"   Default: {naming_field.default}")
        print(f"   Required: {naming_field.reqd}")
    else:
        print("\n❌ حقل naming_series غير موجود")
    
    # Check series in database
    series = frappe.db.sql("""
        SELECT name, current 
        FROM `tabSeries`
        WHERE name LIKE 'CON%'
    """, as_dict=1)
    
    print(f"\n📊 السلاسل في قاعدة البيانات: {len(series)}")
    if series:
        for s in series:
            print(f"   {s.name}: {s.current}")
    else:
        print("   لا توجد سلاسل")
    
    print("\n" + "="*80 + "\n")
    
    return "تم العرض"
