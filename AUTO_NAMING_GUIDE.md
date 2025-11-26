# دليل نظام الترقيم التلقائي (Auto Naming)

## نظام الترقيم الحالي

### ✅ المستندات التي لديها ترقيم تلقائي

| المستند | الترقيم | مثال | الوصف |
|---------|---------|------|-------|
| **Construction Contract** | `CON-{YYYY}-{#####}` | CON-2025-00001 | عقد الإنشاءات |
| **BOQ** | `BOQ-{YYYY}-{#####}` | BOQ-2025-00001 | مقايسة الكميات |
| **Interim Certificate** | `IPC-{YYYY}-{#####}` | IPC-2025-00001 | المستخلص |
| **Measurement Book Entry** | `MB-{YYYY}-{#####}` | MB-2025-00001 | سجل القياسات |
| **Mobilization Advance** | `MA-{YYYY}-{#####}` | MA-2025-00001 | سلفة الجاهزية |
| **Variation Order** | `VO-{YYYY}-{#####}` | VO-2025-00001 | أمر التغيير |
| **Project Cost Entry** | `naming_series:` | يعتمد على Series | قيد مصاريف المشروع |

## شرح نظام الترقيم

### صيغة الترقيم
```
format:PREFIX-{YYYY}-{#####}
```

- **PREFIX**: البادئة (مثل CON, BOQ, IPC)
- **{YYYY}**: السنة (4 أرقام)
- **{#####}**: رقم تسلسلي (5 أرقام)

### مميزات النظام الحالي

1. **ترقيم واضح ومنظم**
   - كل مستند له بادئة خاصة
   - السنة تسهل الأرشفة
   - الرقم التسلسلي يضمن عدم التكرار

2. **إعادة التسلسل سنوياً**
   - كل سنة تبدأ من 00001
   - سهولة في التتبع والمراجعة

3. **دعم اللغة العربية**
   - يمكن استخدام البادئات بالعربية

## اقتراحات للتحسين

### 1. إضافة رمز المشروع (اختياري)

إذا كنت تريد ربط الترقيم بالمشروع:

```python
# في ملف .py للمستند
def autoname(self):
    if self.project:
        project_code = frappe.db.get_value("Project", self.project, "project_code") or "PRJ"
        self.name = f"IPC-{project_code}-{self.ipc_date.year}-{get_next_number()}"
```

مثال: `IPC-PRJ001-2025-00001`

### 2. إضافة رمز العميل (اختياري)

```python
def autoname(self):
    if self.customer:
        customer_code = frappe.db.get_value("Customer", self.customer, "customer_code") or "CUST"
        self.name = f"CON-{customer_code}-{self.start_date.year}-{get_next_number()}"
```

مثال: `CON-TELAL-2025-00001`

### 3. استخدام بادئات عربية

يمكن تغيير البادئات إلى عربية:

| المستند | الترقيم الحالي | الترقيم المقترح بالعربية |
|---------|----------------|-------------------------|
| Construction Contract | CON-2025-00001 | عقد-2025-00001 |
| BOQ | BOQ-2025-00001 | مقايسة-2025-00001 |
| Interim Certificate | IPC-2025-00001 | مستخلص-2025-00001 |
| Variation Order | VO-2025-00001 | تغيير-2025-00001 |

## كيفية تغيير نظام الترقيم

### الطريقة 1: تعديل ملف JSON

```json
{
  "autoname": "format:PREFIX-{YYYY}-{#####}"
}
```

### الطريقة 2: استخدام Naming Series

```json
{
  "autoname": "naming_series:",
  "fields": [
    {
      "fieldname": "naming_series",
      "fieldtype": "Select",
      "options": "CON-{YYYY}-.#####\nCON-PRJ-.{project_code}-.{YYYY}-.#####",
      "default": "CON-{YYYY}-.#####"
    }
  ]
}
```

### الطريقة 3: Autoname Method في Python

```python
# في ملف .py
def autoname(self):
    """Custom naming logic"""
    year = self.ipc_date.year if hasattr(self, 'ipc_date') else frappe.utils.now_datetime().year
    
    # Get next number
    last_doc = frappe.db.sql("""
        SELECT name FROM `tabInterim Certificate`
        WHERE name LIKE 'IPC-{0}-%'
        ORDER BY creation DESC
        LIMIT 1
    """.format(year))
    
    if last_doc:
        last_num = int(last_doc[0][0].split('-')[-1])
        next_num = last_num + 1
    else:
        next_num = 1
    
    self.name = f"IPC-{year}-{next_num:05d}"
```

## أمثلة عملية

### مثال 1: ترقيم بسيط (الحالي)
```
CON-2025-00001
CON-2025-00002
CON-2025-00003
```

### مثال 2: ترقيم مع رمز المشروع
```
CON-PRJ001-2025-00001
CON-PRJ001-2025-00002
CON-PRJ002-2025-00001
```

### مثال 3: ترقيم مع رمز العميل
```
CON-TELAL-2025-00001
CON-TELAL-2025-00002
CON-ALMADAR-2025-00001
```

### مثال 4: ترقيم بالعربية
```
عقد-2025-00001
مقايسة-2025-00001
مستخلص-2025-00001
```

## خطوات تطبيق التغييرات

### 1. تعديل ملف JSON
```bash
# افتح ملف DocType JSON
nano apps/construction_app/construction_app/construction_management/doctype/interim_certificate/interim_certificate.json

# عدل السطر:
"autoname": "format:IPC-{YYYY}-{#####}",

# إلى (مثلاً):
"autoname": "format:مستخلص-{YYYY}-{#####}",
```

### 2. تشغيل Migrate
```bash
bench --site telal.erp.com.ly migrate
```

### 3. إعادة تشغيل Bench
```bash
bench restart
```

## ملاحظات مهمة

### ⚠️ تحذيرات

1. **لا تغير الترقيم بعد إنشاء مستندات**
   - سيؤدي إلى مشاكل في الروابط
   - المستندات القديمة ستبقى بالترقيم القديم

2. **النسخ الاحتياطي**
   - خذ نسخة احتياطية قبل التغيير
   ```bash
   bench --site telal.erp.com.ly backup
   ```

3. **الاختبار**
   - اختبر على موقع تجريبي أولاً
   - تأكد من عمل جميع الروابط

### ✅ أفضل الممارسات

1. **استخدم بادئات قصيرة**
   - 2-4 أحرف أفضل
   - سهلة في الكتابة والبحث

2. **كن متسقاً**
   - استخدم نفس النمط لجميع المستندات
   - إما كلها إنجليزية أو كلها عربية

3. **وثق النظام**
   - اشرح النظام للمستخدمين
   - وفر دليل استخدام

## الترقيم الموصى به (الحالي)

النظام الحالي ممتاز ولا يحتاج تغيير:

```
✅ CON-2025-00001  (عقد)
✅ BOQ-2025-00001  (مقايسة)
✅ IPC-2025-00001  (مستخلص)
✅ MB-2025-00001   (قياسات)
✅ MA-2025-00001   (سلفة)
✅ VO-2025-00001   (تغيير)
```

**المميزات**:
- واضح ومفهوم عالمياً
- يعمل مع جميع الأنظمة
- سهل في البحث والفلترة
- متوافق مع Excel والتقارير

## الدعم الفني

إذا كنت تريد تخصيص نظام الترقيم، يمكنني مساعدتك في:
1. تغيير البادئات
2. إضافة رموز المشاريع
3. إضافة رموز العملاء
4. إنشاء نظام ترقيم مخصص

فقط أخبرني بالنمط الذي تريده! 🚀
