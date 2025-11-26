# مقترح: نظام تتبع التكاليف الفعلية والربحية

## 📋 نظرة عامة

نظام متكامل لتتبع التكاليف الفعلية من فواتير الشراء ومقارنتها بالتكاليف التقديرية في المقايسة، مع حساب الربحية الفعلية للمشروع.

---

## 🎯 الأهداف

### 1. تتبع التكاليف
- ✅ حساب التكاليف التقديرية لكل بند في المقايسة
- ✅ جلب التكاليف الفعلية من فواتير الشراء
- ✅ ربط فواتير الشراء بالمشروع (Project كبعد محاسبي)
- ✅ ربط فواتير الشراء ببنود المقايسة

### 2. حساب الربحية
- ✅ حساب الربح المتوقع (التقديري)
- ✅ حساب الربح الفعلي
- ✅ حساب نسبة الربح
- ✅ مقارنة الربح المتوقع بالفعلي

### 3. التحديث والتصحيح
- ✅ إمكانية تحديث التكاليف التقديرية بعد الاعتماد
- ✅ تصحيح قيمة الربح بناءً على التكاليف الفعلية
- ✅ تتبع التغييرات والتعديلات

---

## 🏗️ البنية المقترحة

### 1. الحقول في BOQ Item

```python
# الحقول الموجودة
- sequence_no          # رقم التسلسل
- item_code           # كود الصنف
- quantity            # الكمية المتعاقد عليها
- unit_rate           # سعر الوحدة (سعر البيع)
- total_value         # القيمة الإجمالية

# الحقول الجديدة المقترحة
- estimated_cost      # التكلفة التقديرية للوحدة
- total_estimated_cost # التكلفة التقديرية الإجمالية
- actual_cost         # التكلفة الفعلية للوحدة (من الفواتير)
- total_actual_cost   # التكلفة الفعلية الإجمالية
- estimated_profit    # الربح التقديري
- actual_profit       # الربح الفعلي
- profit_percentage   # نسبة الربح
- cost_variance       # الفرق بين التقديري والفعلي
```

### 2. الحقول في BOQ (الملخص)

```python
# ملخص التكاليف
- total_estimated_cost    # إجمالي التكلفة التقديرية
- total_actual_cost       # إجمالي التكلفة الفعلية
- total_estimated_profit  # إجمالي الربح التقديري
- total_actual_profit     # إجمالي الربح الفعلي
- overall_profit_percentage # نسبة الربح الإجمالية
- cost_variance_total     # إجمالي الفرق في التكاليف

# ملخص التنفيذ (موجود)
- total_value            # قيمة العقد
- total_executed_value   # القيمة المنفذة
- total_remaining_value  # القيمة المتبقية
- execution_percentage   # نسبة التنفيذ
```

### 3. DocType جديد: BOQ Cost Update

```python
# لتتبع تحديثات التكاليف بعد الاعتماد
{
    "doctype": "BOQ Cost Update",
    "fields": [
        "boq",                    # Link to BOQ
        "boq_item",              # Link to BOQ Item
        "update_date",           # تاريخ التحديث
        "old_estimated_cost",    # التكلفة القديمة
        "new_estimated_cost",    # التكلفة الجديدة
        "reason",                # سبب التحديث
        "updated_by",            # من قام بالتحديث
        "approved_by",           # من اعتمد التحديث
        "status"                 # Draft/Approved/Rejected
    ]
}
```

### 4. DocType جديد: Purchase Invoice Item Link

```python
# لربط بنود فواتير الشراء ببنود المقايسة
{
    "doctype": "Purchase Invoice Item Link",
    "fields": [
        "purchase_invoice",      # Link to Purchase Invoice
        "purchase_invoice_item", # رقم البند في الفاتورة
        "boq",                   # Link to BOQ
        "boq_item",             # Link to BOQ Item
        "item_code",            # كود الصنف
        "qty",                  # الكمية
        "rate",                 # السعر
        "amount",               # المبلغ
        "project",              # Link to Project
        "posting_date"          # تاريخ الفاتورة
    ]
}
```

---

## 🔄 سير العمل المقترح

### المرحلة 1: إنشاء المقايسة

```
1. إنشاء BOQ
2. إضافة البنود:
   - كود الصنف
   - الكمية
   - سعر البيع (unit_rate)
   - التكلفة التقديرية (estimated_cost) ✨ جديد
3. حساب تلقائي:
   - total_value = quantity × unit_rate
   - total_estimated_cost = quantity × estimated_cost
   - estimated_profit = total_value - total_estimated_cost
   - profit_percentage = (estimated_profit / total_value) × 100
4. اعتماد المقايسة
```

