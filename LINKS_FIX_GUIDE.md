# 🔗 دليل إصلاح الروابط (Links)

**التاريخ:** 20 نوفمبر 2025  
**الإصدار:** 2.1.0

---

## 🎯 المشكلة

### قبل الإصلاح:
```
❌ الروابط لا تعمل بشكل صحيح
❌ المشروع مرتبط بالمقايسة لكن لا يظهر العدد
❌ لا يوجد زر سريع لإنشاء مستخلص من المقايسة
❌ link_fieldname خاطئ في التعريف
```

---

## ✅ الحل

### 1. إصلاح روابط BOQ

#### قبل:
```json
{
  "link_doctype": "Construction Contract",
  "link_fieldname": "name",           ← خطأ!
  "table_fieldname": "contract"
}
```

#### بعد:
```json
{
  "link_doctype": "Construction Contract",
  "link_fieldname": "contract"        ← صحيح!
}
```

### المفهوم الصحيح:
- `link_fieldname`: الحقل **في المستند الحالي** (BOQ)
- `link_doctype`: نوع المستند المرتبط
- لا حاجة لـ `table_fieldname` إلا في حالات خاصة

---

## 📊 الروابط المُصلحة

### في BOQ:

```json
"links": [
  {
    "group": "المستخلصات",
    "link_doctype": "Interim Certificate",
    "link_fieldname": "boq"
  },
  {
    "group": "مرتبط",
    "link_doctype": "Construction Contract",
    "link_fieldname": "contract"
  },
  {
    "group": "مرتبط",
    "link_doctype": "Project",
    "link_fieldname": "project"
  }
]
```

### النتيجة:
```
في BOQ Form:
├─ Connections Panel
│   ├─ المستخلصات
│   │   └─ Interim Certificate (3) ← يظهر العدد!
│   └─ مرتبط
│       ├─ Construction Contract (1)
│       └─ Project (1)
```

---

### في Interim Certificate:

```json
"links": [
  {
    "group": "مرتبط",
    "link_doctype": "BOQ",
    "link_fieldname": "boq"
  },
  {
    "group": "مرتبط",
    "link_doctype": "Construction Contract",
    "link_fieldname": "contract"
  },
  {
    "group": "مرتبط",
    "link_doctype": "Project",
    "link_fieldname": "project"
  },
  {
    "group": "المحاسبة",
    "link_doctype": "Sales Invoice",
    "link_fieldname": "sales_invoice"
  }
]
```

### النتيجة:
```
في Interim Certificate Form:
├─ Connections Panel
│   ├─ مرتبط
│   │   ├─ BOQ (1)
│   │   ├─ Construction Contract (1)
│   │   └─ Project (1)
│   └─ المحاسبة
│       └─ Sales Invoice (1)
```

---

## 🆕 ميزة جديدة: إنشاء مستخلص من المقايسة

### الزر الجديد في BOQ:

```javascript
// في BOQ Form (بعد الاعتماد)
Create → Create Interim Certificate
```

### ما يحدث:
```
1. يفتح مستخلص جديد
2. يملأ تلقائياً:
   ├─ BOQ: من المقايسة الحالية
   ├─ Contract: من المقايسة
   ├─ Project: من المقايسة
   ├─ Currency: من المقايسة
   └─ IPC Date: تاريخ اليوم
3. جاهز لإضافة البنود!
```

---

## 🎨 أمثلة عملية

### مثال 1: عرض الروابط في BOQ

```
افتح BOQ-2025-00001:

Connections Panel:
├─ المستخلصات (3)
│   ├─ IPC-2025-00001 ✅
│   ├─ IPC-2025-00002 ✅
│   └─ IPC-2025-00003 ✅
│
└─ مرتبط
    ├─ Construction Contract: CONT-2025-00001 ✅
    └─ Project: PROJ-0001 ✅
```

### مثال 2: إنشاء مستخلص من المقايسة

```
1. افتح BOQ-2025-00001 (معتمد)

2. اضغط Create → Create Interim Certificate

3. يفتح مستخلص جديد:
   ├─ BOQ: BOQ-2025-00001 ✅ (تلقائي)
   ├─ Contract: CONT-2025-00001 ✅ (تلقائي)
   ├─ Project: PROJ-0001 ✅ (تلقائي)
   ├─ Currency: LYD ✅ (تلقائي)
   └─ IPC Date: 2025-11-20 ✅ (تلقائي)

4. اضغط "Get BOQ Items" لجلب البنود

5. أدخل الكميات المنفذة

6. احفظ واعتمد
```

### مثال 3: التنقل بين المستندات

