# 🎨 دليل لوحات القيادة والروابط

## 🎯 نظرة عامة

تم إضافة **لوحات قيادة احترافية** و**روابط ذكية** لجميع Doctypes لتسهيل التنقل وعرض المعلومات الهامة.

---

## 📊 لوحات القيادة (Dashboard Indicators)

### 1. BOQ (المقايسة)

**المؤشرات المعروضة:**
```
🔵 Total Value: 2,300,000 دينار
🟢 Executed: 500,000 دينار
🟠 Remaining: 1,800,000 دينار
🟢 Execution: 21.7%
🔵 Approved IPCs: 3
```

**الألوان:**
- 🟢 **أخضر:** Execution >= 75%
- 🟠 **برتقالي:** Execution >= 25%
- 🔴 **أحمر:** Execution < 25%

---

### 2. Interim Certificate (المستخلص)

**المؤشرات المعروضة:**
```
🔵 Gross Amount: 500,000 دينار
🟢 Net Payable: 450,000 دينار
🔴 Deductions: 50,000 دينار
🟢 Contract Completion: 21.7%
🔵 Cumulative: 500,000 دينار
```

**الألوان:**
- 🟢 **أخضر:** Completion >= 75%
- 🟠 **برتقالي:** Completion >= 25%
- 🔴 **أحمر:** Completion < 25%

---

### 3. Project Cost Entry (مصاريف المشروع)

**المؤشرات المعروضة:**
```
🔵 Amount: 20,000 دينار
🔵 Type: Commission
🟢 Journal Entry: JV-2025-00001
```

**الألوان حسب النوع:**
- 🟠 **برتقالي:** Tender Cost
- 🔴 **أحمر:** Commission
- 🔵 **أزرق:** أنواع أخرى

---

### 4. Project (المشروع)

**المؤشرات المعروضة:**
```
🟢 Execution: 33.3%
🟠 Pending Receipt: 50,000 دينار
🔴 Project Costs: 20,500 دينار
```

---

## 🔗 الروابط الذكية (Smart Links)

### 1. BOQ → Interim Certificates

**الموقع:** في صفحة BOQ، قسم "Connections"

**الروابط:**
- 📄 **Interim Certificates** - جميع المستخلصات المرتبطة بهذه المقايسة
- 🏗️ **Construction Contract** - العقد المرتبط
- 📊 **Project** - المشروع المرتبط

**مثال:**
```
BOQ: BOQ-2025-00001
  ├─ Interim Certificates (3)
  │   ├─ IPC-2025-00001
  │   ├─ IPC-2025-00002
  │   └─ IPC-2025-00003
  ├─ Construction Contract: CON-2025-00001
  └─ Project: مشروع المبنى الإداري
```

---

### 2. Interim Certificate → BOQ & Contract

**الموقع:** في صفحة IPC، قسم "Connections"

**الروابط:**
- 📋 **BOQ** - المقايسة المرتبطة
- 🏗️ **Construction Contract** - العقد المرتبط
- 📊 **Project** - المشروع المرتبط
- 💰 **Sales Invoice** - الفاتورة المُنشأة

**مثال:**
```
IPC: IPC-2025-00001
  ├─ BOQ: BOQ-2025-00001
  ├─ Construction Contract: CON-2025-00001
  ├─ Project: مشروع المبنى الإداري
  └─ Sales Invoice: SINV-2025-00001
```

---

### 3. Project Cost Entry → Project & Contract

**الموقع:** في صفحة Project Cost Entry، قسم "Connections"

**الروابط:**
- 📊 **Project** - المشروع المرتبط
- 🏗️ **Construction Contract** - العقد المرتبط
- 📒 **Journal Entry** - القيد اليومي
- 💳 **Payment Entry** - قيد الدفع

**مثال:**
```
Project Cost Entry: PCE-2025-00001
  ├─ Project: مشروع المبنى الإداري
  ├─ Construction Contract: CON-2025-00001
  └─ Journal Entry: JV-2025-00001
```

---

### 4. Construction Contract → All Related