### المرحلة 2: تنفيذ المشروع

```
1. شراء المواد:
   - إنشاء Purchase Invoice
   - تحديد Project (البعد المحاسبي)
   - إضافة البنود
   
2. ربط الفاتورة بالمقايسة:
   - يدوياً: من خلال زر "Link to BOQ Items"
   - تلقائياً: بناءً على item_code + project
   
3. تحديث التكاليف الفعلية:
   - جمع تكاليف الفواتير لكل بند
   - تحديث actual_cost في BOQ Item
   - حساب actual_profit
   - حساب cost_variance
```

### المرحلة 3: المستخلصات

```
1. إنشاء Interim Certificate
2. استيراد بنود المقايسة
3. عرض معلومات إضافية:
   - التكلفة التقديرية
   - التكلفة الفعلية
   - الربح المتوقع
   - الربح الفعلي
4. اعتماد المستخلص
```

### المرحلة 4: تحديث التكاليف

```
1. إذا تغيرت الأسعار بعد اعتماد المقايسة:
   - إنشاء BOQ Cost Update
   - تحديد البند
   - إدخال التكلفة الجديدة
   - ذكر السبب
   - طلب الاعتماد
   
2. بعد الاعتماد:
   - تحديث estimated_cost في BOQ Item
   - إعادة حساب الربحية
   - تسجيل التغيير في السجل
```

---

## 📊 التقارير المقترحة

### 1. تقرير الربحية حسب المشروع

```sql
SELECT 
    p.name as project,
    p.project_name,
    b.name as boq,
    b.total_value as contract_value,
    b.total_estimated_cost,
    b.total_actual_cost,
    b.total_estimated_profit,
    b.total_actual_profit,
    b.overall_profit_percentage,
    b.total_executed_value,
    b.execution_percentage
FROM `tabProject` p
LEFT JOIN `tabBOQ` b ON b.project = p.name
WHERE b.docstatus = 1
ORDER BY p.name;
```

### 2. تقرير التكاليف حسب البند

```sql
SELECT 
    bi.sequence_no,
    bi.item_code,
    bi.quantity,
    bi.unit_rate as selling_price,
    bi.estimated_cost,
    bi.actual_cost,
    bi.total_value,
    bi.total_estimated_cost,
    bi.total_actual_cost,
    bi.estimated_profit,
    bi.actual_profit,
    bi.profit_percentage,
    bi.cost_variance
FROM `tabBOQ Item` bi
WHERE bi.parent = 'BOQ-2025-00001'
ORDER BY bi.sequence_no;
```

### 3. تقرير فواتير الشراء المرتبطة

```sql
SELECT 
    pil.purchase_invoice,
    pi.posting_date,
    pil.item_code,
    pil.qty,
    pil.rate,
    pil.amount,
    pil.boq,
    pil.boq_item,
    bi.sequence_no
FROM `tabPurchase Invoice Item Link` pil
LEFT JOIN `tabPurchase Invoice` pi ON pi.name = pil.purchase_invoice
LEFT JOIN `tabBOQ Item` bi ON bi.name = pil.boq_item
WHERE pil.project = 'PRJ-2025-00001'
ORDER BY pi.posting_date;
```

### 4. تقرير تحديثات التكاليف

```sql
SELECT 
    bcu.update_date,
    bcu.boq,
    bcu.boq_item,
    bi.item_code,
    bcu.old_estimated_cost,
    bcu.new_estimated_cost,
    (bcu.new_estimated_cost - bcu.old_estimated_cost) as difference,
    bcu.reason,
    bcu.updated_by,
    bcu.approved_by,
    bcu.status
FROM `tabBOQ Cost Update` bcu
LEFT JOIN `tabBOQ Item` bi ON bi.name = bcu.boq_item
WHERE bcu.boq = 'BOQ-2025-00001'
ORDER BY bcu.update_date DESC;
```

---

## 💡 الميزات الإضافية

### 1. Dashboard للمشروع

```javascript
// عرض في Project Dashboard
{
    "Contract Value": "1,000,000 د.ل",
    "Estimated Cost": "750,000 د.ل",
    "Actual Cost": "780,000 د.ل",
    "Estimated Profit": "250,000 د.ل (25%)",
    "Actual Profit": "220,000 د.ل (22%)",
    "Cost Variance": "+30,000 د.ل",
    "Execution": "50%"
}
```

### 2. تنبيهات تلقائية

