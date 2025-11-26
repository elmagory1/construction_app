# 📝 Changelog - Construction App

جميع التغييرات المهمة في هذا المشروع سيتم توثيقها في هذا الملف.

---

## [2.0.0] - 2025-11-20

### ✨ ميزات جديدة

#### نظام المستخلصات المحسّن (IPC System)
- ✅ إضافة `Interim Certificate` DocType جديد
- ✅ إضافة `IPC Item` DocType
- ✅ دعم البنية الهرمية للمقايسة (Main/Sub Items)
- ✅ حساب تلقائي للكميات التراكمية
- ✅ إنشاء فواتير مبيعات تلقائي
- ✅ تتبع الخصومات والضرائب

#### لوحات القيادة الاحترافية (Dashboard Indicators)
- ✅ مؤشرات ملونة في BOQ
- ✅ مؤشرات ملونة في Interim Certificate
- ✅ مؤشرات ملونة في Project Cost Entry
- ✅ تحديث تلقائي للمؤشرات
- ✅ ألوان تعبيرية عن الحالة

#### الروابط الذكية (Smart Links)
- ✅ روابط بين BOQ و IPC
- ✅ روابط بين Contract و Project
- ✅ روابط بين Project Cost Entry و Journal Entry
- ✅ تجميع منطقي للروابط
- ✅ تنقل سريع بين المستندات

#### ربط المشاريع (Project Integration)
- ✅ إضافة `Project Cost Entry` DocType
- ✅ حقول مخصصة للمشروع (Custom Fields)
- ✅ تحديث تلقائي للملخص المالي
- ✅ تقرير الملخص المالي للمشروع
- ✅ تتبع مصاريف المشروع

#### التقارير الجديدة
- ✅ Contract Summary Report
- ✅ BOQ Execution Status Report
- ✅ Project Financial Summary Report

#### الترجمة العربية
- ✅ 568+ ترجمة احترافية
- ✅ ترجمة جميع Doctypes والحقول
- ✅ ترجمة Dashboard Indicators
- ✅ ترجمة التقارير
- ✅ دعم RTL كامل

### 🔧 تحسينات

#### المقايسات (BOQ)
- ✅ دعم البنية المسطحة والهرمية
- ✅ استيراد من Excel محسّن
- ✅ تتبع التنفيذ التلقائي
- ✅ حساب القيم المنفذة والمتبقية

#### العقود (Contracts)
- ✅ ربط تلقائي بالمشاريع
- ✅ تتبع المستخلصات
- ✅ حساب نسبة الإنجاز

#### المشاريع (Projects)
- ✅ ملخص مالي شامل
- ✅ تتبع المقايسات والمستخلصات
- ✅ تتبع المصاريف
- ✅ حساب صافي القيمة

### 🐛 إصلاحات

- ✅ إصلاح مشاكل استيراد Excel في BOQ
- ✅ إصلاح حساب الكميات التراكمية
- ✅ إصلاح مشاكل الخصومات في المستخلصات
- ✅ إصلاح تحديث المشروع التلقائي

### 🗑️ إزالة

- ❌ حذف ملفات التوثيق المكررة (10 ملفات)
- ❌ إخفاء Doctypes القديمة (Progress Billing, PB Item, MB Item)
- ❌ حذف ملفات الإصلاحات القديمة

### 📚 التوثيق

- ✅ README.md محدّث وشامل
- ✅ INDEX.md - دليل توثيق كامل
- ✅ DASHBOARD_LINKS_GUIDE.md - دليل اللوحات والروابط
- ✅ TRANSLATION_GUIDE.md - دليل الترجمة الشامل
- ✅ APP_REVIEW_REPORT.md - تقرير المراجعة
- ✅ APP_STATUS.md - حالة التطبيق

---

## [1.0.0] - 2024-XX-XX

### ✨ الإصدار الأول

#### Doctypes الأساسية
- ✅ Construction Contract
- ✅ BOQ (Bill of Quantities)
- ✅ BOQ Item
- ✅ Progress Billing (قديم)
- ✅ PB Item (قديم)
- ✅ Measurement Book Entry
- ✅ Variation Order
- ✅ Mobilization Advance

#### التقارير الأساسية
- ✅ BOQ Summary Report
- ✅ Contract Financial Summary
- ✅ Progress Billing Summary

#### الميزات الأساسية
- ✅ إدارة العقود الإنشائية
- ✅ إنشاء المقايسات
- ✅ استيراد من Excel
- ✅ نظام المستخلصات الأساسي
- ✅ أوامر التغيير
- ✅ سلف التعبئة

---

## 🔮 الإصدارات القادمة

### [2.1.0] - 2025-11-20 (قيد التطوير)

#### ✨ ميزات جديدة

##### تبسيط وتحسين BOQ
- ✅ **إزالة خيار "Structure Type"** (Flat vs Hierarchical)
- ✅ بنية واحدة بسيطة فقط (Items)
- ✅ إضافة حقل `item_group` في BOQ Item
- ✅ جلب تلقائي من بيانات الصنف
- ✅ تقرير جديد: **BOQ by Item Group**
- ✅ عرض هرمي مجمّع حسب المجموعات تلقائياً
- ✅ حساب تلقائي لإجماليات كل مجموعة
- ✅ زر "View by Item Group" في BOQ
- ✅ دليل شامل: BOQ_GROUPING_GUIDE.md
- ✅ دليل الترحيل: BOQ_STRUCTURE_SIMPLIFICATION.md

#### مخطط له:
- 🔜 دعم Multi-Currency
- 🔜 Automated Workflows
- 🔜 Mobile App Support
- 🔜 Advanced Analytics
- 🔜 Document Attachments Management
- 🔜 Email Notifications
- 🔜 WhatsApp Integration
- 🔜 PDF Templates محسّنة

#### تحت الدراسة:
- 🤔 Resource Planning
- 🤔 Equipment Management
- 🤔 Subcontractor Management
- 🤔 Time Tracking
- 🤔 Quality Control Module
- 🤔 Safety Management

---

## 📊 إحصائيات الإصدارات

| الإصدار | التاريخ | Doctypes | Reports | Features |
|---------|---------|----------|---------|----------|
| **2.0.0** | 2025-11-20 | 15 | 6 | 20+ |
| **1.0.0** | 2024-XX-XX | 10 | 3 | 10+ |

---

## 🔗 الروابط

- **التوثيق:** [INDEX.md](INDEX.md)
- **التثبيت:** [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)
- **البدء السريع:** [QUICK_START.md](QUICK_START.md)
- **الترجمة:** [TRANSLATION_GUIDE.md](TRANSLATION_GUIDE.md)

---

## 📝 ملاحظات

### صيغة التسجيل

نتبع صيغة [Semantic Versioning](https://semver.org/):
- **MAJOR.MINOR.PATCH**
- **MAJOR:** تغييرات غير متوافقة مع الإصدارات السابقة
- **MINOR:** ميزات جديدة متوافقة
- **PATCH:** إصلاحات متوافقة

### الرموز المستخدمة

- ✨ ميزة جديدة
- 🔧 تحسين
- 🐛 إصلاح خطأ
- 🗑️ إزالة
- 📚 توثيق
- 🔒 أمان
- ⚡ أداء
- 🎨 تصميم
- 🌐 ترجمة

---

**آخر تحديث:** 20 نوفمبر 2025