**الموقع:** في صفحة Construction Contract، قسم "Connections"

**الروابط:**
- 📋 **BOQs** - جميع المقايسات
- 📄 **Interim Certificates** - جميع المستخلصات
- 📊 **Project** - المشروع المرتبط
- 💰 **Project Cost Entries** - مصاريف المشروع

**مثال:**
```
Construction Contract: CON-2025-00001
  ├─ BOQs (2)
  │   ├─ BOQ-2025-00001
  │   └─ BOQ-2025-00002
  ├─ Interim Certificates (5)
  │   ├─ IPC-2025-00001
  │   ├─ IPC-2025-00002
  │   ├─ IPC-2025-00003
  │   ├─ IPC-2025-00004
  │   └─ IPC-2025-00005
  ├─ Project: مشروع المبنى الإداري
  └─ Project Cost Entries (3)
      ├─ PCE-2025-00001
      ├─ PCE-2025-00002
      └─ PCE-2025-00003
```

---

### 5. Project → Construction Documents

**الموقع:** في صفحة Project، قسم "Connections"

**الروابط:**
- 🏗️ **Construction Contract** - العقد المرتبط
- 📋 **BOQs** - جميع المقايسات
- 📄 **Interim Certificates** - جميع المستخلصات
- 💰 **Project Cost Entries** - مصاريف المشروع

**مثال:**
```
Project: مشروع المبنى الإداري
  ├─ Construction Contract: CON-2025-00001
  ├─ BOQs (2)
  ├─ Interim Certificates (5)
  └─ Project Cost Entries (3)
```

---

## 🎨 كيفية الاستخدام

### عرض لوحة القيادة

1. افتح أي مستند (BOQ, IPC, Project Cost Entry)
2. انظر إلى أعلى الصفحة
3. ستجد المؤشرات الملونة تعرض المعلومات الهامة

**مثال:**
```
┌─────────────────────────────────────────┐
│ BOQ-2025-00001                          │
├─────────────────────────────────────────┤
│ 🔵 Total Value: 2,300,000 JOD          │
│ 🟢 Execution: 21.7%                    │
│ 🟢 Executed: 500,000 JOD               │
│ 🟠 Remaining: 1,800,000 JOD            │
│ 🔵 Approved IPCs: 3                    │
└─────────────────────────────────────────┘
```

---

### استخدام الروابط

1. افتح أي مستند
2. انتقل إلى قسم **"Connections"** في الجانب الأيمن
3. ستجد جميع المستندات المرتبطة مجمعة حسب النوع
4. اضغط على أي رابط للانتقال إليه

**مثال:**
```
┌─────────────────────────────────────────┐
│ Connections                             │
├─────────────────────────────────────────┤
│ 📋 BOQ & IPCs                           │
│   ├─ BOQ (2)                            │
│   └─ Interim Certificate (5)            │
│                                         │
│ 🏗️ Related                              │
│   └─ Project (1)                        │
│                                         │
│ 💰 Costs                                │
│   └─ Project Cost Entry (3)             │
└─────────────────────────────────────────┘
```

---

## 🔄 التحديث التلقائي

### متى يتم تحديث المؤشرات؟

1. **عند فتح المستند** - يتم حساب جميع المؤشرات
2. **عند الحفظ** - يتم تحديث القيم
3. **عند الاعتماد/الإلغاء** - يتم إعادة الحساب

### متى تظهر الروابط؟

- **فوراً** بعد إنشاء العلاقة بين المستندات
- **تلقائياً** عند ربط المستندات ببعضها
- **ديناميكياً** - تتحدث مع كل تغيير

---

## 💡 أمثلة عملية

### مثال 1: تتبع تنفيذ المقايسة

```
1. افتح BOQ-2025-00001
2. انظر إلى لوحة القيادة:
   🔵 Total Value: 2,300,000 JOD
   🟢 Execution: 21.7%
   🔵 Approved IPCs: 3

3. اضغط على "Interim Certificate (3)" في Connections
4. ستظهر قائمة بجميع المستخلصات:
   - IPC-2025-00001 (Approved)
   - IPC-2025-00002 (Approved)
   - IPC-2025-00003 (Draft)
```

