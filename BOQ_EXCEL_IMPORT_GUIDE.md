# 📊 دليل استيراد BOQ من Excel
# BOQ Excel Import Feature Guide

## ✅ **تم تنفيذ وظيفة استيراد Excel بالكامل!**

---

## 🎯 نظرة عامة

الآن يمكنك استيراد بنود المقايسة (BOQ Items) مباشرة من ملفات Excel (.xlsx أو .csv) بدلاً من إدخالها يدوياً واحداً تلو الآخر.

---

## 🚀 المميزات

### ✅ ما تم إضافته:
1. **وظيفة استيراد كاملة** من Excel/CSV
2. **نموذج Excel جاهز** للتحميل
3. **واجهة سهلة** مع dialog احترافي
4. **رسائل تأكيد** وإشعارات
5. **معالجة أخطاء** شاملة
6. **تحديث تلقائي** للحسابات

---

## 📋 كيفية الاستخدام

### الخطوة 1: افتح BOQ
```
1. اذهب إلى Construction Management → BOQ
2. افتح BOQ موجود أو أنشئ واحد جديد
3. تأكد أن الحالة Draft (لم يتم إرساله بعد)
```

### الخطوة 2: اضغط على زر Import
```
1. اضغط على زر "Import from Excel"
2. سيظهر dialog مع التعليمات
```

### الخطوة 3: حمّل النموذج (اختياري)
```
1. اضغط على "Download Template"
2. سيتم تحميل ملف CSV نموذجي
3. استخدمه كمرجع لتنسيق ملفك
```

### الخطوة 4: حضّر ملف Excel
```
الصف الأول يجب أن يحتوي على:
- Seq No (رقم تسلسلي)
- Item Code (كود البند)
- Description (الوصف)
- UOM (وحدة القياس)
- Quantity (الكمية)
- Unit Rate (سعر الوحدة)
- Estimated Cost (التكلفة التقديرية)
```

### الخطوة 5: ارفع الملف
```
1. اضغط على "Choose File"
2. اختر ملف Excel (.xlsx) أو CSV
3. اضغط "Import"
```

### الخطوة 6: تأكيد النجاح
```
✅ ستظهر رسالة: "Successfully imported X items"
✅ سيتم تحديث الصفحة تلقائياً
✅ ستظهر جميع البنود في الجدول
✅ سيتم حساب الإجماليات تلقائياً
```

---

## 📝 تنسيق الملف

### مثال على ملف Excel صحيح:

| Seq No | Item Code | Description | UOM | Quantity | Unit Rate | Estimated Cost |
|--------|-----------|-------------|-----|----------|-----------|----------------|
| 1 | ITEM-001 | Concrete Work | Cubic Meter | 100 | 250 | 200 |
| 2 | ITEM-002 | Steel Reinforcement | Ton | 50 | 5000 | 4500 |
| 3 | ITEM-003 | Formwork | Square Meter | 200 | 75 | 60 |
| 4 | ITEM-004 | Excavation | Cubic Meter | 150 | 80 | 70 |

### مثال على ملف CSV:
```csv
Seq No,Item Code,Description,UOM,Quantity,Unit Rate,Estimated Cost
1,ITEM-001,Concrete Work,Cubic Meter,100,250,200
2,ITEM-002,Steel Reinforcement,Ton,50,5000,4500
3,ITEM-003,Formwork,Square Meter,200,75,60
4,ITEM-004,Excavation,Cubic Meter,150,80,70
```

---

## 🔧 التفاصيل التقنية

### Python (boq.py)

تم إضافة دالة `import_boq_from_excel()`:

```python
@frappe.whitelist()
def import_boq_from_excel(boq_name, file_url):
    """Import BOQ items from Excel file"""
    - يقرأ ملف Excel
    - يتحقق من التنسيق
    - يحذف البنود القديمة
    - يضيف البنود الجديدة
    - يحفظ BOQ
    - يرجع عدد البنود المستوردة
```

### JavaScript (boq.js)

تم إضافة:
1. **Dialog للاستيراد** مع تعليمات
2. **حقل رفع ملف** (Attach)
3. **زر تحميل النموذج**
4. **معالجة النتائج** والأخطاء

