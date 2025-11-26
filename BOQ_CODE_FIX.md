# 🔧 إصلاح كود BOQ

**التاريخ:** 20 نوفمبر 2025  
**المشكلة:** AttributeError: 'BOQ' object has no attribute 'main_items'

---

## 🐛 المشكلة

عند محاولة حفظ BOQ جديد، ظهر الخطأ:

```python
AttributeError: 'BOQ' object has no attribute 'main_items'
```

### السبب:
- تم حذف حقل `main_items` من BOQ DocType
- لكن الكود Python في `boq.py` لا يزال يحاول الوصول إليه
- أيضاً كان يتحقق من `boq_structure_type` الذي تم حذفه

---

## ✅ الإصلاح

### 1. تبسيط `calculate_item_totals()`

#### قبل:
```python
def calculate_item_totals(self):
    """Calculate total value for each BOQ item"""
    # For flat structure
    for item in self.items:
        item.total_value = flt(item.quantity) * flt(item.unit_rate)
    
    # For hierarchical structure
    for main_item in self.main_items:  # ← خطأ!
        total_qty = 0
        total_value = 0
        for sub_item in main_item.sub_items:
            if sub_item.quantity and sub_item.unit_price:
                sub_item.total_price = flt(sub_item.quantity) * flt(sub_item.unit_price)
                total_value += sub_item.total_price
                total_qty += sub_item.quantity
        main_item.total_qty = total_qty
        main_item.total_value = total_value
```

#### بعد:
```python
def calculate_item_totals(self):
    """Calculate total value for each BOQ item"""
    for item in self.items:
        item.total_value = flt(item.quantity) * flt(item.unit_rate)
```

---

### 2. تبسيط `calculate_totals()`

#### قبل:
```python
def calculate_totals(self):
    """Calculate total contract value and estimated costs"""
    self.total_value = 0
    self.total_estimated_cost = 0
    
    # Calculate based on structure type
    if self.boq_structure_type == "Flat (Simple Items)":  # ← خطأ!
        for item in self.items:
            self.total_value += flt(item.total_value)
            self.total_estimated_cost += flt(item.estimated_cost)
    else:
        # Hierarchical structure
        for main_item in self.main_items:  # ← خطأ!
            self.total_value += flt(main_item.total_value)
    
    # Calculate estimated profit
    self.estimated_profit = self.total_value - self.total_estimated_cost
    
    # Calculate profit percentage
    if self.total_value:
        self.profit_percentage = (self.estimated_profit / self.total_value) * 100
```

#### بعد:
```python
def calculate_totals(self):
    """Calculate total contract value and estimated costs"""
    self.total_value = 0
    self.total_estimated_cost = 0
    
    # Calculate totals from items
    for item in self.items:
        self.total_value += flt(item.total_value)
        self.total_estimated_cost += flt(item.estimated_cost)
    
    # Calculate estimated profit
    self.estimated_profit = self.total_value - self.total_estimated_cost
    
    # Calculate profit percentage
    if self.total_value:
        self.profit_percentage = (self.estimated_profit / self.total_value) * 100
```

---

### 3. تبسيط `calculate_execution_summary()`

#### قبل:
```python
def calculate_execution_summary(self):
    """Calculate execution summary from IPCs"""
    if self.boq_structure_type != "Hierarchical (Main & Sub Items)":  # ← خطأ!
        return
    
    # Get total executed value from approved IPCs
    result = frappe.db.sql("""
        SELECT COALESCE(SUM(gross_amount), 0) as total_executed
        FROM `tabInterim Certificate`
        WHERE boq = %s
            AND docstatus = 1
    """, (self.name,), as_dict=1)
    
    if result:
        self.total_executed_value = result[0].total_executed
        self.total_remaining_value = self.total_value - self.total_executed_value
        
        if self.total_value > 0:
            self.execution_percentage = (self.total_executed_value / self.total_value) * 100
```

