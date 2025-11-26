#!/usr/bin/env python3
"""
إضافة وصف لجميع DocTypes
"""
import json
import os

# Define DocTypes and their descriptions
DOCTYPES_DESCRIPTIONS = {
    'construction_contract': {
        'path': 'construction_app/construction_app/construction_management/doctype/construction_contract/construction_contract.json',
        'description': 'عقد الإنشاءات - يستخدم لإدارة العقود مع العملاء، يحتوي على تفاصيل العقد، القيمة، التواريخ، والشروط المالية.'
    },
    'boq': {
        'path': 'construction_app/construction_app/construction_management/doctype/boq/boq.json',
        'description': 'مقايسة الكميات (Bill of Quantities) - قائمة تفصيلية بجميع بنود العمل والكميات والأسعار المطلوبة لتنفيذ المشروع.'
    },
    'interim_certificate': {
        'path': 'construction_app/construction_app/construction_management/doctype/interim_certificate/interim_certificate.json',
        'description': 'المستخلص (Interim Payment Certificate) - شهادة دفع مؤقتة تصدر بناءً على الأعمال المنفذة خلال فترة معينة، تستخدم لطلب الدفعات من العميل.'
    },
    'measurement_book_entry': {
        'path': 'construction_app/construction_app/construction_management/doctype/measurement_book_entry/measurement_book_entry.json',
        'description': 'سجل القياسات الميدانية - يستخدم لتسجيل الكميات المنفذة فعلياً في الموقع، مع إمكانية إرفاق صور إثبات.'
    },
    'mobilization_advance': {
        'path': 'construction_app/construction_app/construction_management/doctype/mobilization_advance/mobilization_advance.json',
        'description': 'سلفة الجاهزية - دفعة مقدمة تُصرف للمقاول في بداية المشروع لتغطية تكاليف التجهيز والتحضير، يتم استردادها من المستخلصات.'
    },
    'variation_order': {
        'path': 'construction_app/construction_app/construction_management/doctype/variation_order/variation_order.json',
        'description': 'أمر التغيير - يستخدم لتوثيق أي تعديلات على نطاق العمل الأصلي، سواء بالإضافة أو الحذف أو تغيير الأسعار.'
    },
    'project_cost_entry': {
        'path': 'construction_app/construction_app/construction_management/doctype/project_cost_entry/project_cost_entry.json',
        'description': 'قيد مصاريف المشروع - يستخدم لتسجيل جميع المصاريف المرتبطة بالمشروع مثل تكاليف العطاءات، أتعاب الاستشاريين، والعمولات.'
    }
}

def update_doctype_description(doctype_name, config):
    """Update a single DocType with description"""
    
    base_path = '/home/erpnext/frappe-bench/apps'
    file_path = os.path.join(base_path, config['path'])
    
    print(f"\n{'='*80}")
    print(f"تحديث: {doctype_name}")
    print(f"{'='*80}")
    
    try:
        # Read JSON file
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Add description
        old_description = data.get('description', '')
        data['description'] = config['description']
        
        # Enable show_preview_popup
        data['show_preview_popup'] = 1
        
        print(f"الوصف القديم: {old_description or 'لا يوجد'}")
        print(f"الوصف الجديد: {config['description'][:50]}...")
        print(f"إظهار الوصف: مفعّل")
        
        # Write back to file
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=1, ensure_ascii=False)
        
        print(f"✅ تم التحديث بنجاح")
        return True
        
    except Exception as e:
        print(f"❌ خطأ: {str(e)}")
        return False

def main():
    """Main function"""
    
    print("\n" + "="*80)
    print("إضافة وصف لجميع DocTypes")
    print("="*80)
    
    success_count = 0
    fail_count = 0
    
    for doctype_name, config in DOCTYPES_DESCRIPTIONS.items():
        if update_doctype_description(doctype_name, config):
            success_count += 1
        else:
            fail_count += 1
    
    print("\n" + "="*80)
    print("الملخص")
    print("="*80)
    print(f"✅ نجح: {success_count}")
    print(f"❌ فشل: {fail_count}")
    print(f"📊 الإجمالي: {len(DOCTYPES_DESCRIPTIONS)}")
    
    if fail_count == 0:
        print("\n🎉 تم تحديث جميع DocTypes بنجاح!")
        print("\nالخطوات التالية:")
        print("1. bench --site telal.erp.com.ly migrate")
        print("2. bench restart")
        print("3. افتح أي مستند واضغط على '؟' لرؤية الوصف")
    
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
