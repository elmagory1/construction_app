# 📊 دليل ربط المشروع بالعقود والمستخلصات

## 🎯 نظرة عامة

تم تطوير النظام ليشمل **ربط كامل بين المشروع والعقود والمستخلصات** مع إضافة:
- ✅ ملخص مالي شامل للمشروع
- ✅ تسجيل مصاريف المشروع (كراسة مواصفات، عمولات، إلخ)
- ✅ ربط مع القيود اليومية
- ✅ حساب تلقائي لصافي قيمة المشروع

---

## 🆕 الميزات الجديدة

### 1. Project Cost Entry (قيد مصاريف المشروع)

**الغرض:** تسجيل جميع المصاريف المتعلقة بالمشروع

**أنواع المصاريف:**
- 📄 **Tender Cost** - مصاريف المناقصة (كراسة مواصفات، رسوم اشتراك)
- 💰 **Commission** - العمولات
- 🏢 **Administrative Cost** - المصاريف الإدارية
- 🔧 **Direct Cost** - التكاليف المباشرة
- 📊 **Indirect Cost** - التكاليف غير المباشرة
- 📝 **Other** - مصاريف أخرى

**الحقول:**
```
- Project: المشروع
- Contract: العقد (تلقائي)
- Posting Date: تاريخ القيد
- Cost Type: نوع المصروف
- Cost Category: فئة المصروف (مثل: شراء كراسة مواصفات)
- Description: الوصف
- Amount: المبلغ
- Currency: العملة
- Journal Entry: القيد اليومي (يُنشأ تلقائياً)
- Payment Entry: قيد الدفع
```

---

### 2. حقول مخصصة في المشروع

تم إضافة الحقول التالية للمشروع:

#### أ) معلومات العقد
```
- Construction Contract: ربط بالعقد
- Contract Value: قيمة العقد (تلقائي)
- Currency: العملة (تلقائي)
```

#### ب) ملخص المقايسة (BOQ Summary)
```
- Total BOQ Value: إجمالي قيمة المقايسات
- Total Executed Value: القيمة المنفذة
- Remaining BOQ Value: المتبقي
- Execution %: نسبة الإنجاز
```

#### ج) ملخص المستخلصات (IPC Summary)
```
- Approved IPCs Value: قيمة المستخلصات المعتمدة
- Pending IPCs Value: قيمة المستخلصات المعلقة
- Received Amount: المبلغ المستلم
- Pending Receipt: المبلغ المعلق
```

#### د) مصاريف المشروع (Project Costs)
```
- Total Project Costs: إجمالي مصاريف المشروع
- Net Project Value: صافي قيمة المشروع (قيمة العقد - المصاريف)
```

---

### 3. تقرير Project Financial Summary

**الغرض:** عرض ملخص مالي شامل لجميع المشاريع

**الأعمدة:**
- Project & Project Name
- Contract
- Contract Value
- BOQ Value
- Approved IPCs
- Pending IPCs
- Received Amount
- Pending Receipt
- Project Costs
- Net Value
- Execution %
- Status

---

## 📝 أمثلة الاستخدام

### مثال 1: تسجيل شراء كراسة مواصفات

```javascript
// 1. إنشاء Project Cost Entry
Project: مشروع المبنى الإداري
Cost Type: Tender Cost
Cost Category: Tender Documents Purchase
Description: شراء كراسة مواصفات المناقصة رقم 2025/001
Amount: 500 دينار
Posting Date: 2025-01-15

// 2. Submit
// سيتم تحديث المشروع تلقائياً:
// - Total Project Costs = 500
// - Net Project Value = Contract Value - 500
```

### مثال 2: تسجيل عمولة مبيعات