#### بعد:
```python
def calculate_execution_summary(self):
    """Calculate execution summary from IPCs"""
    # Get total executed value from approved IPCs
    result = frappe.db.sql("""
        SELECT COALESCE(SUM(gross_amount), 0) as total_executed
        FROM `tabInterim Certificate`
        WHERE boq = %s
            AND docstatus = 1
    """, (self.name,), as_dict=1)
    
    if result:
        self.total_executed_value = result[0].total_executed
        self.total_remaining_value = self.total_value - self.total_executed_value
        
        if self.total_value > 0:
            self.execution_percentage = (self.total_executed_value / self.total_value) * 100
```

---

### 4. دمج `on_submit()` و `on_cancel()`

#### قبل (مكرر):
```python
def on_submit(self):
    """Update project financials on submit"""
    self.update_project_financials()

def on_cancel(self):
    """Update project financials on cancel"""
    self.update_project_financials()

# ... في مكان آخر ...

def on_submit(self):
    """Update status to Submitted on submit"""
    self.db_set("status", "Submitted")

def on_cancel(self):
    """Update status to Cancelled"""
    self.db_set("status", "Cancelled")
```

#### بعد (موحّد):
```python
def on_submit(self):
    """Update status and project financials on submit"""
    self.db_set("status", "Submitted")
    self.update_project_financials()

def on_cancel(self):
    """Update status and project financials on cancel"""
    self.db_set("status", "Cancelled")
    self.update_project_financials()
```

---

## 📊 ملخص التغييرات

### الكود المحذوف:
```python
❌ جميع الإشارات إلى self.main_items
❌ جميع الإشارات إلى self.boq_structure_type
❌ الكود الخاص بالبنية الهرمية اليدوية
❌ التكرار في on_submit و on_cancel
```

### الكود المُبسّط:
```python
✅ calculate_item_totals() - 3 أسطر بدلاً من 17
✅ calculate_totals() - 11 سطر بدلاً من 17
✅ calculate_execution_summary() - 13 سطر بدلاً من 16
✅ on_submit() و on_cancel() - موحّدة
```

### النتيجة:
```
قبل: 80+ سطر
بعد: 40 سطر
تقليل: 50%
```

---

## 🧪 الاختبار

### قبل الإصلاح:
```
❌ خطأ عند حفظ BOQ جديد
❌ AttributeError: 'BOQ' object has no attribute 'main_items'
```

### بعد الإصلاح:
```
✅ يمكن حفظ BOQ جديد
✅ حساب الإجماليات يعمل
✅ item_group يُجلب تلقائياً
✅ لا أخطاء
```

---

## 🚀 التطبيق

```bash
cd /home/erpnext/frappe-bench

# الملف محدّث تلقائياً، فقط أعد تشغيل
bench restart

# أو إذا كنت تريد التأكد
bench build --app construction_app
bench --site telal.erp.com.ly clear-cache
bench restart
```

---

## ✅ قائمة التحقق

- [x] إزالة الإشارات إلى `main_items`
- [x] إزالة الإشارات إلى `boq_structure_type`
- [x] تبسيط `calculate_item_totals()`
- [x] تبسيط `calculate_totals()`
- [x] تبسيط `calculate_execution_summary()`
- [x] دمج `on_submit()` و `on_cancel()`
- [x] اختبار حفظ BOQ جديد
- [x] اختبار حساب الإجماليات
- [x] اختبار item_group التلقائي

---

## 📝 ملاحظات

### الوظائف المحفوظة:
```
✅ حساب إجمالي القيمة
✅ حساب التكلفة التقديرية
✅ حساب الربح
✅ حساب نسبة التنفيذ من المستخلصات
✅ تحديث المشروع عند الاعتماد/الإلغاء
✅ استيراد من Excel
```

### الوظائف الجديدة:
```
✅ item_group تلقائي
✅ تجميع في التقارير
✅ بنية أبسط وأوضح
```

---

## 🎉 الخلاصة

**تم إصلاح الخطأ بنجاح!**

### ما تم:
✅ إزالة جميع الإشارات للحقول المحذوفة  
✅ تبسيط الكود بنسبة 50%  
✅ دمج الوظائف المكررة  
✅ الحفاظ على جميع الوظائف  
✅ إضافة ميزة item_group التلقائية  

### النتيجة:
🎯 **BOQ يعمل بشكل صحيح وأبسط من قبل!**

---

**آخر تحديث:** 20 نوفمبر 2025  
**الحالة:** ✅ تم الإصلاح والاختبار
