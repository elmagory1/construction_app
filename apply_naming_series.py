#!/usr/bin/env python3
"""
تطبيق naming_series على جميع DocTypes الرئيسية
"""
import json
import os

# Define DocTypes and their naming patterns
DOCTYPES = {
    'boq': {
        'path': 'construction_app/construction_app/construction_management/doctype/boq/boq.json',
        'series': 'BOQ-.YYYY.-.#####',
        'label': 'BOQ Series'
    },
    'interim_certificate': {
        'path': 'construction_app/construction_app/construction_management/doctype/interim_certificate/interim_certificate.json',
        'series': 'IPC-.YYYY.-.#####',
        'label': 'IPC Series'
    },
    'measurement_book_entry': {
        'path': 'construction_app/construction_app/construction_management/doctype/measurement_book_entry/measurement_book_entry.json',
        'series': 'MB-.YYYY.-.#####',
        'label': 'MB Series'
    },
    'mobilization_advance': {
        'path': 'construction_app/construction_app/construction_management/doctype/mobilization_advance/mobilization_advance.json',
        'series': 'MA-.YYYY.-.#####',
        'label': 'MA Series'
    },
    'variation_order': {
        'path': 'construction_app/construction_app/construction_management/doctype/variation_order/variation_order.json',
        'series': 'VO-.YYYY.-.#####',
        'label': 'VO Series'
    },
    'project_cost_entry': {
        'path': 'construction_app/construction_app/construction_management/doctype/project_cost_entry/project_cost_entry.json',
        'series': 'PCE-.YYYY.-.#####',
        'label': 'Cost Entry Series'
    }
}

def update_doctype(doctype_name, config):
    """Update a single DocType"""
    
    base_path = '/home/erpnext/frappe-bench/apps'
    file_path = os.path.join(base_path, config['path'])
    
    print(f"\n{'='*80}")
    print(f"تحديث: {doctype_name}")
    print(f"{'='*80}")
    
    try:
        # Read JSON file
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Check current autoname
        current_autoname = data.get('autoname', '')
        print(f"الترقيم الحالي: {current_autoname}")
        
        # Update autoname
        data['autoname'] = 'naming_series:'
        print(f"الترقيم الجديد: naming_series:")
        
        # Check if naming_series field exists
        has_naming_field = False
        for field in data.get('fields', []):
            if field.get('fieldname') == 'naming_series':
                has_naming_field = True
                print(f"✅ حقل naming_series موجود بالفعل")
                break
        
        # Add naming_series field if not exists
        if not has_naming_field:
            naming_field = {
                "fieldname": "naming_series",
                "fieldtype": "Select",
                "label": config['label'],
                "options": config['series'],
                "default": config['series'],
                "reqd": 1
            }
            
            # Insert at the beginning of fields
            data['fields'].insert(0, naming_field)
            
            # Add to field_order at the beginning
            if 'field_order' in data:
                if 'naming_series' not in data['field_order']:
                    data['field_order'].insert(0, 'naming_series')
            
            print(f"✅ تم إضافة حقل naming_series")
            print(f"   النمط: {config['series']}")
        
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
    print("تطبيق naming_series على جميع DocTypes")
    print("="*80)
    
    success_count = 0
    fail_count = 0
    
    for doctype_name, config in DOCTYPES.items():
        if update_doctype(doctype_name, config):
            success_count += 1
        else:
            fail_count += 1
    
    print("\n" + "="*80)
    print("الملخص")
    print("="*80)
    print(f"✅ نجح: {success_count}")
    print(f"❌ فشل: {fail_count}")
    print(f"📊 الإجمالي: {len(DOCTYPES)}")
    
    if fail_count == 0:
        print("\n🎉 تم تحديث جميع DocTypes بنجاح!")
        print("\nالخطوات التالية:")
        print("1. bench --site telal.erp.com.ly migrate")
        print("2. bench restart")
    
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