```python
# تنبيه عند تجاوز التكلفة
if actual_cost > estimated_cost * 1.1:  # تجاوز 10%
    frappe.msgprint(
        f"⚠️ تحذير: التكلفة الفعلية للبند {item_code} تجاوزت التقديرية بنسبة {variance}%",
        alert=True,
        indicator="orange"
    )

# تنبيه عند انخفاض الربحية
if actual_profit_percentage < estimated_profit_percentage * 0.8:  # انخفاض 20%
    frappe.msgprint(
        f"⚠️ تحذير: نسبة الربح انخفضت من {estimated}% إلى {actual}%",
        alert=True,
        indicator="red"
    )
```

### 3. ربط تلقائي للفواتير

```python
def auto_link_purchase_invoice_to_boq(doc, method):
    """ربط تلقائي لفواتير الشراء بالمقايسة"""
    if doc.project:
        # البحث عن BOQ للمشروع
        boq = frappe.get_value("BOQ", {"project": doc.project, "docstatus": 1}, "name")
        
        if boq:
            for item in doc.items:
                # البحث عن البند في المقايسة
                boq_item = frappe.get_value("BOQ Item", {
                    "parent": boq,
                    "item_code": item.item_code
                }, "name")
                
                if boq_item:
                    # إنشاء الربط
                    link = frappe.new_doc("Purchase Invoice Item Link")
                    link.purchase_invoice = doc.name
                    link.purchase_invoice_item = item.idx
                    link.boq = boq
                    link.boq_item = boq_item
                    link.item_code = item.item_code
                    link.qty = item.qty
                    link.rate = item.rate
                    link.amount = item.amount
                    link.project = doc.project
                    link.posting_date = doc.posting_date
                    link.insert()
```

### 4. تحديث تلقائي للتكاليف الفعلية

```python
def update_actual_costs_from_invoices(boq_name):
    """تحديث التكاليف الفعلية من الفواتير"""
    
    # جلب جميع الروابط
    links = frappe.get_all("Purchase Invoice Item Link",
        filters={"boq": boq_name},
        fields=["boq_item", "qty", "amount"]
    )
    
    # تجميع حسب البند
    item_costs = {}
    for link in links:
        if link.boq_item not in item_costs:
            item_costs[link.boq_item] = {"qty": 0, "amount": 0}
        item_costs[link.boq_item]["qty"] += link.qty
        item_costs[link.boq_item]["amount"] += link.amount
    
    # تحديث كل بند
    for boq_item, data in item_costs.items():
        actual_cost = data["amount"] / data["qty"] if data["qty"] > 0 else 0
        
        frappe.db.set_value("BOQ Item", boq_item, {
            "actual_cost": actual_cost,
            "total_actual_cost": data["amount"]
        })
    
    # إعادة حساب الملخص
    boq_doc = frappe.get_doc("BOQ", boq_name)
    boq_doc.calculate_cost_summary()
    boq_doc.save()
```

---

## 🎨 واجهة المستخدم المقترحة

### 1. في BOQ Item

```
┌─────────────────────────────────────────────────────────────┐
│ البند: 1 - CONC-001 - خرسانة الأساسات                       │
├─────────────────────────────────────────────────────────────┤
│ الكمية: 100 م³                                              │
│                                                             │
│ الأسعار:                                                    │
│   سعر البيع:        1,000 د.ل/م³                           │
│   التكلفة التقديرية:  750 د.ل/م³                           │
│   التكلفة الفعلية:    780 د.ل/م³  ⚠️ (+4%)                │
│                                                             │
│ الإجماليات:                                                 │
│   قيمة العقد:       100,000 د.ل                            │
│   التكلفة التقديرية:  75,000 د.ل                           │
│   التكلفة الفعلية:    78,000 د.ل                           │
│                                                             │
│ الربحية:                                                    │
│   الربح التقديري:    25,000 د.ل (25%)                      │
│   الربح الفعلي:      22,000 د.ل (22%)  📉                  │
│   الفرق:            -3,000 د.ل (-3%)                       │
└─────────────────────────────────────────────────────────────┘
```

### 2. في BOQ (الملخص)

```
┌─────────────────────────────────────────────────────────────┐
│ ملخص المقايسة: BOQ-2025-00001                               │
├─────────────────────────────────────────────────────────────┤
│ قيمة العقد:          1,000,000 د.ل                         │
│ التكلفة التقديرية:     750,000 د.ل                         │
│ التكلفة الفعلية:       780,000 د.ل  ⚠️                     │
│                                                             │
│ الربح التقديري:       250,000 د.ل (25%)                    │
│ الربح الفعلي:         220,000 د.ل (22%)  📉                │
│ الفرق في التكلفة:     +30,000 د.ل (+4%)                    │
│                                                             │
│ التنفيذ:                                                    │
│   القيمة المنفذة:      500,000 د.ل (50%)                   │
│   القيمة المتبقية:     500,000 د.ل                         │
└─────────────────────────────────────────────────────────────┘
```

