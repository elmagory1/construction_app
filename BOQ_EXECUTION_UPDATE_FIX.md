# إصلاح: تحديث ملخص التنفيذ في المقايسة عند اعتماد المستخلص

## ✅ تم الإصلاح!

تم إضافة تحديث تلقائي لملخص التنفيذ في المقايسة (BOQ) عند اعتماد أو إلغاء المستخلص (IPC).

## المشكلة

### قبل الإصلاح ❌
```
1. إنشاء مستخلص (IPC)
2. اعتماد المستخلص (Submit)
3. ملخص التنفيذ في المقايسة لا يتحدث ❌
4. يجب فتح المقايسة وحفظها يدوياً لتحديث الملخص
```

### السبب
- دالة `calculate_execution_summary()` في BOQ تُستدعى فقط عند `validate()`
- لا يتم تحديث BOQ تلقائياً عند اعتماد IPC
- المستخدم يحتاج لفتح BOQ وحفظها يدوياً

---

## الحل

### بعد الإصلاح ✅
```
1. إنشاء مستخلص (IPC)
2. اعتماد المستخلص (Submit)
3. ملخص التنفيذ في المقايسة يتحدث تلقائياً ✅
4. رسالة تأكيد: "تم تحديث ملخص التنفيذ في المقايسة بنجاح"
```

---

## التغييرات المنفذة

### 1. إضافة دالة `update_boq_execution_summary()`

```python
def update_boq_execution_summary(self):
    """Update BOQ execution summary after IPC submit/cancel"""
    if self.boq:
        try:
            boq_doc = frappe.get_doc("BOQ", self.boq)
            boq_doc.calculate_execution_summary()
            boq_doc.db_update()
            frappe.msgprint(_("BOQ execution summary updated successfully"), alert=True)
        except Exception as e:
            frappe.log_error(f"Error updating BOQ execution summary: {str(e)}", "IPC BOQ Update")
```

### 2. استدعاء الدالة عند `on_submit()`

```python
def on_submit(self):
    """On submit, update status"""
    self.status = "Approved"
    self.approval_date = nowdate()
    self.update_project_financials()
    self.update_boq_execution_summary()  # ✅ جديد
```

### 3. استدعاء الدالة عند `on_cancel()`

```python
def on_cancel(self):
    """On cancel"""
    self.status = "Cancelled"
    self.update_project_financials()
    self.update_boq_execution_summary()  # ✅ جديد
```

---

## ملخص التنفيذ في BOQ

### الحقول المحدثة تلقائياً

| الحقل | الوصف | الحساب |
|-------|-------|--------|
| **Total Executed Value** | القيمة المنفذة الإجمالية | مجموع جميع المستخلصات المعتمدة |
| **Total Remaining Value** | القيمة المتبقية | قيمة العقد - القيمة المنفذة |
| **Execution Percentage** | نسبة التنفيذ % | (القيمة المنفذة / قيمة العقد) × 100 |

### الاستعلام المستخدم

```sql
SELECT COALESCE(SUM(gross_amount), 0) as total_executed
FROM `tabInterim Certificate`
WHERE boq = %s
    AND docstatus = 1
```

---

## كيفية العمل

### السيناريو 1: اعتماد مستخلص جديد

```
1. المستخدم يفتح IPC
2. يضغط Submit
3. النظام:
   ✅ يعتمد المستخلص
   ✅ يحدث حالة المستخلص إلى "Approved"
   ✅ يحدث تاريخ الاعتماد
   ✅ يحدث المالية في المشروع
   ✅ يحدث ملخص التنفيذ في BOQ
4. رسالة تأكيد: "تم تحديث ملخص التنفيذ في المقايسة بنجاح"
```

### السيناريو 2: إلغاء مستخلص

```
1. المستخدم يفتح IPC معتمد
2. يضغط Cancel
3. النظام:
   ✅ يلغي المستخلص
   ✅ يحدث حالة المستخلص إلى "Cancelled"
   ✅ يحدث المالية في المشروع
   ✅ يحدث ملخص التنفيذ في BOQ (يطرح قيمة المستخلص)
4. رسالة تأكيد: "تم تحديث ملخص التنفيذ في المقايسة بنجاح"
```

---

## مثال عملي

### البيانات الأولية

```
BOQ:
- إجمالي قيمة العقد: 1,000,000 د.ل
- القيمة المنفذة: 0 د.ل
- القيمة المتبقية: 1,000,000 د.ل
- نسبة التنفيذ: 0%
```

### بعد اعتماد المستخلص الأول

```
IPC-001:
- المبلغ الإجمالي: 200,000 د.ل
- الحالة: Approved

BOQ (محدث تلقائياً):
- إجمالي قيمة العقد: 1,000,000 د.ل
- القيمة المنفذة: 200,000 د.ل ✅
- القيمة المتبقية: 800,000 د.ل ✅
- نسبة التنفيذ: 20% ✅
```

### بعد اعتماد المستخلص الثاني

