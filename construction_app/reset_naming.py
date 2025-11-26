"""
إعادة تعيين الترقيم التلقائي للمستندات
Run: bench --site telal.erp.com.ly execute construction_app.reset_naming.reset_all
"""
import frappe

def reset_all():
    """إعادة تعيين الترقيم لجميع المستندات"""
    
    naming_series = [
        ('Construction Contract', 'CON-2025-'),
        ('BOQ', 'BOQ-2025-'),
        ('Interim Certificate', 'IPC-2025-'),
        ('Measurement Book Entry', 'MB-2025-'),
        ('Mobilization Advance', 'MA-2025-'),
        ('Variation Order', 'VO-2025-'),
    ]
    
    print("\n" + "="*80)
    print("إعادة تعيين الترقيم التلقائي")
    print("="*80 + "\n")
    
    for doctype, prefix in naming_series:
        try:
            # Check if there are any documents
            count = frappe.db.count(doctype)
            
            if count > 0:
                print(f"⚠️  {doctype}: يوجد {count} مستند - لن يتم إعادة التعيين")
                print(f"   (لتجنب تعارض الأرقام مع المستندات الموجودة)\n")
                continue
            
            # Reset the counter in Series table
            series_name = f"{prefix}.#####"
            
            # Delete existing series
            frappe.db.sql("""
                DELETE FROM `tabSeries` 
                WHERE name = %s
            """, (series_name,))
            
            frappe.db.commit()
            
            print(f"✅ {doctype}: تم إعادة تعيين الترقيم")
            print(f"   البادئة: {prefix}")
            print(f"   الرقم التالي: 00001\n")
            
        except Exception as e:
            print(f"❌ {doctype}: خطأ - {str(e)}\n")
    
    print("="*80)
    print("\n✅ تم إعادة التعيين بنجاح!")
    print("المستند التالي سيبدأ من 00001\n")
    
    return "تم بنجاح"


def reset_specific(doctype, prefix):
    """إعادة تعيين ترقيم مستند محدد"""
    
    try:
        # Check if there are any documents
        count = frappe.db.count(doctype)
        
        if count > 0:
            print(f"⚠️  يوجد {count} مستند من نوع {doctype}")
            response = input("هل تريد المتابعة؟ (نعم/لا): ")
            if response.lower() not in ['نعم', 'yes', 'y']:
                print("تم الإلغاء")
                return
        
        # Reset the counter
        series_name = f"{prefix}.#####"
        
        frappe.db.sql("""
            DELETE FROM `tabSeries` 
            WHERE name = %s
        """, (series_name,))
        
        frappe.db.commit()
        
        print(f"✅ تم إعادة تعيين ترقيم {doctype}")
        print(f"الرقم التالي: {prefix}00001")
        
        return "تم بنجاح"
        
    except Exception as e:
        print(f"❌ خطأ: {str(e)}")
        return str(e)


def show_current_series():
    """عرض الترقيم الحالي"""
    
    print("\n" + "="*80)
    print("الترقيم الحالي في قاعدة البيانات")
    print("="*80 + "\n")
    
    series = frappe.db.sql("""
        SELECT name, current 
        FROM `tabSeries`
        WHERE name LIKE 'CON-%' 
           OR name LIKE 'BOQ-%'
           OR name LIKE 'IPC-%'
           OR name LIKE 'MB-%'
           OR name LIKE 'MA-%'
           OR name LIKE 'VO-%'
        ORDER BY name
    """, as_dict=1)
    
    if series:
        for s in series:
            print(f"📊 {s.name}")
            print(f"   الرقم الحالي: {s.current}")
            print(f"   الرقم التالي: {int(s.current) + 1:05d}\n")
    else:
        print("لا توجد سلاسل ترقيم محفوظة\n")
    
    print("="*80 + "\n")
    
    return "تم العرض"