### المكتبات المطلوبة

```python
import openpyxl  # لقراءة ملفات Excel
```

تم إضافة في `requirements.txt`:
```
openpyxl>=3.0.0
```

---

## 📊 الحسابات التلقائية

عند الاستيراد، يتم حساب:

### لكل بند (Item):
```
Total Value = Quantity × Unit Rate
```

### للمقايسة (BOQ):
```
Total Contract Value = مجموع كل (Quantity × Unit Rate)
Total Estimated Cost = مجموع كل Estimated Cost
Estimated Profit = Total Value - Total Cost
Profit % = (Estimated Profit / Total Value) × 100
```

---

## ⚠️ ملاحظات مهمة

### 1. استبدال البنود
```
⚠️ عند الاستيراد، سيتم حذف جميع البنود الموجودة واستبدالها بالبنود الجديدة
💡 احفظ نسخة احتياطية قبل الاستيراد إذا كنت تريد الاحتفاظ بالبنود القديمة
```

### 2. حالة BOQ
```
✅ يمكن الاستيراد فقط عندما تكون الحالة Draft
❌ لا يمكن الاستيراد بعد Submit
```

### 3. التنسيق
```
✅ ملفات مدعومة: .xlsx, .csv
✅ الصف الأول: عناوين الأعمدة
✅ البيانات: من الصف الثاني فصاعداً
```

### 4. القيم الافتراضية
```
- إذا لم يكن Seq No موجود: سيتم توليده تلقائياً
- إذا لم يكن Item Code موجود: ITEM-XXXX
- إذا لم يكن UOM موجود: Nos
- القيم الرقمية الفارغة: 0
```

---

## 🧪 مثال تطبيقي

### السيناريو: استيراد 50 بند BOQ

#### 1. تحضير الملف
```excel
Seq No | Item Code  | Description        | UOM          | Qty | Rate | Est Cost
-------|------------|-------------------|-------------|-----|------|----------
1      | CONC-001   | Foundation Concrete| Cubic Meter | 200 | 280  | 250
2      | STEEL-001  | Reinforcement     | Ton         | 30  | 4800 | 4500
3      | FORM-001   | Formwork          | Sq Meter    | 500 | 85   | 70
...    | ...        | ...               | ...         | ... | ...  | ...
50     | FINISH-010 | Final Touches     | Sq Meter    | 100 | 120  | 100
```

#### 2. الاستيراد
```
1. BOQ → Import from Excel
2. اختيار الملف: BOQ_Project_A.xlsx
3. Import
```

#### 3. النتيجة
```
✅ Successfully imported 50 items
✅ Total Value: 2,500,000
✅ Total Cost: 2,100,000
✅ Profit: 400,000 (16%)
```

---

## 🔍 معالجة الأخطاء

### الخطأ: "File not found"
**السبب:** الملف غير موجود  
**الحل:** تأكد من رفع الملف بشكل صحيح

### الخطأ: "BOQ must be in Draft status"
**السبب:** BOQ تم إرساله بالفعل  
**الحل:** قم بعمل Amend أو أنشئ BOQ جديد

### الخطأ: "Error importing row X"
**السبب:** صف معين يحتوي على بيانات خاطئة  
**الحل:** تحقق من البيانات في الصف X في Excel

### الخطأ: "Invalid file format"
**السبب:** تنسيق الملف غير صحيح  
**الحل:** استخدم النموذج المتوفر كمرجع

---

## 📥 تحميل النموذج

### طريقة 1: من Dialog
```
1. Import from Excel
2. Download Template
```

### طريقة 2: يدوياً
أنشئ ملف CSV بهذا المحتوى:
```csv
Seq No,Item Code,Description,UOM,Quantity,Unit Rate,Estimated Cost
1,ITEM-001,Sample Item 1,Cubic Meter,100,250,200
2,ITEM-002,Sample Item 2,Square Meter,50,150,120
3,ITEM-003,Sample Item 3,Ton,25,500,450
```

---

## 📊 أمثلة على أنواع BOQ

