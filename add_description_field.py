#!/usr/bin/env python3
"""
إضافة حقل وصف قابل للطي داخل كل DocType
"""
import json
import os

# Define DocTypes and their descriptions
DOCTYPES_INFO = {
    'construction_contract': {
        'path': 'construction_app/construction_app/construction_management/doctype/construction_contract/construction_contract.json',
        'description': '''<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; border-radius: 10px; color: white; margin-bottom: 15px;">
    <h3 style="margin: 0 0 10px 0; color: white;">📄 عقد الإنشاءات</h3>
    <p style="margin: 0; line-height: 1.6;">يستخدم لإدارة العقود مع العملاء، يحتوي على تفاصيل العقد، القيمة، التواريخ، والشروط المالية.</p>
    <hr style="border: none; border-top: 1px solid rgba(255,255,255,0.3); margin: 10px 0;">
    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">💡 <strong>نصيحة:</strong> تأكد من ملء جميع الحقول المطلوبة قبل الحفظ</p>
</div>'''
    },
    'boq': {
        'path': 'construction_app/construction_app/construction_management/doctype/boq/boq.json',
        'description': '''<div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 20px; border-radius: 10px; color: white; margin-bottom: 15px;">
    <h3 style="margin: 0 0 10px 0; color: white;">📋 مقايسة الكميات (BOQ)</h3>
    <p style="margin: 0; line-height: 1.6;">قائمة تفصيلية بجميع بنود العمل والكميات والأسعار المطلوبة لتنفيذ المشروع.</p>
    <hr style="border: none; border-top: 1px solid rgba(255,255,255,0.3); margin: 10px 0;">
    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">💡 <strong>نصيحة:</strong> يمكنك استيراد البنود من Excel باستخدام زر "Import from Excel"</p>
</div>'''
    },
    'interim_certificate': {
        'path': 'construction_app/construction_app/construction_management/doctype/interim_certificate/interim_certificate.json',
        'description': '''<div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 20px; border-radius: 10px; color: white; margin-bottom: 15px;">
    <h3 style="margin: 0 0 10px 0; color: white;">💰 المستخلص (IPC)</h3>
    <p style="margin: 0; line-height: 1.6;">شهادة دفع مؤقتة تصدر بناءً على الأعمال المنفذة خلال فترة معينة، تستخدم لطلب الدفعات من العميل.</p>
    <hr style="border: none; border-top: 1px solid rgba(255,255,255,0.3); margin: 10px 0;">
    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">💡 <strong>نصيحة:</strong> اضغط "Get BOQ Items" لجلب بنود المقايسة تلقائياً</p>
</div>'''
    },
    'measurement_book_entry': {
        'path': 'construction_app/construction_app/construction_management/doctype/measurement_book_entry/measurement_book_entry.json',
        'description': '''<div style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); padding: 20px; border-radius: 10px; color: white; margin-bottom: 15px;">
    <h3 style="margin: 0 0 10px 0; color: white;">📏 سجل القياسات الميدانية</h3>
    <p style="margin: 0; line-height: 1.6;">يستخدم لتسجيل الكميات المنفذة فعلياً في الموقع، مع إمكانية إرفاق صور إثبات.</p>
    <hr style="border: none; border-top: 1px solid rgba(255,255,255,0.3); margin: 10px 0;">
    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">💡 <strong>نصيحة:</strong> أرفق صور واضحة للأعمال المنفذة كإثبات</p>
</div>'''
    },
    'mobilization_advance': {
        'path': 'construction_app/construction_app/construction_management/doctype/mobilization_advance/mobilization_advance.json',
        'description': '''<div style="background: linear-gradient(135deg, #30cfd0 0%, #330867 100%); padding: 20px; border-radius: 10px; color: white; margin-bottom: 15px;">
    <h3 style="margin: 0 0 10px 0; color: white;">💵 سلفة الجاهزية</h3>
    <p style="margin: 0; line-height: 1.6;">دفعة مقدمة تُصرف للمقاول في بداية المشروع لتغطية تكاليف التجهيز والتحضير، يتم استردادها من المستخلصات.</p>
    <hr style="border: none; border-top: 1px solid rgba(255,255,255,0.3); margin: 10px 0;">
    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">💡 <strong>نصيحة:</strong> حدد نسبة الاسترداد الشهرية بدقة</p>
</div>'''
    },
    'variation_order': {
        'path': 'construction_app/construction_app/construction_management/doctype/variation_order/variation_order.json',
        'description': '''<div style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); padding: 20px; border-radius: 10px; color: #333; margin-bottom: 15px;">
    <h3 style="margin: 0 0 10px 0; color: #333;">🔄 أمر التغيير</h3>
    <p style="margin: 0; line-height: 1.6;">يستخدم لتوثيق أي تعديلات على نطاق العمل الأصلي، سواء بالإضافة أو الحذف أو تغيير الأسعار.</p>
    <hr style="border: none; border-top: 1px solid rgba(0,0,0,0.1); margin: 10px 0;">
    <p style="margin: 0; font-size: 0.9em; opacity: 0.8;">💡 <strong>نصيحة:</strong> وثّق سبب التغيير بوضوح للرجوع إليه لاحقاً</p>
</div>'''
    },
    'project_cost_entry': {
        'path': 'construction_app/construction_app/construction_management/doctype/project_cost_entry/project_cost_entry.json',
        'description': '''<div style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); padding: 20px; border-radius: 10px; color: #333; margin-bottom: 15px;">
    <h3 style="margin: 0 0 10px 0; color: #333;">💸 قيد مصاريف المشروع</h3>
    <p style="margin: 0; line-height: 1.6;">يستخدم لتسجيل جميع المصاريف المرتبطة بالمشروع مثل تكاليف العطاءات، أتعاب الاستشاريين، والعمولات.</p>
    <hr style="border: none; border-top: 1px solid rgba(0,0,0,0.1); margin: 10px 0;">
    <p style="margin: 0; font-size: 0.9em; opacity: 0.8;">💡 <strong>نصيحة:</strong> صنّف المصاريف حسب النوع لسهولة التتبع</p>
</div>'''
    }
}

