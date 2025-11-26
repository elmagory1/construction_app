# استكشاف أخطاء الأوصاف

## ✅ تم التحقق: الأوصاف موجودة في النظام!

تم التحقق من أن جميع الأوصاف مضافة بشكل صحيح في قاعدة البيانات.

## إذا لم يظهر الوصف

### الحل 1: مسح الكاش (تم تنفيذه) ✅

```bash
bench --site telal.erp.com.ly clear-cache
bench --site telal.erp.com.ly clear-website-cache
bench restart
```

**النتيجة**: ✅ تم التنفيذ بنجاح

### الحل 2: مسح كاش المتصفح

#### Chrome / Edge
```
1. اضغط Ctrl + Shift + Delete
2. اختر "Cached images and files"
3. اضغط Clear data
4. أعد تحميل الصفحة (F5 أو Ctrl + R)
```

#### Firefox
```
1. اضغط Ctrl + Shift + Delete
2. اختر "Cache"
3. اضغط Clear Now
4. أعد تحميل الصفحة
```

#### Hard Reload (إعادة تحميل قوية)
```
اضغط: Ctrl + Shift + R
أو: Ctrl + F5
```

### الحل 3: فتح نافذة خاصة (Incognito)

```
1. افتح نافذة خاصة (Ctrl + Shift + N)
2. سجل دخول إلى النظام
3. جرب فتح المستند
```

هذا يتجاوز الكاش تماماً.

### الحل 4: التحقق من الإعدادات

#### من Customize Form

```
1. اذهب إلى: Setup → Customize Form
2. اختر DocType: Construction Contract
3. تحقق من:
   ✅ Description: يحتوي على نص
   ✅ Show Preview Popup: مفعّل (1)
4. احفظ
```

### الحل 5: إعادة تحميل DocType

```bash
bench --site telal.erp.com.ly execute construction_app.force_reload_doctype.reload_all_doctypes
bench restart
```

### الحل 6: التحقق من الأذونات

تأكد من أن لديك صلاحيات لرؤية المستند:

```
1. اذهب إلى: Setup → Role Permissions Manager
2. اختر DocType
3. تأكد من أن دورك لديه صلاحية Read
```

## كيفية رؤية الوصف

### الطريقة 1: عند إنشاء مستند جديد

```
1. Construction Management → Construction Contract
2. اضغط New
3. سيظهر popup تلقائي بالوصف
4. إذا لم يظهر، جرب الحلول أعلاه
```

### الطريقة 2: من أيقونة المعلومات

```
1. افتح قائمة المستندات
2. ابحث عن أيقونة ؟ أو ⓘ في الأعلى
3. اضغط عليها
4. سيظهر الوصف
```

### الطريقة 3: من Customize Form

```
1. Setup → Customize Form
2. اختر DocType
3. اقرأ حقل Description
```

## التحقق من النظام

### الأمر
```bash
bench --site telal.erp.com.ly execute construction_app.check_descriptions.check
```

### النتيجة المتوقعة
```
✅ Construction Contract: الوصف موجود
✅ BOQ: الوصف موجود
✅ Interim Certificate: الوصف موجود
✅ Measurement Book Entry: الوصف موجود
✅ Mobilization Advance: الوصف موجود
✅ Variation Order: الوصف موجود
✅ Project Cost Entry: الوصف موجود
```

## الحالة الحالية

### ✅ تم التحقق

```
📊 DocTypes المفحوصة: 7
✅ الأوصاف موجودة: 7
✅ show_preview_popup: مفعّل في الكل
✅ الكاش: تم مسحه
✅ النظام: تم إعادة تشغيله
```

## خطوات إضافية

### 1. تسجيل خروج ودخول

```
1. اضغط على اسمك في الأعلى
2. Logout
3. سجل دخول مرة أخرى
4. جرب فتح المستند
```

### 2. استخدام متصفح آخر

```
جرب فتح النظام في متصفح مختلف:
- إذا كنت تستخدم Chrome، جرب Firefox
- إذا كنت تستخدم Firefox، جرب Chrome
```

### 3. فحص Console

افتح Developer Tools:
```
1. اضغط F12
2. اذهب إلى Console
3. ابحث عن أي أخطاء (errors)
4. شارك الأخطاء إذا وجدت
```

## الأوصاف الكاملة

### Construction Contract
```
عقد الإنشاءات - يستخدم لإدارة العقود مع العملاء، يحتوي على تفاصيل 
العقد، القيمة، التواريخ، والشروط المالية.
```

### BOQ
```
مقايسة الكميات (Bill of Quantities) - قائمة تفصيلية بجميع بنود 
العمل والكميات والأسعار المطلوبة لتنفيذ المشروع.
```

### Interim Certificate
```
المستخلص (Interim Payment Certificate) - شهادة دفع مؤقتة تصدر بناءً 
على الأعمال المنفذة خلال فترة معينة، تستخدم لطلب الدفعات من العميل.
```

### Measurement Book Entry
```
سجل القياسات الميدانية - يستخدم لتسجيل الكميات المنفذة فعلياً في 
الموقع، مع إمكانية إرفاق صور إثبات.
```

### Mobilization Advance
```
سلفة الجاهزية - دفعة مقدمة تُصرف للمقاول في بداية المشروع لتغطية 
تكاليف التجهيز والتحضير، يتم استردادها من المستخلصات.
```

### Variation Order
```
أمر التغيير - يستخدم لتوثيق أي تعديلات على نطاق العمل الأصلي، سواء 
بالإضافة أو الحذف أو تغيير الأسعار.
```

### Project Cost Entry
```
قيد مصاريف المشروع - يستخدم لتسجيل جميع المصاريف المرتبطة بالمشروع 
مثل تكاليف العطاءات، أتعاب الاستشاريين، والعمولات.
```

## إذا استمرت المشكلة

### اتصل بالدعم الفني

قدم المعلومات التالية:
1. نوع المتصفح والإصدار
2. لقطة شاشة للمشكلة
3. أي أخطاء من Console
4. نتيجة أمر التحقق

### الأوامر المفيدة

```bash
# التحقق من الأوصاف
bench --site telal.erp.com.ly execute construction_app.check_descriptions.check

# مسح الكاش
bench --site telal.erp.com.ly clear-cache

# إعادة تحميل DocTypes
bench --site telal.erp.com.ly execute construction_app.force_reload_doctype.reload_all_doctypes

# إعادة تشغيل
bench restart
```

## الخلاصة

✅ **الأوصاف موجودة في النظام**  
✅ **تم مسح الكاش**  
✅ **تم إعادة تشغيل النظام**  

**الخطوة التالية**: 
1. امسح كاش المتصفح (Ctrl + Shift + Delete)
2. أعد تحميل الصفحة (Ctrl + Shift + R)
3. جرب فتح Construction Contract → New
4. يجب أن يظهر popup بالوصف! ✨

---

**ملاحظة**: في بعض الأحيان، قد يستغرق ظهور التغييرات بضع دقائق بسبب كاش المتصفح.