```javascript
// إنشاء Project Cost Entry
Project: مشروع المبنى الإداري
Cost Type: Commission
Cost Category: Sales Commission
Description: عمولة مبيعات 2% على قيمة العقد
Amount: 20,000 دينار
Posting Date: 2025-02-01

// بعد Submit:
// - Total Project Costs = 20,500 (500 + 20,000)
// - Net Project Value = 1,000,000 - 20,500 = 979,500
```

### مثال 3: إنشاء قيد يومي من المصروف

```javascript
// بعد اعتماد Project Cost Entry
// اضغط على زر "Create Journal Entry"

// سيتم إنشاء قيد يومي:
Debit: Project Cost Account    20,000
Credit: Cash/Bank Account      20,000

// مع ربط تلقائي بالمشروع ومركز التكلفة
```

---

## 🔄 التحديث التلقائي

### متى يتم تحديث المشروع تلقائياً؟

1. **عند اعتماد/إلغاء BOQ:**
   - يتم تحديث `Total BOQ Value`

2. **عند اعتماد/إلغاء IPC:**
   - يتم تحديث `Approved IPCs Value`
   - يتم تحديث `Total Executed Value`
   - يتم تحديث `Execution %`

3. **عند اعتماد/إلغاء Project Cost Entry:**
   - يتم تحديث `Total Project Costs`
   - يتم تحديث `Net Project Value`

4. **عند استلام فاتورة (Sales Invoice Paid):**
   - يتم تحديث `Received Amount`
   - يتم تحديث `Pending Receipt`

---

## 🎨 واجهة المستخدم

### أزرار جديدة في المشروع

عند فتح مشروع مرتبط بعقد، ستجد الأزرار التالية:

1. **Refresh Financial Summary**
   - يحدث جميع الحقول المالية

2. **View Project Costs**
   - يفتح قائمة مصاريف المشروع

3. **Add Project Cost**
   - يفتح نافذة لإضافة مصروف جديد

### مؤشرات الحالة (Indicators)

- 🟢 **أخضر:** Execution >= 75%
- 🟠 **برتقالي:** Execution >= 50%
- 🔵 **أزرق:** Execution >= 25%
- 🔴 **أحمر:** Execution < 25%

---

## 📊 الحسابات

### صافي قيمة المشروع
```
Net Project Value = Contract Value - Total Project Costs
```

### نسبة الإنجاز
```
Execution % = (Total Executed Value / Total BOQ Value) × 100
```

### المبلغ المعلق
```
Pending Receipt = Approved IPCs Value - Received Amount
```

---

## 🎓 سيناريو كامل

### مشروع مبنى سكني

#### 1. إنشاء المشروع والعقد
```
Project: مشروع مبنى سكني - 5 طوابق
Contract: CON-2025-00001
Contract Value: 2,500,000 دينار
```

#### 2. تسجيل مصاريف المناقصة
```
Cost Entry 1:
  Type: Tender Cost
  Category: Tender Documents
  Amount: 1,000 دينار
  Description: شراء كراسة مواصفات

Cost Entry 2:
  Type: Tender Cost
  Category: Consultant Fees
  Amount: 5,000 دينار
  Description: استشاري فني للمناقصة

Total Project Costs = 6,000 دينار
Net Project Value = 2,494,000 دينار
```

#### 3. تسجيل عمولة المبيعات
```
Cost Entry 3:
  Type: Commission
  Category: Sales Commission
  Amount: 50,000 دينار (2%)
  Description: عمولة مبيعات على قيمة العقد

Total Project Costs = 56,000 دينار
Net Project Value = 2,444,000 دينار
```

#### 4. اعتماد المقايسة
```
BOQ Value: 2,300,000 دينار
→ يتم تحديث Project.total_boq_value تلقائياً
```

#### 5. اعتماد المستخلص الأول
```
IPC #1:
  Gross Amount: 500,000 دينار
  Net Payable: 450,000 دينار

→ يتم التحديث التلقائي:
  Approved IPCs Value = 500,000
  Total Executed Value = 500,000
  Execution % = 21.7%
  Pending Receipt = 450,000
```

