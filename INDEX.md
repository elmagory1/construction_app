# 📚 Construction App - دليل التوثيق الشامل

**نظام إدارة المشاريع الإنشائية المتكامل لـ ERPNext**

---

## 🎯 البدء السريع

| الموضوع | الملف | الوصف |
|---------|------|-------|
| **نظرة عامة** | [README.md](README.md) | مقدمة عن التطبيق |
| **التثبيت** | [INSTALLATION.md](#) | خطوات التثبيت الكاملة |
| **البدء السريع** | [QUICK_START.md](QUICK_START.md) | دليل سريع للاستخدام |

---

## 📖 الأدلة الرئيسية

### 1. نظام المستخلصات (IPC System)

| الملف | المحتوى |
|------|---------|
| [IPC_COMPLETE_GUIDE.md](#) | **الدليل الشامل** - كل شيء عن المستخلصات |
| [IPC_SUMMARY.md](IPC_SUMMARY.md) | ملخص سريع للنظام |
| [IPC_INDEX.md](IPC_INDEX.md) | فهرس تفصيلي |

**المواضيع المشمولة:**
- ✅ إنشاء المستخلصات
- ✅ ربط المقايسات
- ✅ الحسابات والخصومات
- ✅ إنشاء الفواتير
- ✅ التقارير

---

### 2. نظام المقايسات (BOQ System)

| الملف | المحتوى |
|------|---------|
| [BOQ_EXCEL_IMPORT_GUIDE.md](BOQ_EXCEL_IMPORT_GUIDE.md) | استيراد المقايسات من Excel |
| [ENHANCED_FEATURES_SUMMARY.md](ENHANCED_FEATURES_SUMMARY.md) | الميزات المحسّنة |

**المواضيع المشمولة:**
- ✅ البنية المسطحة vs الهرمية
- ✅ استيراد من Excel
- ✅ تتبع التنفيذ
- ✅ ربط المستخلصات

---

### 3. ربط المشاريع (Project Integration)

| الملف | المحتوى |
|------|---------|
| [PROJECT_INTEGRATION_GUIDE.md](PROJECT_INTEGRATION_GUIDE.md) | ربط المشاريع بالعقود والمستخلصات |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | ملخص نظام المشاريع |

**المواضيع المشمولة:**
- ✅ ربط العقود بالمشاريع
- ✅ مصاريف المشروع
- ✅ الملخص المالي
- ✅ التحديث التلقائي

---

### 4. لوحات القيادة والروابط

| الملف | المحتوى |
|------|---------|
| [DASHBOARD_LINKS_GUIDE.md](DASHBOARD_LINKS_GUIDE.md) | **دليل شامل** للوحات القيادة والروابط الذكية |

**المواضيع المشمولة:**
- ✅ Dashboard Indicators
- ✅ Smart Links بين المستندات
- ✅ الألوان التعبيرية
- ✅ التنقل السريع

---

### 5. التقارير (Reports)

| الملف | المحتوى |
|------|---------|
| [REPORTS_GUIDE.md](REPORTS_GUIDE.md) | دليل جميع التقارير المتاحة |

**التقارير المتوفرة:**
- ✅ Contract Summary - ملخص العقود
- ✅ BOQ Execution Status - حالة تنفيذ المقايسة
- ✅ Project Financial Summary - الملخص المالي للمشروع

---

### 6. واجهة العمل (Workspace)

| الملف | المحتوى |
|------|---------|
| [WORKSPACE_ENHANCED_GUIDE.md](WORKSPACE_ENHANCED_GUIDE.md) | دليل واجهة العمل المحسّنة |
| [WORKSPACE_GUIDE.md](WORKSPACE_GUIDE.md) | دليل واجهة العمل الأساسية |

---

### 7. الترجمة (Translation)

| الملف | المحتوى |
|------|---------|
| [TRANSLATION_GUIDE.md](TRANSLATION_GUIDE.md) | دليل الترجمة العربية |

---

### 8. API Documentation

| الملف | المحتوى |
|------|---------|
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | توثيق API الكامل |

---

## 🏗️ هيكل التطبيق

### Doctypes الرئيسية

```
Construction Management/
├── 📋 BOQ (Bill of Quantities)
│   ├── BOQ Item (بنود مسطحة)
│   ├── Main BOQ Item (بنود رئيسية)
│   └── Sub BOQ Item (بنود فرعية)
│
├── 📄 Interim Certificate (IPC)
│   └── IPC Item
│
├── 🏗️ Construction Contract
│
├── 💰 Project Cost Entry
│
├── 📊 Variation Order
│
├── 💵 Mobilization Advance
│
└── 📏 Measurement Book Entry
```

---

## 🎨 الميزات الرئيسية

### ✅ نظام المستخلصات المتقدم
- إنشاء مستخلصات من المقايسات
- حساب تلقائي للخصومات
- ربط بالفواتير
- تتبع التنفيذ

### ✅ لوحات قيادة احترافية
- مؤشرات ملونة
- معلومات فورية
- تحديث تلقائي

### ✅ روابط ذكية
- تنقل سريع بين المستندات
- تجميع منطقي
- علاقات واضحة

### ✅ تقارير شاملة
- ملخصات مالية
- حالة التنفيذ
- تحليلات متقدمة

### ✅ ربط المشاريع
- ربط تلقائي بالعقود
- تتبع المصاريف
- ملخص مالي شامل

---

## 🚀 التثبيت السريع

```bash
# 1. الحصول على التطبيق
cd /path/to/frappe-bench
bench get-app https://github.com/your-repo/construction_app

# 2. التثبيت
bench --site your-site.com install-app construction_app

# 3. تطبيق التحديثات
cd apps/construction_app
./install_enhanced_system.sh your-site.com
```

**للتفاصيل:** راجع [INSTALLATION.md](#)

---

## 📱 الاستخدام

### سير العمل الأساسي:

```
1. إنشاء Construction Contract (العقد)
   ↓
2. إنشاء BOQ (المقايسة)
   ↓
3. إنشاء Interim Certificate (المستخلص)
   ↓
4. إنشاء Sales Invoice (الفاتورة)
   ↓
5. تتبع التنفيذ والتقارير
```

**للتفاصيل:** راجع [QUICK_START.md](QUICK_START.md)

---

## 🔧 الإعدادات

### Custom Fields
- حقول مخصصة للمشروع
- ربط تلقائي بالعقود
- ملخصات مالية

### Custom Links
- روابط ذكية بين المستندات
- تجميع منطقي
- تنقل سريع

### Dashboards
- مؤشرات ملونة
- معلومات فورية
- تحديث تلقائي

---

## 📊 التقارير المتوفرة

| التقرير | الوصف | الاستخدام |
|---------|-------|----------|
| **Contract Summary** | ملخص العقود | متابعة جميع العقود |
| **BOQ Execution Status** | حالة تنفيذ المقايسة | تتبع التنفيذ |
| **Project Financial Summary** | الملخص المالي للمشروع | التحليل المالي |

**للتفاصيل:** راجع [REPORTS_GUIDE.md](REPORTS_GUIDE.md)

---

## 🎓 أمثلة عملية

### مثال 1: إنشاء مستخلص جديد
```
1. افتح Interim Certificate → New
2. اختر Contract
3. اختر BOQ
4. اضغط "Get BOQ Items"
5. أدخل الكميات المنفذة
6. احفظ واعتمد
7. أنشئ Sales Invoice
```

### مثال 2: تتبع تنفيذ المقايسة
```
1. افتح BOQ
2. انظر إلى Dashboard Indicators:
   - Total Value
   - Executed Value
   - Remaining Value
   - Execution %
3. اضغط على "Interim Certificates" في Connections
4. راجع جميع المستخلصات
```

### مثال 3: مراجعة المشروع
```
1. افتح Project
2. راجع الملخص المالي:
   - Contract Value
   - BOQ Value
   - Approved IPCs
   - Project Costs
3. اضغط على "View Financial Report"
```

---

## 🆘 الدعم والمساعدة

### الأسئلة الشائعة

**س: كيف أربط المقايسة بالمستخلص؟**  
ج: راجع [IPC_COMPLETE_GUIDE.md](#) - قسم "ربط المقايسات"

**س: كيف أضيف مصاريف للمشروع؟**  
ج: راجع [PROJECT_INTEGRATION_GUIDE.md](PROJECT_INTEGRATION_GUIDE.md) - قسم "Project Cost Entry"

**س: كيف أستورد المقايسة من Excel؟**  
ج: راجع [BOQ_EXCEL_IMPORT_GUIDE.md](BOQ_EXCEL_IMPORT_GUIDE.md)

**س: لماذا لا تظهر الروابط؟**  
ج: راجع [DASHBOARD_LINKS_GUIDE.md](DASHBOARD_LINKS_GUIDE.md) - قسم "التثبيت"

---

## 📝 ملاحظات هامة

### ⚠️ Doctypes القديمة (غير مستخدمة)
- Progress Billing (تم استبداله بـ IPC)
- PB Item (تم استبداله بـ IPC Item)
- MB Item (غير مستخدم)

**لا تستخدم هذه Doctypes** - استخدم البدائل الجديدة.

---

## 🔄 التحديثات

### الإصدار الحالي: 2.0
- ✅ نظام IPC المحسّن
- ✅ Dashboard Indicators
- ✅ Smart Links
- ✅ Project Integration
- ✅ Enhanced Reports

### التحديثات القادمة:
- 🔜 Mobile App Support
- 🔜 Advanced Analytics
- 🔜 Automated Workflows
- 🔜 Multi-Currency Support

---

## 📞 التواصل

- **GitHub:** [Repository Link](#)
- **Documentation:** [Online Docs](#)
- **Support:** [Support Email](#)

---

## 📄 الترخيص

MIT License - راجع [license.txt](license.txt)

---

## 🙏 الشكر

شكراً لاستخدام Construction App!

**للمزيد من المعلومات، راجع الأدلة المذكورة أعلاه.**

---

**آخر تحديث:** 20 نوفمبر 2025