### 1. BOQ مبنى سكني
```csv
Seq,Code,Description,UOM,Qty,Rate,Cost
1,FOUND-001,Foundation Excavation,Cubic Meter,300,85,75
2,CONC-001,Concrete Grade 30,Cubic Meter,250,280,250
3,STEEL-001,Steel Reinforcement,Ton,45,4800,4500
4,BLOCK-001,Concrete Blocks,Square Meter,800,45,40
5,PLAST-001,Internal Plastering,Square Meter,1200,35,30
```

### 2. BOQ طريق
```csv
Seq,Code,Description,UOM,Qty,Rate,Cost
1,EXCA-001,Road Excavation,Cubic Meter,5000,45,40
2,BASE-001,Base Course,Cubic Meter,3000,120,110
3,ASPH-001,Asphalt Layer,Ton,800,450,420
4,MARK-001,Road Marking,Kilometer,10,15000,14000
```

### 3. BOQ مشروع كهربائي
```csv
Seq,Code,Description,UOM,Qty,Rate,Cost
1,CABLE-001,Power Cable 3x16mm,Meter,5000,25,22
2,PANEL-001,Distribution Panel,Unit,15,3500,3200
3,LIGHT-001,LED Lighting Fixture,Unit,200,180,150
4,SWITCH-001,Switch & Socket,Unit,350,45,40
```

---

## ✨ نصائح للاستخدام الأمثل

### 1. استخدم Excel لإعداد البيانات
```
✅ سهل في التحرير والتنسيق
✅ يمكنك استخدام الصيغ للحسابات
✅ يمكنك نسخ ولصق من مصادر أخرى
```

### 2. احفظ نسخ احتياطية
```
✅ صدّر BOQ قبل الاستيراد
✅ احتفظ بملفات Excel الأصلية
```

### 3. راجع البيانات قبل الاستيراد
```
✅ تأكد من الكميات
✅ تأكد من الأسعار
✅ تأكد من وحدات القياس
```

### 4. استخدم أكواد موحدة
```
✅ CONC-XXX للخرسانة
✅ STEEL-XXX للحديد
✅ FORM-XXX للخشب
```

---

## 🎯 الخطوات التالية

بعد الاستيراد الناجح:

1. ✅ **راجع البنود** - تأكد من دقة البيانات
2. ✅ **تحقق من الحسابات** - راجع الإجماليات
3. ✅ **احفظ BOQ** - Save
4. ✅ **أرسل BOQ** - Submit للاعتماد

---

## 📞 الدعم

### مشاكل شائعة:

**البنود لم تظهر:**
```bash
1. تحقق من حالة BOQ (يجب أن تكون Draft)
2. أعد تحميل الصفحة (F5)
3. تحقق من Console للأخطاء
```

**خطأ في الاستيراد:**
```bash
1. تأكد من تنسيق الملف
2. حمّل النموذج واستخدمه كمرجع
3. تحقق من Error Log في النظام
```

---

## 📚 الملفات المعدلة

```
construction_app/
├── construction_management/
│   └── doctype/
│       └── boq/
│           ├── boq.py ✅ (محدّث)
│           └── boq.js ✅ (محدّث)
│
└── requirements.txt ✅ (جديد)
```

---

## ✅ الخلاصة

### ما تم إضافته:
- ✅ وظيفة استيراد Excel كاملة
- ✅ نموذج Excel للتحميل
- ✅ واجهة سهلة الاستخدام
- ✅ معالجة أخطاء شاملة
- ✅ حسابات تلقائية
- ✅ رسائل تأكيد ونجاح

### الفوائد:
- ⚡ **توفير الوقت** - بدلاً من إدخال مئات البنود يدوياً
- 🎯 **دقة أعلى** - نسخ من مصادر موثوقة
- 📊 **سهولة التحديث** - عدّل في Excel وأعد الاستيراد
- 🔄 **قابل للتكرار** - استخدم نفس الملف لمشاريع متشابهة

---

## 🎉 **الوظيفة جاهزة ومُختبرة!**

**المواقع:**
- ✅ demo.erp.com.ly
- ✅ telal.erp.com.ly

**الحالة:** جاهز للاستخدام الفوري! 🚀

**آخر تحديث:** 18 نوفمبر 2025  
**الإصدار:** 2.0 - Excel Import Feature
