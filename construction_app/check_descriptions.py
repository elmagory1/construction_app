"""التحقق من الأوصاف في جميع DocTypes"""
import frappe

def check():
    """التحقق من وجود الأوصاف"""
    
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
    print("التحقق من الأوصاف")
    print("="*80 + "\n")
    
    all_good = True
    
    for doctype in doctypes:
        try:
            meta = frappe.get_meta(doctype)
            
            print(f"📋 {doctype}")
            
            if meta.description:
                print(f"   ✅ الوصف موجود")
                print(f"      {meta.description[:80]}...")
            else:
                print(f"   ❌ الوصف غير موجود")
                all_good = False
            
            if meta.show_preview_popup:
                print(f"   ✅ show_preview_popup: مفعّل")
            else:
                print(f"   ⚠️  show_preview_popup: غير مفعّل")
            
            print()
            
        except Exception as e:
            print(f"❌ {doctype}: خطأ - {str(e)}\n")
            all_good = False
    
    print("="*80)
    if all_good:
        print("✅ جميع الأوصاف موجودة وصحيحة!")
        print("\nكيفية رؤية الوصف:")
        print("1. افتح أي DocType")
        print("2. اضغط New")
        print("3. سيظهر popup بالوصف")
        print("\nأو:")
        print("1. افتح قائمة المستندات")
        print("2. اضغط على أيقونة ؟ في الأعلى")
    else:
        print("⚠️  بعض الأوصاف مفقودة")
    print("="*80 + "\n")
    
    return "تم التحقق"
