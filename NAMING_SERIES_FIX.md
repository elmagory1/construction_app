# إصلاح مشكلة naming_series

## المشكلة
```
❌ يجب أن يكون اسم الحقل المسمى naming_series موجودًا لتمكين التسمية التلقائية
```

## السبب
كان نظام الترقيم مضبوط على `format:CON-{YYYY}-{#####}` لكن لم يكن هناك حقل `naming_series` في DocType.

## الحل المنفذ

### 1. تغيير autoname ✅
```json
// قبل
"autoname": "format:CON-{YYYY}-{#####}"

// بعد
"autoname": "naming_series:"
```

### 2. إضافة حقل naming_series ✅
```json
{
  "fieldname": "naming_series",
  "fieldtype": "Select",
  "label": "Series",
  "options": "CON-.YYYY.-.#####",
  "default": "CON-.YYYY.-.#####",
  "reqd": 1
}
```

### 3. تشغيل migrate ✅
```bash
bench --site telal.erp.com.ly migrate
```

### 4. إعادة تشغيل bench ✅
```bash
bench restart
```

### 5. الاختبار ✅
```bash
bench --site telal.erp.com.ly execute construction_app.test_new_naming.test
```

## النتيجة

### ✅ نظام الترقيم يعمل بشكل صحيح!

```
📋 DocType: Construction Contract
   autoname: naming_series:

✅ حقل naming_series:
   Label: Series
   Type: Select
   Options: CON-.YYYY.-.#####
   Default: CON-.YYYY.-.#####
   Required: 1

🎉 العقد التجريبي: CON-2025-00001
```

## الفرق بين النظامين

### النظام القديم (format)
```json
"autoname": "format:CON-{YYYY}-{#####}"
```
- **المميزات**: بسيط ومباشر
- **العيوب**: لا يسمح بتغيير النمط، يحتاج naming_series field

### النظام الجديد (naming_series)
```json
"autoname": "naming_series:"
```
- **المميزات**: 
  - مرن - يمكن إضافة أنماط متعددة
  - يظهر للمستخدم في النموذج
  - متوافق مع Frappe standards
- **العيوب**: يحتاج حقل إضافي

## كيفية استخدام النظام الجديد

### من الواجهة

1. اذهب إلى **Construction Management** → **Construction Contract**
2. اضغط **New**
3. **سيظهر حقل Series** في الأعلى (مخفي أو تلقائي)
4. املأ باقي البيانات:
   - Contract Name
   - Project (إلزامي)
   - Customer (إلزامي)
   - Contract Value
   - Start Date (إلزامي)
   - End Date (إلزامي)
5. **احفظ**
6. سيظهر الرقم: `CON-2025-00001` ✨

### إضافة أنماط ترقيم إضافية (اختياري)

يمكنك إضافة أنماط متعددة في حقل options:

```json
{
  "options": "CON-.YYYY.-.#####\nCON-PRJ-.YYYY.-.#####\nCON-GOV-.YYYY.-.#####"
}
```

هذا سيسمح للمستخدم باختيار:
- `CON-2025-00001` (عادي)
- `CON-PRJ-2025-00001` (للمشاريع)
- `CON-GOV-2025-00001` (للحكومة)

## تطبيق نفس الحل على DocTypes الأخرى

إذا واجهت نفس المشكلة مع BOQ أو IPC، نفذ نفس الخطوات:

### BOQ
```json
{
  "autoname": "naming_series:",
  "fields": [
    {
      "fieldname": "naming_series",
      "fieldtype": "Select",
      "options": "BOQ-.YYYY.-.#####",
      "default": "BOQ-.YYYY.-.#####",
      "reqd": 1
    }
  ]
}
```

### Interim Certificate (IPC)
```json
{
  "autoname": "naming_series:",
  "fields": [
    {
      "fieldname": "naming_series",
      "fieldtype": "Select",
      "options": "IPC-.YYYY.-.#####",
      "default": "IPC-.YYYY.-.#####",
      "reqd": 1
    }
  ]
}
```

## الملفات المعدلة

1. **construction_contract.json**
   - تغيير autoname
   - إضافة حقل naming_series

## السكريبتات المساعدة

### test_new_naming.py

```bash
# اختبار النظام
bench --site telal.erp.com.ly execute construction_app.test_new_naming.test

# عرض معلومات الترقيم
bench --site telal.erp.com.ly execute construction_app.test_new_naming.show_naming_info
```

## التحقق النهائي

```bash
# 1. عرض معلومات الترقيم
bench --site telal.erp.com.ly execute construction_app.test_new_naming.show_naming_info

# 2. اختبار إنشاء عقد
bench --site telal.erp.com.ly execute construction_app.test_new_naming.test

# 3. فحص العقود
bench --site telal.erp.com.ly execute construction_app.check_contracts.check
```

## الحالة النهائية

```
✅ حقل naming_series موجود
✅ autoname: naming_series:
✅ النمط: CON-.YYYY.-.#####
✅ الاختبار: نجح
✅ العقد التالي: CON-2025-00001
```

## ملاحظات مهمة

### ✅ افعل
1. **استخدم naming_series** للمرونة
2. **اختبر على موقع تجريبي** أولاً
3. **خذ نسخة احتياطية** قبل التعديل

### ❌ لا تفعل
1. **لا تغير autoname** بعد إنشاء مستندات
2. **لا تحذف حقل naming_series** بعد التفعيل
3. **لا تعدل options** بشكل عشوائي

## التاريخ

- **التاريخ**: 2025-11-21
- **الموقع**: telal.erp.com.ly
- **المشكلة**: حقل naming_series مفقود
- **الحل**: إضافة الحقل وتغيير autoname
- **الحالة**: ✅ محلول ويعمل بشكل صحيح

---

## 🎉 النظام جاهز!

يمكنك الآن إنشاء عقود جديدة بترقيم صحيح:

```
CON-2025-00001
CON-2025-00002
CON-2025-00003
...
```

**ملاحظة**: تأكد من ملء جميع الحقول المطلوبة عند إنشاء العقد!