#### 6. استلام الدفعة
```
Sales Invoice: Paid
Amount: 450,000 دينار

→ يتم التحديث:
  Received Amount = 450,000
  Pending Receipt = 0
```

#### 7. الملخص النهائي
```
┌─────────────────────────────────────────┐
│ Project Financial Summary               │
├─────────────────────────────────────────┤
│ Contract Value:      2,500,000 دينار   │
│ BOQ Value:           2,300,000 دينار   │
│ Executed Value:        500,000 دينار   │
│ Execution %:              21.7%         │
│                                         │
│ Approved IPCs:         500,000 دينار   │
│ Received:              450,000 دينار   │
│ Pending Receipt:            0 دينار    │
│                                         │
│ Project Costs:          56,000 دينار   │
│ Net Project Value:   2,444,000 دينار   │
└─────────────────────────────────────────┘
```

---

## 🔗 الربط مع المحاسبة

### إنشاء قيد يومي من مصروف المشروع

```python
# 1. إنشاء Project Cost Entry
cost_entry = frappe.get_doc({
    "doctype": "Project Cost Entry",
    "project": "PROJ-001",
    "cost_type": "Tender Cost",
    "description": "شراء كراسة مواصفات",
    "amount": 1000
})
cost_entry.insert()
cost_entry.submit()

# 2. إنشاء قيد يومي
frappe.call({
    method: 'construction_app...create_journal_entry',
    args: {cost_entry_name: cost_entry.name}
})

# سيتم إنشاء:
Journal Entry:
  Debit:  Project Cost Account    1,000
  Credit: Cash Account            1,000
  Project: PROJ-001
```

---

## 📈 التقارير

### 1. Project Financial Summary Report

**الوصول:**
```
Construction Management > Reports > Project Financial Summary
```

**الفلاتر:**
- Project
- Contract
- Status

**الاستخدام:**
- مقارنة أداء المشاريع
- متابعة التحصيل
- تحليل التكاليف

### 2. Project Cost Analysis

**عرض تفصيلي لمصاريف كل مشروع:**
```sql
SELECT 
    cost_type,
    cost_category,
    SUM(amount) as total,
    COUNT(*) as count
FROM `tabProject Cost Entry`
WHERE project = 'PROJ-001'
    AND docstatus = 1
GROUP BY cost_type, cost_category
```

---

## ✅ قائمة التحقق

قبل البدء:
- [ ] تم إنشاء المشروع
- [ ] تم ربط المشروع بالعقد
- [ ] تم إنشاء المقايسة (BOQ)
- [ ] تم تسجيل مصاريف المشروع
- [ ] تم اعتماد المستخلصات
- [ ] تم التحقق من الملخص المالي

---

## 🔧 الإعداد المطلوب

### 1. إنشاء حساب مصاريف المشروع

```
Account Name: Project Costs
Account Type: Expense
Parent Account: Indirect Expenses
```

### 2. تفعيل الحقول المخصصة

```bash
# تشغيل سكريبت إنشاء الحقول
bench --site [site-name] console

>>> from construction_app.custom_fields.project_custom_fields import create_project_custom_fields
>>> create_project_custom_fields()
```

### 3. تحديث المشاريع الموجودة

```python
from construction_app.construction_management.doctype.project_updater import update_all_projects
update_all_projects()
```

---

## 🎉 الخلاصة

النظام الآن يوفر:

✅ **ربط كامل** بين المشروع والعقد والمستخلصات  
✅ **ملخص مالي شامل** يتحدث تلقائياً  
✅ **تسجيل المصاريف** (كراسة مواصفات، عمولات، إلخ)  
✅ **ربط مع القيود اليومية**  
✅ **حساب صافي القيمة** (قيمة العقد - المصاريف)  
✅ **تقارير تحليلية** شاملة  

---

**🚀 جاهز للاستخدام الفوري!**