### 3. زر في BOQ

```javascript
// زر لتحديث التكاليف من الفواتير
{
    label: "تحديث التكاليف الفعلية",
    action: function() {
        frappe.call({
            method: "construction_app.api.update_actual_costs_from_invoices",
            args: { boq_name: frm.doc.name },
            callback: function(r) {
                frm.reload_doc();
                frappe.show_alert({
                    message: "تم تحديث التكاليف الفعلية بنجاح",
                    indicator: "green"
                });
            }
        });
    }
}
```

---

## 📝 خطة التنفيذ المقترحة

### المرحلة 1: الأساسيات (أسبوع 1)
- [ ] إضافة حقول التكلفة في BOQ Item
- [ ] إضافة حقول الملخص في BOQ
- [ ] دوال الحساب التلقائي
- [ ] التحديث عند الحفظ

### المرحلة 2: الربط بالفواتير (أسبوع 2)
- [ ] إنشاء Purchase Invoice Item Link
- [ ] دالة الربط اليدوي
- [ ] دالة الربط التلقائي
- [ ] تحديث التكاليف الفعلية

### المرحلة 3: تحديث التكاليف (أسبوع 3)
- [ ] إنشاء BOQ Cost Update
- [ ] واجهة التحديث
- [ ] سير عمل الاعتماد
- [ ] سجل التغييرات

### المرحلة 4: التقارير والواجهة (أسبوع 4)
- [ ] تقرير الربحية
- [ ] تقرير التكاليف
- [ ] Dashboard للمشروع
- [ ] التنبيهات التلقائية

### المرحلة 5: الاختبار والتوثيق (أسبوع 5)
- [ ] اختبار شامل
- [ ] إصلاح الأخطاء
- [ ] كتابة التوثيق
- [ ] تدريب المستخدمين

---

## 💰 الفوائد المتوقعة

### 1. للإدارة
- ✅ رؤية واضحة للربحية الفعلية
- ✅ اتخاذ قرارات مبنية على بيانات دقيقة
- ✅ تحديد المشاريع الأكثر ربحية
- ✅ التحكم في التكاليف

### 2. للمحاسبة
- ✅ ربط مباشر بين المقايسات والفواتير
- ✅ تتبع دقيق للتكاليف
- ✅ تقارير مالية شاملة
- ✅ سهولة المراجعة

### 3. لإدارة المشاريع
- ✅ مراقبة التكاليف في الوقت الفعلي
- ✅ تنبيهات عند تجاوز الميزانية
- ✅ مقارنة الأداء الفعلي بالمخطط
- ✅ تحسين التخطيط المستقبلي

---

## ⚠️ التحديات والحلول

### التحدي 1: فواتير متعددة لنفس الصنف
**الحل:** حساب متوسط مرجح للتكلفة

### التحدي 2: أصناف غير مرتبطة بالمقايسة
**الحل:** تصنيف كـ "تكاليف عامة" وتوزيعها نسبياً

### التحدي 3: تغيير الأسعار أثناء التنفيذ
**الحل:** نظام BOQ Cost Update مع سجل كامل

### التحدي 4: فواتير مشتركة بين مشاريع
**الحل:** توزيع نسبي بناءً على الكميات

---

## 🎯 مؤشرات الأداء (KPIs)

```python
# مؤشرات يمكن حسابها
1. نسبة الربح الفعلية
2. نسبة انحراف التكلفة
3. نسبة التكاليف المرتبطة (Linked vs Unlinked)
4. متوسط وقت الربط
5. عدد تحديثات التكاليف
6. دقة التقديرات (Estimation Accuracy)
```

---

## 📞 الخطوة التالية

### للموافقة والبدء:

1. **مراجعة المقترح** ✅
   - هل المقترح واضح؟
   - هل يغطي جميع الاحتياجات؟
   - هل هناك إضافات أو تعديلات؟

2. **تحديد الأولويات** 📋
   - ما هي المرحلة الأهم للبدء؟
   - هل نبدأ بالأساسيات أم بميزة معينة؟

3. **الموافقة على البدء** 🚀
   - موافقة على البنية المقترحة
   - موافقة على خطة التنفيذ
   - تحديد الجدول الزمني

---

## 📧 انتظر موافقتك للبدء!

بعد موافقتك، سأبدأ فوراً في:
1. إنشاء الحقول الجديدة
2. كتابة دوال الحساب
3. إنشاء DocTypes الجديدة
4. تطبيق النظام خطوة بخطوة

**أخبرني برأيك وأي تعديلات تريدها!** 🎯
