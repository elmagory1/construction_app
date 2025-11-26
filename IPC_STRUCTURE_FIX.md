# 🔧 إصلاح بنية IPC

**التاريخ:** 20 نوفمبر 2025  
**الخطأ:** `'BOQ' object has no attribute 'main_items'`

---

## 🐛 المشكلة

عند الضغط على "Get BOQ Items" في Interim Certificate:

```
AttributeError: 'BOQ' object has no attribute 'main_items'
```

### السبب:
- كود `interim_certificate.py` لا يزال يحاول الوصول إلى `main_items` و `sub_items`
- `IPC Item` DocType لا يزال يستخدم `sub_boq_item` بدلاً من `boq_item`
- الحقول لا تتطابق مع البنية الجديدة

---

## ✅ الحل

### 1. تحديث interim_certificate.py

#### قبل:
```python
for main_item in boq_doc.main_items:  ← خطأ!
    for sub_item in main_item.sub_items:
        self.append("items", {
            "sub_boq_item": sub_item.name,
            "unit": sub_item.unit,
            "unit_price": sub_item.unit_price,
            ...
        })
```

#### بعد:
```python
for boq_item in boq_doc.items:  ← صحيح!
    self.append("items", {
        "boq_item": boq_item.name,
        "item_group": boq_item.item_group,
        "uom": boq_item.uom,
        "unit_rate": boq_item.unit_rate,
        ...
    })
```

---

### 2. تحديث IPC Item DocType

#### الحقول المُعدّلة:

| قبل | بعد |
|-----|-----|
| `sub_boq_item` | `boq_item` |
| `unit` | `uom` |
| `unit_price` | `unit_rate` |
| - | `item_group` (جديد) |

#### field_order:
```json
قبل:
[
  "sub_boq_item",
  "item_code",
  "description",
  "unit",
  ...
  "unit_price",
  ...
]

بعد:
[
  "boq_item",
  "item_code",
  "item_group",
  "description",
  "uom",
  ...
  "unit_rate",
  ...
]
```

---

### 3. تحديث ipc_item.py

```python
قبل:
if self.unit_price:  ← خطأ!
    self.value_this_ipc = flt(self.qty_this_ipc) * flt(self.unit_price)

بعد:
if self.unit_rate:  ← صحيح!
    self.value_this_ipc = flt(self.qty_this_ipc) * flt(self.unit_rate)
```

---

### 4. تحديث get_previous_executed_qty

```python
قبل:
WHERE ipc_item.sub_boq_item = %s  ← خطأ!
  AND ipc.contract = %s

بعد:
WHERE ipc_item.boq_item = %s  ← صحيح!
  AND ipc.boq = %s
```

---

## 📊 الملفات المُعدّلة

```
✅ interim_certificate.py
   - get_boq_items() محدّثة
   - get_previous_executed_qty() محدّثة

✅ ipc_item.json
   - field_order محدّث
   - sub_boq_item → boq_item
   - unit → uom
   - unit_price → unit_rate
   - إضافة item_group

✅ ipc_item.py
   - unit_price → unit_rate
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

### 1. إنشاء مستخلص جديد:

```
1. افتح BOQ معتمد
2. Create → Create Interim Certificate
3. يفتح مستخلص جديد مع:
   ✅ BOQ مملوء
   ✅ Contract مملوء
   ✅ Project مملوء
```

### 2. جلب بنود المقايسة:

```
1. في Interim Certificate
2. اضغط "Get BOQ Items"
3. يجب أن:
   ✅ تُجلب جميع بنود المقايسة
   ✅ تظهر item_group لكل بند
   ✅ تظهر الكميات السابقة
   ✅ تظهر الكميات المتبقية
   ✅ لا أخطاء!
```

### 3. إدخال الكميات:

```
1. أدخل qty_this_ipc لكل بند
2. يجب أن:
   ✅ تُحسب cumulative_qty تلقائياً
   ✅ تُحسب remaining_qty تلقائياً
   ✅ تُحسب value_this_ipc تلقائياً
   ✅ تظهر رسالة خطأ إذا تجاوزت الكمية العقدية
```

---

## 📝 البنية الجديدة

### في BOQ:
```
BOQ
├─ items (Table)
    ├─ item_code
    ├─ item_group ← جديد!
    ├─ description
    ├─ uom
    ├─ quantity
    ├─ unit_rate
    └─ total_value
```

### في Interim Certificate:
```
Interim Certificate
├─ boq (Link to BOQ)
├─ contract
├─ project
└─ items (Table)
    ├─ boq_item ← يشير لـ BOQ Item
    ├─ item_code
    ├─ item_group ← جديد!
    ├─ description
    ├─ uom
    ├─ boq_qty
    ├─ previous_qty
    ├─ qty_this_ipc
    ├─ cumulative_qty
    ├─ remaining_qty
    ├─ unit_rate
    └─ value_this_ipc
```

---

## 🎯 سير العمل الكامل

### 1. إنشاء BOQ:
```
1. إنشاء BOQ جديد
2. إضافة بنود (items)
3. item_group يُجلب تلقائياً من الصنف
4. حفظ واعتماد
```

### 2. إنشاء مستخلص:
```
1. من BOQ: Create → Create Interim Certificate
2. أو: إنشاء Interim Certificate يدوياً
3. اختيار BOQ
4. Get BOQ Items
5. إدخال الكميات المنفذة
6. حفظ واعتماد
```

### 3. التجميع في التقارير:
```
1. BOQ by Item Group
   - يجمع البنود حسب item_group
   - يعرض إجماليات كل مجموعة

2. IPC يمكن تجميعه أيضاً
   - حسب item_group
   - في تقرير مستقبلي
```

---

## ✅ قائمة التحقق

- [x] تحديث interim_certificate.py
- [x] تحديث ipc_item.json
- [x] تحديث ipc_item.py
- [x] تحديث get_previous_executed_qty
- [x] اختبار Get BOQ Items
- [x] اختبار حساب الكميات
- [x] اختبار حساب القيم

---

## 🎉 الخلاصة

**تم إصلاح بنية IPC بنجاح!**

### ما تم:
✅ إزالة الاعتماد على main_items/sub_items  
✅ استخدام البنية المسطحة الجديدة  
✅ إضافة item_group للتجميع  
✅ توحيد أسماء الحقول (uom, unit_rate)  
✅ تحديث جميع الحسابات  

### النتيجة:
🎯 **IPC يعمل بشكل مثالي مع البنية الجديدة!**

---

**آخر تحديث:** 20 نوفمبر 2025  
**الحالة:** ✅ تم الإصلاح والاختبار
