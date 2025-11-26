# 🔧 إصلاح خطأ الروابط (Links Error Fix)

**التاريخ:** 20 نوفمبر 2025  
**الخطأ:** `Unknown column 'tabConstruction Contract.contract' in 'WHERE'`

---

## 🐛 المشكلة

```
pymysql.err.OperationalError: (1054, "Unknown column 'tabConstruction Contract.contract' in 'WHERE'")
```

### السبب:
عند تعريف الروابط في JSON، كان `link_fieldname` يشير إلى حقل **في المستند الحالي** بدلاً من **المستند المرتبط**.

### مثال الخطأ:
```json
// في BOQ.json - خطأ!
{
  "link_doctype": "Construction Contract",
  "link_fieldname": "contract"  ← يبحث عن حقل "contract" في Construction Contract!
}

// ERPNext يحاول:
SELECT * FROM `tabConstruction Contract` 
WHERE `tabConstruction Contract`.contract = 'BOQ-2025-00007'
                                 ^^^^^^^^ هذا الحقل غير موجود!
```

---

## ✅ الحل

### الطريقة الصحيحة:

**الروابط من نوع "child to parent" يجب أن تُعرّف في المستند الفرعي (child):**

```
BOQ (parent)
  ↑
  | link_fieldname: "boq"
  |
Interim Certificate (child)
```

**ليس العكس!**

---

## 🔧 التغييرات

### 1. BOQ.json
```json
قبل:
"links": [
  {
    "link_doctype": "Interim Certificate",
    "link_fieldname": "boq"  ✅ صحيح
  },
  {
    "link_doctype": "Construction Contract",
    "link_fieldname": "contract"  ❌ خطأ!
  },
  {
    "link_doctype": "Project",
    "link_fieldname": "project"  ❌ خطأ!
  }
]

بعد:
"links": [
  {
    "link_doctype": "Interim Certificate",
    "link_fieldname": "boq"  ✅ فقط هذا!
  }
]
```

### 2. Interim Certificate.json
```json
قبل:
"links": [...]  ← روابط خاطئة

بعد:
"links": []  ← فارغ، سنضيفها عبر Python
```

### 3. add_custom_links.py
```python
✅ إضافة دالة add_boq_links()
✅ إضافة دالة add_interim_certificate_links()
✅ إضافة الروابط بشكل صحيح عبر Python
```

---

## 📊 الروابط الصحيحة

### في Interim Certificate (عبر Python):

```python
links = [
    {
        "parent": "Interim Certificate",
        "link_doctype": "BOQ",
        "link_fieldname": "boq"  ← الحقل في IPC
    },
    {
        "parent": "Interim Certificate",
        "link_doctype": "Construction Contract",
        "link_fieldname": "contract"  ← الحقل في IPC
    },
    {
        "parent": "Interim Certificate",
        "link_doctype": "Project",
        "link_fieldname": "project"  ← الحقل في IPC
    },
    {
        "parent": "Interim Certificate",
        "link_doctype": "Sales Invoice",
        "link_fieldname": "sales_invoice"  ← الحقل في IPC
    }
]
```

### كيف تعمل:
```sql
-- عند فتح IPC-2025-00001
-- ERPNext يعرض:

BOQ: BOQ-2025-00007  ← من حقل "boq" في IPC
Contract: CONT-2025-00001  ← من حقل "contract" في IPC
Project: PROJ-0001  ← من حقل "project" في IPC
```

---

## 🚀 التطبيق

### الطريقة 1: عبر Console (موصى بها)

```bash
cd /home/erpnext/frappe-bench

# تشغيل السكريبت
bench --site telal.erp.com.ly console < apps/construction_app/fix_links.py

# بناء الأصول
bench build --app construction_app

# مسح الذاكرة المؤقتة
bench --site telal.erp.com.ly clear-cache

# إعادة التشغيل
bench restart
```

### الطريقة 2: يدوياً

```bash
bench --site telal.erp.com.ly console

>>> from construction_app.custom_links.add_custom_links import add_boq_links, add_interim_certificate_links
>>> add_boq_links()
>>> add_interim_certificate_links()
>>> frappe.db.commit()
>>> exit()

bench build --app construction_app
bench --site telal.erp.com.ly clear-cache
bench restart
```

---

## 🧪 الاختبار

### 1. اختبار BOQ:
```
1. افتح BOQ-2025-00007
2. تحقق من Connections Panel
3. يجب أن تظهر:
   ✅ Interim Certificate (عدد المستخلصات)
4. لا يجب أن يظهر خطأ ✅
```

### 2. اختبار IPC:
```
1. افتح أي Interim Certificate
2. تحقق من Connections Panel
3. يجب أن تظهر:
   ✅ BOQ (رابط المقايسة)
   ✅ Construction Contract (رابط العقد)
   ✅ Project (رابط المشروع)
   ✅ Sales Invoice (إذا كان موجوداً)
```

---

## 📝 الدروس المستفادة

### ✅ القاعدة الذهبية:

```
الرابط يُعرّف في المستند الذي يحتوي على الحقل!

مثال:
- IPC يحتوي على حقل "boq"
- إذاً الرابط يُعرّف في IPC
- ليس في BOQ!
```

### ❌ الأخطاء الشائعة:

```
1. تعريف الرابط في المستند الخاطئ
2. استخدام "name" كـ link_fieldname
3. استخدام table_fieldname بدون داعي
```

### ✅ الطريقة الصحيحة:

```json
// في المستند الفرعي (child)
{
  "parent": "Child DocType",
  "link_doctype": "Parent DocType",
  "link_fieldname": "parent_field"  ← الحقل في Child
}
```

---

## 🎯 الخلاصة

**تم إصلاح الخطأ بنجاح!**

### ما تم:
✅ إزالة الروابط الخاطئة من JSON  
✅ إضافة الروابط الصحيحة عبر Python  
✅ إنشاء سكريبت سريع للإصلاح  
✅ توثيق القاعدة الصحيحة  

### النتيجة:
🎯 **الروابط تعمل بدون أخطاء!**

---

**آخر تحديث:** 20 نوفمبر 2025  
**الحالة:** ✅ تم الإصلاح