def update_doctype_with_field(doctype_name, config):
    """Update a single DocType with description field"""
    
    base_path = '/home/erpnext/frappe-bench/apps'
    file_path = os.path.join(base_path, config['path'])
    
    print(f"\n{'='*80}")
    print(f"تحديث: {doctype_name}")
    print(f"{'='*80}")
    
    try:
        # Read JSON file
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Check if description field already exists
        has_desc_field = False
        for field in data.get('fields', []):
            if field.get('fieldname') == 'document_description':
                has_desc_field = True
                print(f"⚠️  حقل document_description موجود بالفعل، سيتم تحديثه")
                # Update existing field
                field['options'] = config['description']
                break
        
        # Add description field if not exists
        if not has_desc_field:
            desc_field = {
                "fieldname": "document_description",
                "fieldtype": "HTML",
                "label": "وصف المستند",
                "options": config['description'],
                "collapsible": 1,
                "collapsible_depends_on": "eval:doc.__islocal != 1"
            }
            
            # Insert at the beginning of fields (after naming_series if exists)
            insert_index = 0
            if data['fields'] and data['fields'][0].get('fieldname') == 'naming_series':
                insert_index = 1
            
            data['fields'].insert(insert_index, desc_field)
            
            # Add to field_order at the beginning
            if 'field_order' in data:
                if 'naming_series' in data['field_order']:
                    # Insert after naming_series
                    ns_index = data['field_order'].index('naming_series')
                    data['field_order'].insert(ns_index + 1, 'document_description')
                else:
                    data['field_order'].insert(0, 'document_description')
            
            print(f"✅ تم إضافة حقل document_description")
        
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
    print("إضافة حقل وصف قابل للطي لجميع DocTypes")
    print("="*80)
    
    success_count = 0
    fail_count = 0
    
    for doctype_name, config in DOCTYPES_INFO.items():
        if update_doctype_with_field(doctype_name, config):
            success_count += 1
        else:
            fail_count += 1
    
    print("\n" + "="*80)
    print("الملخص")
    print("="*80)
    print(f"✅ نجح: {success_count}")
    print(f"❌ فشل: {fail_count}")
    print(f"📊 الإجمالي: {len(DOCTYPES_INFO)}")
    
    if fail_count == 0:
        print("\n🎉 تم تحديث جميع DocTypes بنجاح!")
        print("\nالخطوات التالية:")
        print("1. bench --site telal.erp.com.ly migrate")
        print("2. bench restart")
        print("3. افتح أي مستند - سيظهر الوصف في البداية")
        print("4. الوصف مخفي افتراضياً، اضغط عليه لإظهاره")
    
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