```
من BOQ:
├─ اضغط على رقم المستخلص في Connections
└─ ينقلك مباشرة للمستخلص ✅

من Interim Certificate:
├─ اضغط على رقم المقايسة في Connections
└─ ينقلك مباشرة للمقايسة ✅

من Project:
├─ اضغط على رقم المقايسة
└─ ينقلك للمقايسة ✅
```

---

## 🔧 التفاصيل التقنية

### كيف تعمل الروابط؟

```javascript
// في BOQ
{
  "link_doctype": "Interim Certificate",  // نوع المستند المرتبط
  "link_fieldname": "boq"                 // الحقل في BOQ الذي يحتوي على الرابط
}

// ERPNext يبحث عن:
// جميع Interim Certificates حيث boq = اسم المقايسة الحالية
```

### مثال عملي:

```sql
-- عند فتح BOQ-2025-00001
-- ERPNext ينفذ:

SELECT name, ipc_date, gross_amount
FROM `tabInterim Certificate`
WHERE boq = 'BOQ-2025-00001'
  AND docstatus != 2

-- النتيجة تظهر في Connections Panel
```

---

## 📝 ملاحظات هامة

### ✅ الروابط الصحيحة:

```json
// في BOQ
"link_fieldname": "contract"  ← اسم الحقل في BOQ
"link_fieldname": "project"   ← اسم الحقل في BOQ

// في IPC
"link_fieldname": "boq"       ← اسم الحقل في IPC
"link_fieldname": "contract"  ← اسم الحقل في IPC
```

### ❌ الروابط الخاطئة:

```json
// خطأ شائع:
"link_fieldname": "name"           ← خطأ!
"table_fieldname": "contract"      ← غير ضروري!

// الصحيح:
"link_fieldname": "contract"       ← صحيح!
```

---

## 🚀 التطبيق

```bash
cd /home/erpnext/frappe-bench

# تطبيق التحديثات
bench --site telal.erp.com.ly migrate

# بناء الأصول
bench build --app construction_app

# مسح الذاكرة المؤقتة
bench --site telal.erp.com.ly clear-cache

# إعادة التشغيل
bench restart
```

---

## 🧪 الاختبار

### 1. اختبار الروابط في BOQ:

```
1. افتح مقايسة معتمدة
2. تحقق من Connections Panel
3. يجب أن تظهر:
   ✅ عدد المستخلصات
   ✅ رابط العقد
   ✅ رابط المشروع
```

### 2. اختبار زر إنشاء المستخلص:

```
1. افتح مقايسة معتمدة
2. اضغط Create → Create Interim Certificate
3. تحقق من:
   ✅ BOQ مملوء تلقائياً
   ✅ Contract مملوء تلقائياً
   ✅ Project مملوء تلقائياً
   ✅ Currency مملوء تلقائياً
```

### 3. اختبار التنقل:

```
1. من BOQ، اضغط على رقم مستخلص
2. يجب أن ينقلك للمستخلص ✅
3. من المستخلص، اضغط على رقم المقايسة
4. يجب أن يرجعك للمقايسة ✅
```

---

## 📊 مقارنة: قبل وبعد

### قبل الإصلاح:

```
BOQ Form:
└─ Connections Panel
    └─ (فارغ أو لا يعمل) ❌

المشاكل:
❌ لا تظهر المستخلصات المرتبطة
❌ لا يظهر عدد المستندات
❌ الروابط لا تعمل
❌ لا يوجد زر سريع لإنشاء مستخلص
```

### بعد الإصلاح:

```
BOQ Form:
├─ Connections Panel
│   ├─ المستخلصات (3) ✅
│   │   ├─ IPC-2025-00001
│   │   ├─ IPC-2025-00002
│   │   └─ IPC-2025-00003
│   └─ مرتبط
│       ├─ Construction Contract (1)
│       └─ Project (1)
│
└─ Buttons
    └─ Create → Create Interim Certificate ✅

المزايا:
✅ تظهر جميع المستخلصات المرتبطة
✅ يظهر عدد المستندات
✅ الروابط تعمل بشكل صحيح
✅ زر سريع لإنشاء مستخلص جديد
```

---

## 🎯 الخلاصة

**تم إصلاح الروابط بنجاح!**

### ما تم:
✅ إصلاح `link_fieldname` في BOQ  
✅ إصلاح `link_fieldname` في Interim Certificate  
✅ إضافة زر "Create Interim Certificate" في BOQ  
✅ نسخ تلقائي للبيانات عند إنشاء مستخلص  
✅ ترجمة عربية كاملة  
✅ تجميع منطقي في Connections Panel  

### النتيجة:
🎯 **الروابط الآن تعمل بشكل مثالي والتنقل سهل وسريع!**

---

**آخر تحديث:** 20 نوفمبر 2025  
**الحالة:** ✅ تم الإصلاح والاختبار
