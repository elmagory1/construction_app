# 🏗️ Construction App

**نظام إدارة المشاريع الإنشائية المتكامل لـ ERPNext**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![ERPNext](https://img.shields.io/badge/ERPNext-v14%2B-orange.svg)](https://erpnext.com)

---

## 🎯 نظرة عامة

**Construction App** هو تطبيق شامل لإدارة المشاريع الإنشائية في ERPNext، يوفر:

- ✅ **إدارة العقود الإنشائية** - تتبع كامل للعقود والمقاولين
- ✅ **نظام المقايسات (BOQ)** - بنية مسطحة وهرمية مع استيراد Excel
- ✅ **المستخلصات (IPC)** - نظام متقدم للمستخلصات والمطالبات
- ✅ **ربط المشاريع** - تكامل كامل مع نظام المشاريع في ERPNext
- ✅ **لوحات قيادة احترافية** - مؤشرات ملونة ومعلومات فورية
- ✅ **روابط ذكية** - تنقل سريع بين المستندات المرتبطة
- ✅ **تقارير شاملة** - تحليلات مالية وتنفيذية متقدمة
- ✅ **مصاريف المشروع** - تتبع جميع تكاليف المشروع
- ✅ **أوامر التغيير** - إدارة Variation Orders
- ✅ **سلف التعبئة** - إدارة Mobilization Advances

---

## 📚 التوثيق الكامل

**📖 [INDEX.md](INDEX.md) - دليل التوثيق الشامل**

### الأدلة الرئيسية:
- 🚀 [QUICK_START.md](QUICK_START.md) - البدء السريع
- 📄 [IPC System Guide](IPC_SUMMARY.md) - نظام المستخلصات
- 📋 [BOQ Import Guide](BOQ_EXCEL_IMPORT_GUIDE.md) - استيراد المقايسات
- 🔗 [Dashboard & Links Guide](DASHBOARD_LINKS_GUIDE.md) - لوحات القيادة والروابط
- 📊 [Reports Guide](REPORTS_GUIDE.md) - دليل التقارير
- 🏗️ [Project Integration](PROJECT_INTEGRATION_GUIDE.md) - ربط المشاريع
- 🌐 [Translation Guide](TRANSLATION_GUIDE.md) - الترجمة العربية

---

## 🚀 التثبيت

### المتطلبات
- ERPNext v14 أو أحدث
- Frappe Framework v14 أو أحدث

### التثبيت الأساسي

```bash
# 1. الحصول على التطبيق
cd /path/to/frappe-bench
bench get-app https://github.com/your-repo/construction_app

# 2. التثبيت على الموقع
bench --site your-site.com install-app construction_app

# 3. تطبيق الترحيلات
bench --site your-site.com migrate
```

### التثبيت المحسّن (مع جميع الميزات)

```bash
cd /path/to/frappe-bench/apps/construction_app
./install_enhanced_system.sh your-site.com
```

هذا السكريبت سيقوم بـ:
- ✅ تطبيق الترحيلات
- ✅ إنشاء الحقول المخصصة
- ✅ إضافة الروابط الذكية
- ✅ تحديث المشاريع الموجودة
- ✅ بناء الأصول
- ✅ إعادة التشغيل

---

## 🎯 الميزات الرئيسية

### 1. نظام المقايسات (BOQ)

```
✅ بنية مسطحة (Flat Structure)
✅ بنية هرمية (Hierarchical Structure)
   - بنود رئيسية (Main Items)
   - بنود فرعية (Sub Items)
✅ استيراد من Excel
✅ تتبع التنفيذ
✅ Dashboard Indicators
```

### 2. نظام المستخلصات (IPC)

```
✅ إنشاء من المقايسات
✅ حساب تلقائي:
   - الكميات التراكمية
   - الخصومات (Retention, Mobilization)
   - الضرائب
✅ إنشاء فواتير تلقائي
✅ تتبع الاستلام
✅ Dashboard Indicators
```

### 3. ربط المشاريع

```
✅ ربط تلقائي بالعقود
✅ ملخص مالي شامل:
   - قيمة العقد
   - قيمة المقايسات
   - المستخلصات المعتمدة
   - مصاريف المشروع
✅ تحديث تلقائي
✅ Custom Fields
```

### 4. لوحات القيادة

```
✅ مؤشرات ملونة (Color Indicators)
✅ معلومات فورية
✅ تحديث تلقائي
✅ ألوان تعبيرية عن الحالة
```

### 5. الروابط الذكية

```
✅ تنقل سريع بين المستندات
✅ تجميع منطقي
✅ علاقات واضحة
✅ Connections Panel
```

---

## 📊 Doctypes الرئيسية

| DocType | الوصف | الحالة |
|---------|-------|--------|
| **Construction Contract** | إدارة العقود الإنشائية | ✅ نشط |
| **BOQ** | المقايسات (مسطحة/هرمية) | ✅ نشط |
| **Main BOQ Item** | البنود الرئيسية | ✅ نشط |
| **Sub BOQ Item** | البنود الفرعية | ✅ نشط |
| **Interim Certificate** | المستخلصات | ✅ نشط |
| **IPC Item** | بنود المستخلص | ✅ نشط |
| **Project Cost Entry** | مصاريف المشروع | ✅ نشط |
| **Variation Order** | أوامر التغيير | ✅ نشط |
| **Mobilization Advance** | سلف التعبئة | ✅ نشط |

---

## 📈 التقارير

| التقرير | الوصف |
|---------|-------|
| **Contract Summary** | ملخص جميع العقود مع القيم والتنفيذ |
| **BOQ Execution Status** | حالة تنفيذ المقايسة بالتفصيل |
| **Project Financial Summary** | الملخص المالي الشامل للمشروع |

---

## 🎨 سير العمل

```
1. إنشاء Construction Contract
   ↓
2. إنشاء BOQ (مقايسة)
   - استيراد من Excel (اختياري)
   - إضافة بنود يدوياً
   ↓
3. إنشاء Interim Certificate (مستخلص)
   - استيراد بنود من BOQ
   - إدخال الكميات المنفذة
   ↓
4. اعتماد المستخلص
   ↓
5. إنشاء Sales Invoice (فاتورة)
   ↓
6. تتبع التنفيذ والتقارير
```

---

## 🔧 الإعداد والتخصيص

### Custom Fields
يضيف التطبيق حقول مخصصة لـ Project DocType:
- `construction_contract` - ربط بالعقد
- `contract_value` - قيمة العقد
- `total_boq_value` - إجمالي المقايسات
- `approved_ipcs_value` - المستخلصات المعتمدة
- `total_project_costs` - مصاريف المشروع
- `net_project_value` - صافي قيمة المشروع

### Custom Links
روابط ذكية بين:
- Contract ↔ BOQ ↔ IPC ↔ Project
- Project Cost Entry ↔ Journal Entry
- IPC ↔ Sales Invoice

---

## 🌐 الترجمة

التطبيق مترجم بالكامل للعربية:
- ✅ جميع Labels
- ✅ رسائل الأخطاء
- ✅ التقارير
- ✅ Dashboard Indicators

راجع [TRANSLATION_GUIDE.md](TRANSLATION_GUIDE.md) للتفاصيل.

---

## 🆘 الدعم

### الأسئلة الشائعة
راجع [INDEX.md](INDEX.md) - قسم "الدعم والمساعدة"

### المشاكل الشائعة
- **الروابط لا تظهر؟** → نفذ `install_enhanced_system.sh`
- **Dashboard فارغ؟** → تأكد من اعتماد المستند
- **لا يمكن استيراد Excel؟** → راجع [BOQ_EXCEL_IMPORT_GUIDE.md](BOQ_EXCEL_IMPORT_GUIDE.md)

---

## 🤝 المساهمة

### Pre-commit Setup

```bash
cd apps/construction_app
pre-commit install
```

الأدوات المستخدمة:
- ruff (Python linting)
- eslint (JavaScript linting)
- prettier (Code formatting)
- pyupgrade (Python modernization)

### CI/CD

- ✅ GitHub Actions للاختبارات
- ✅ Semgrep للأمان
- ✅ pip-audit للتبعيات

---

## 📄 الترخيص

MIT License - راجع [license.txt](license.txt)

---

## 🙏 الشكر

شكراً لاستخدام Construction App!

**للبدء:** راجع [QUICK_START.md](QUICK_START.md)  
**للتوثيق الكامل:** راجع [INDEX.md](INDEX.md)

---

**آخر تحديث:** نوفمبر 2025