```
IPC-002:
- المبلغ الإجمالي: 150,000 د.ل
- الحالة: Approved

BOQ (محدث تلقائياً):
- إجمالي قيمة العقد: 1,000,000 د.ل
- القيمة المنفذة: 350,000 د.ل ✅
- القيمة المتبقية: 650,000 د.ل ✅
- نسبة التنفيذ: 35% ✅
```

### بعد إلغاء المستخلص الثاني

```
IPC-002:
- الحالة: Cancelled

BOQ (محدث تلقائياً):
- إجمالي قيمة العقد: 1,000,000 د.ل
- القيمة المنفذة: 200,000 د.ل ✅ (عاد للقيمة السابقة)
- القيمة المتبقية: 800,000 د.ل ✅
- نسبة التنفيذ: 20% ✅
```

---

## الملفات المعدلة

### 1. interim_certificate.py
```python
# إضافة:
- دالة update_boq_execution_summary()
- استدعاء الدالة في on_submit()
- استدعاء الدالة في on_cancel()
```

### 2. ar.csv
```csv
# إضافة ترجمة:
BOQ execution summary updated successfully,تم تحديث ملخص التنفيذ في المقايسة بنجاح,
```

---

## الفوائد

### ✅ للمستخدم
1. **تحديث تلقائي** - لا حاجة لفتح BOQ يدوياً
2. **دقة البيانات** - ملخص التنفيذ دائماً محدث
3. **توفير الوقت** - لا حاجة لخطوات إضافية
4. **رسالة تأكيد** - المستخدم يعرف أن التحديث تم

### ✅ للنظام
1. **تكامل البيانات** - BOQ و IPC متزامنان
2. **معالجة الأخطاء** - تسجيل الأخطاء في Error Log
3. **أداء محسّن** - استخدام `db_update()` بدلاً من `save()`
4. **موثوقية** - التحديث يحدث في نفس المعاملة

---

## التحقق

### من الواجهة

#### 1. اعتماد مستخلص
```
1. افتح Interim Certificate
2. اضغط Submit
3. تحقق من:
   ✅ رسالة: "تم تحديث ملخص التنفيذ في المقايسة بنجاح"
   ✅ افتح BOQ المرتبط
   ✅ تحقق من تحديث:
      - القيمة المنفذة
      - القيمة المتبقية
      - نسبة التنفيذ
```

#### 2. إلغاء مستخلص
```
1. افتح Interim Certificate معتمد
2. اضغط Cancel
3. تحقق من:
   ✅ رسالة: "تم تحديث ملخص التنفيذ في المقايسة بنجاح"
   ✅ افتح BOQ المرتبط
   ✅ تحقق من تحديث القيم (يجب أن تعود للقيم السابقة)
```

### من الكود

```python
# اختبار التحديث
ipc = frappe.get_doc("Interim Certificate", "IPC-001")
boq_before = frappe.get_doc("BOQ", ipc.boq)
print(f"Before: {boq_before.total_executed_value}")

ipc.submit()

boq_after = frappe.get_doc("BOQ", ipc.boq)
print(f"After: {boq_after.total_executed_value}")
# يجب أن تزيد القيمة
```

---

## معالجة الأخطاء

### في حالة حدوث خطأ

```python
try:
    boq_doc = frappe.get_doc("BOQ", self.boq)
    boq_doc.calculate_execution_summary()
    boq_doc.db_update()
    frappe.msgprint(_("BOQ execution summary updated successfully"), alert=True)
except Exception as e:
    frappe.log_error(f"Error updating BOQ execution summary: {str(e)}", "IPC BOQ Update")
```

### الأخطاء المحتملة
1. **BOQ محذوف** - يتم تسجيل الخطأ فقط، لا يوقف العملية
2. **أذونات غير كافية** - يتم تسجيل الخطأ
3. **خطأ في الحساب** - يتم تسجيل الخطأ

---

## الخطوات المنفذة

1. ✅ تحليل المشكلة
2. ✅ إضافة دالة `update_boq_execution_summary()`
3. ✅ استدعاء الدالة في `on_submit()`
4. ✅ استدعاء الدالة في `on_cancel()`
5. ✅ إضافة ترجمة الرسالة
6. ✅ مسح الكاش
7. ✅ إعادة تشغيل النظام

---

## التاريخ

- **التاريخ**: 2025-11-21
- **الموقع**: telal.erp.com.ly
- **الحالة**: ✅ مكتمل
- **الملف المعدل**: `interim_certificate.py`

---

## 🎉 النظام جاهز!

الآن عند اعتماد أو إلغاء مستخلص، يتم تحديث ملخص التنفيذ في المقايسة تلقائياً!

**جرّب الآن**:
1. افتح Interim Certificate
2. اضغط Submit
3. ستظهر رسالة: "تم تحديث ملخص التنفيذ في المقايسة بنجاح" ✅
4. افتح BOQ المرتبط
5. تحقق من تحديث القيم! ✨