---

### مثال 2: مراجعة مصاريف المشروع

```
1. افتح Project: مشروع المبنى الإداري
2. انظر إلى لوحة القيادة:
   🔴 Project Costs: 56,000 JOD

3. اضغط على "Project Cost Entry (3)" في Connections
4. ستظهر قائمة بجميع المصاريف:
   - PCE-2025-00001: Tender Documents (1,000 JOD)
   - PCE-2025-00002: Consultant Fees (5,000 JOD)
   - PCE-2025-00003: Sales Commission (50,000 JOD)
```

---

### مثال 3: تتبع المستخلص من البداية للنهاية

```
1. افتح IPC-2025-00001
2. لوحة القيادة:
   🔵 Gross Amount: 500,000 JOD
   🟢 Net Payable: 450,000 JOD
   🔴 Deductions: 50,000 JOD

3. Connections:
   📋 BOQ: BOQ-2025-00001 (اضغط لرؤية المقايسة)
   🏗️ Contract: CON-2025-00001 (اضغط لرؤية العقد)
   📊 Project: مشروع المبنى الإداري (اضغط لرؤية المشروع)
   💰 Sales Invoice: SINV-2025-00001 (اضغط لرؤية الفاتورة)
```

---

## 🎓 نصائح وإرشادات

### ✅ أفضل الممارسات

1. **استخدم لوحة القيادة** للحصول على نظرة سريعة
2. **استخدم الروابط** للتنقل السريع بين المستندات
3. **راقب الألوان** - تعطيك إشارات فورية عن الحالة
4. **استفد من التجميع** - الروابط مجمعة حسب النوع

### ⚠️ ملاحظات هامة

1. **المؤشرات تظهر فقط** للمستندات المعتمدة (Submitted)
2. **الروابط تظهر تلقائياً** عند وجود علاقة
3. **الألوان ثابتة** حسب النسب المحددة
4. **التحديث فوري** عند أي تغيير

---

## 🔧 التخصيص

### إضافة مؤشرات مخصصة

يمكنك إضافة مؤشرات إضافية في ملفات `.js`:

```javascript
// في BOQ.js
function add_custom_indicator(frm) {
    if (frm.doc.custom_field) {
        frm.dashboard.add_indicator(
            __('Custom: {0}', [frm.doc.custom_field]), 
            'purple'
        );
    }
}
```

### إضافة روابط مخصصة

يمكنك إضافة روابط في ملف JSON:

```json
{
  "links": [
    {
      "group": "Custom Group",
      "link_doctype": "Custom DocType",
      "link_fieldname": "custom_field"
    }
  ]
}
```

---

## 📊 الإحصائيات

### الروابط المُضافة:
- ✅ **BOQ:** 3 روابط (IPCs, Contract, Project)
- ✅ **Interim Certificate:** 4 روابط (BOQ, Contract, Project, Invoice)
- ✅ **Project Cost Entry:** 4 روابط (Project, Contract, JE, PE)
- ✅ **Construction Contract:** 4 مجموعات روابط
- ✅ **Project:** 4 مجموعات روابط

### المؤشرات المُضافة:
- ✅ **BOQ:** 5 مؤشرات
- ✅ **Interim Certificate:** 5 مؤشرات
- ✅ **Project Cost Entry:** 3 مؤشرات
- ✅ **Project:** 3 مؤشرات

**الإجمالي:** 15+ رابط ذكي، 16+ مؤشر ملون

---

## 🎉 الخلاصة

النظام الآن يوفر:

✅ **لوحات قيادة احترافية** بمؤشرات ملونة  
✅ **روابط ذكية** للتنقل السريع  
✅ **تجميع منطقي** للمستندات المرتبطة  
✅ **تحديث تلقائي** للمؤشرات  
✅ **ألوان تعبيرية** عن الحالة  
✅ **تجربة مستخدم محسّنة**  

---

**🚀 استمتع بالتنقل السلس والمعلومات الفورية!**
