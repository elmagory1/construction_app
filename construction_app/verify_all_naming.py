"""التحقق من نظام الترقيم لجميع DocTypes"""
import frappe

def verify():
    """التحقق من جميع DocTypes"""
    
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
    print("التحقق من نظام الترقيم لجميع DocTypes")
    print("="*80 + "\n")
    
    all_good = True
    
    for doctype in doctypes:
        try:
            meta = frappe.get_meta(doctype)
            naming_field = meta.get_field('naming_series')
            
            print(f"📋 {doctype}")
            print(f"   autoname: {meta.autoname}")
            
            if naming_field:
                print(f"   ✅ حقل naming_series موجود")
                print(f"      Options: {naming_field.options}")
                print(f"      Default: {naming_field.default}")
            else:
                print(f"   ❌ حقل naming_series غير موجود")
                all_good = False
            
            print()
            
        except Exception as e:
            print(f"❌ {doctype}: خطأ - {str(e)}\n")
            all_good = False
    
    print("="*80)
    if all_good:
        print("✅ جميع DocTypes تحتوي على naming_series بشكل صحيح!")
    else:
        print("⚠️  بعض DocTypes تحتاج إلى تصحيح")
    print("="*80 + "\n")
    
    return "تم التحقق"


def test_all():
    """اختبار إنشاء مستند من كل نوع"""
    
    from frappe.utils import nowdate, add_days
    
    print("\n" + "="*80)
    print("اختبار إنشاء المستندات")
    print("="*80 + "\n")
    
    # Prepare test data
    print("📝 تحضير البيانات التجريبية...")
    
    # Create test project if not exists
    if not frappe.db.exists("Project", "مشروع اختبار"):
        project = frappe.new_doc("Project")
        project.project_name = "مشروع اختبار"
        project.insert(ignore_permissions=True)
        print(f"  ✅ مشروع: {project.name}")
    else:
        project_name = frappe.db.get_value("Project", {"project_name": "مشروع اختبار"}, "name")
        print(f"  ✅ مشروع موجود: {project_name}")
    
    # Create test customer if not exists
    if not frappe.db.exists("Customer", "عميل اختبار"):
        customer = frappe.new_doc("Customer")
        customer.customer_name = "عميل اختبار"
        customer.customer_type = "Company"
        customer.insert(ignore_permissions=True)
        print(f"  ✅ عميل: {customer.name}")
    else:
        customer_name = frappe.db.get_value("Customer", {"customer_name": "عميل اختبار"}, "name")
        print(f"  ✅ عميل موجود: {customer_name}")
    
    print()
    
    results = {}
    
    # Test Construction Contract
    try:
        print("📄 اختبار: Construction Contract")
        contract = frappe.new_doc('Construction Contract')
        contract.naming_series = "CON-.YYYY.-.#####"
        contract.contract_name = "عقد اختبار"
        contract.project = frappe.db.get_value("Project", {"project_name": "مشروع اختبار"}, "name")
        contract.customer = frappe.db.get_value("Customer", {"customer_name": "عميل اختبار"}, "name")
        contract.contract_value = 100000
        contract.currency = "LYD"
        contract.start_date = nowdate()
        contract.end_date = add_days(nowdate(), 365)
        contract.insert(ignore_permissions=True)
        print(f"   ✅ {contract.name}")
        results['Construction Contract'] = contract.name
        frappe.delete_doc('Construction Contract', contract.name, force=True)
    except Exception as e:
        print(f"   ❌ خطأ: {str(e)}")
        results['Construction Contract'] = f"فشل: {str(e)}"
    
    # Test BOQ
    try:
        print("📄 اختبار: BOQ")
        boq = frappe.new_doc('BOQ')
        boq.naming_series = "BOQ-.YYYY.-.#####"
        boq.boq_name = "مقايسة اختبار"
        boq.project = frappe.db.get_value("Project", {"project_name": "مشروع اختبار"}, "name")
        boq.boq_date = nowdate()
        boq.currency = "LYD"
        boq.insert(ignore_permissions=True)
        print(f"   ✅ {boq.name}")
        results['BOQ'] = boq.name
        frappe.delete_doc('BOQ', boq.name, force=True)
    except Exception as e:
        print(f"   ❌ خطأ: {str(e)}")
        results['BOQ'] = f"فشل: {str(e)}"
    
    print("\n" + "="*80)
    print("نتائج الاختبار")
    print("="*80)
    
    for doctype, result in results.items():
        if result.startswith('فشل'):
            print(f"❌ {doctype}: {result}")
        else:
            print(f"✅ {doctype}: {result}")
    
    print("="*80 + "\n")
    
    frappe.db.commit()
    
    return "تم الاختبار"
