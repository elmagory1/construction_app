# دليل التثبيت - Construction Management ERP
# Installation Guide

## 📋 المحتويات
1. [متطلبات النظام](#متطلبات-النظام)
2. [التثبيت على بيئة جديدة](#التثبيت-على-بيئة-جديدة)
3. [التثبيت على Bench موجود](#التثبيت-على-bench-موجود)
4. [الإعداد بعد التثبيت](#الإعداد-بعد-التثبيت)
5. [اختبار التثبيت](#اختبار-التثبيت)
6. [استكشاف أخطاء التثبيت](#استكشاف-أخطاء-التثبيت)

---

## 🔧 متطلبات النظام

### الحد الأدنى للمتطلبات
```
OS: Ubuntu 20.04 LTS أو أحدث
CPU: 2 cores
RAM: 4GB
Storage: 20GB
Python: 3.10+
Node.js: 16+
MariaDB: 10.6+
Redis: 6+
```

### المتطلبات الموصى بها للإنتاج
```
OS: Ubuntu 22.04 LTS
CPU: 4+ cores
RAM: 16GB
Storage: 100GB SSD
Python: 3.11
Node.js: 18 LTS
MariaDB: 10.11
Redis: 7+
```

---

## 🆕 التثبيت على بيئة جديدة

### الخطوة 1: تثبيت المتطلبات الأساسية

```bash
# تحديث النظام
sudo apt update && sudo apt upgrade -y

# تثبيت Python والمتطلبات
sudo apt install -y python3-dev python3-pip python3-venv
sudo apt install -y software-properties-common

# تثبيت MariaDB
sudo apt install -y mariadb-server mariadb-client
sudo mysql_secure_installation

# تثبيت Redis
sudo apt install -y redis-server

# تثبيت Node.js (via NodeSource)
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# تثبيت yarn
sudo npm install -g yarn

# تثبيت wkhtmltopdf (للتقارير PDF)
sudo apt install -y wkhtmltopdf

# تثبيت nginx
sudo apt install -y nginx
```

### الخطوة 2: إعداد MariaDB

```bash
sudo mysql -u root -p

# في MySQL prompt:
CREATE USER 'frappe'@'localhost' IDENTIFIED BY 'strong_password_here';
GRANT ALL PRIVILEGES ON *.* TO 'frappe'@'localhost' WITH GRANT OPTION;
FLUSH PRIVILEGES;
EXIT;
```

تحرير ملف my.cnf:
```bash
sudo nano /etc/mysql/my.cnf
```

أضف:
```ini
[mysqld]
character-set-client-handshake = FALSE
character-set-server = utf8mb4
collation-server = utf8mb4_unicode_ci

[mysql]
default-character-set = utf8mb4
```

```bash
sudo service mysql restart
```

### الخطوة 3: تثبيت Frappe Bench

```bash
# تثبيت bench CLI
sudo pip3 install frappe-bench

# إنشاء مجلد frappe-bench
cd ~
bench init frappe-bench --frappe-branch version-14
cd frappe-bench
```

### الخطوة 4: إنشاء موقع جديد

```bash
# إنشاء موقع
bench new-site mysite.local \
    --db-name mysite_db \
    --db-password db_password \
    --admin-password admin_password

# تثبيت ERPNext (موصى به)
bench get-app erpnext --branch version-14
bench --site mysite.local install-app erpnext
```

### الخطوة 5: تثبيت Construction App

```bash
# الحصول على التطبيق
bench get-app construction_app /path/to/construction_app

# أو من GitHub (عند الرفع):
# bench get-app construction_app https://github.com/username/construction_app

# تثبيت التطبيق
bench --site mysite.local install-app construction_app

# بناء Assets
bench build --app construction_app

# إعادة التشغيل
bench restart
```

### الخطوة 6: إعداد Production

```bash
# إعداد Production
sudo bench setup production frappe

# تمكين scheduler
bench --site mysite.local enable-scheduler

# إعداد SSL (اختياري)
sudo bench setup lets-encrypt mysite.local
```

---

## 📦 التثبيت على Bench موجود

إذا كان لديك Frappe Bench موجود مسبقاً:

```bash
# 1. انتقل إلى مجلد bench
cd ~/frappe-bench

# 2. نسخ التطبيق إلى apps
cp -r /path/to/construction_app apps/

# أو باستخدام git:
cd apps
git clone https://github.com/username/construction_app.git
cd ..

# 3. تثبيت التطبيق
bench --site your-site.local install-app construction_app

# 4. بناء Assets
bench build --app construction_app

# 5. Migrate (إذا لزم)
bench --site your-site.local migrate

# 6. إعادة التشغيل
bench restart

# للإنتاج:
sudo supervisorctl restart all
```

---

## ⚙️ الإعداد بعد التثبيت

### 1. الدخول للنظام

```
URL: http://your-site.local (أو https:// في الإنتاج)
Username: Administrator
Password: [كلمة المرور التي أدخلتها]
```

### 2. إنشاء الأدوار

```bash
# عبر الواجهة:
1. اذهب إلى User → Role
2. أنشئ الأدوار التالية:
   - Project Manager
   - Site Engineer
   - Contracts Manager
   - Finance Manager
   - Procurement Officer
```

### 3. إنشاء المستخدمين الأساسيين

```
1. User → New User
2. أدخل البيانات وخصص الأدوار
```

### 4. إنشاء بيانات أساسية

#### UOM (وحدات القياس)
```
Stock → UOM → New

أضف:
- Cubic Meter (m³)
- Square Meter (m²)  
- Ton
- Unit
- Meter
- Kilogram
```

#### Service Item للمستخلصات
```
Stock → Item → New

Item Code: PROGRESS-BILLING
Item Name: Progress Billing Service
Item Group: Services
UOM: Unit
Is Stock Item: NO
```

#### Tax Template (اختياري)
```
Accounting → Sales Taxes and Charges Template → New

Template Name: VAT 14%
Type: On Net Total
Account Head: VAT Output - YourCompany
Rate: 14
```

### 5. إعداد الشركة والعملات

```
Setup → Company
تأكد من إعداد:
- Default Currency: LYD (أو عملتك)
- Country: Libya (أو بلدك)
- Chart of Accounts
```

---

## ✅ اختبار التثبيت

### 1. التحقق من تثبيت التطبيق

```bash
# عرض التطبيقات المثبتة
bench --site your-site.local list-apps

# يجب أن ترى:
# frappe
# erpnext
# construction_app
```

### 2. التحقق من Doctypes

```bash
# عبر الواجهة:
1. اذهب إلى Customization → DocType List
2. ابحث عن "Construction"
3. يجب أن ترى:
   - Construction Contract
   - BOQ
   - Measurement Book Entry
   - Progress Billing
   - إلخ...
```

### 3. اختبار إنشاء مستند

```
1. Construction Management → Construction Contract → New
2. أدخل بيانات تجريبية
3. احفظ
4. إذا نجح، التثبيت صحيح!
```

### 4. اختبار API

```bash
# اختبار API endpoint
curl -X GET \
  'http://your-site.local/api/resource/Construction%20Contract' \
  -H 'Authorization: token YOUR_API_KEY:YOUR_API_SECRET'

# يجب أن ترى response JSON
```

---

## 🐛 استكشاف أخطاء التثبيت

### خطأ: "App not found"

```bash
# تأكد من أن التطبيق في مجلد apps
ls ~/frappe-bench/apps/

# إذا لم يكن موجوداً، انسخه مرة أخرى
cp -r /path/to/construction_app ~/frappe-bench/apps/
```

### خطأ: "ModuleNotFoundError"

```bash
# تثبيت المتطلبات
cd ~/frappe-bench/apps/construction_app
pip install -e .

# أو
cd ~/frappe-bench
bench setup requirements
```

### خطأ: "DocType not found"

```bash
# Migrate مرة أخرى
bench --site your-site.local migrate --skip-failing

# أو أعد البناء
bench build --app construction_app
bench restart
```

### خطأ: "Permission denied"

```bash
# إصلاح الصلاحيات
cd ~/frappe-bench
sudo chown -R $USER:$USER .
```

### خطأ في Assets

```bash
# مسح cache وإعادة البناء
bench clear-cache
bench clear-website-cache
bench build --app construction_app --force
bench restart
```

### خطأ في Database

```bash
# التحقق من الاتصال بـ MariaDB
mysql -u frappe -p

# إذا لم يعمل، أعد إعداد قاعدة البيانات
sudo mysql_secure_installation
```

---

## 🔄 التحديثات المستقبلية

### تحديث التطبيق

```bash
cd ~/frappe-bench/apps/construction_app
git pull origin main

cd ~/frappe-bench
bench --site your-site.local migrate
bench build --app construction_app
bench restart
```

---

## 📊 المراقبة والصيانة

### مراقبة Logs

```bash
# عرض logs
bench --site your-site.local console

# Error logs
tail -f ~/frappe-bench/logs/bench-start.log

# Worker logs  
tail -f ~/frappe-bench/logs/worker.log
```

### Backup التلقائي

```bash
# إعداد backup يومي
bench --site your-site.local enable-scheduler

# backup يدوي
bench --site your-site.local backup

# استرجاع backup
bench --site your-site.local restore /path/to/backup.sql.gz
```

---

## 🚀 نشر على Production Server

### استخدام Supervisor و Nginx

```bash
# إعداد production
sudo bench setup production frappe

# SSL Certificate
sudo bench setup lets-encrypt your-domain.com

# إعادة التشغيل
sudo supervisorctl restart all
sudo service nginx restart
```

---

## 📞 الدعم

إذا واجهت مشاكل:
1. راجع ملف README.md
2. راجع [Frappe Documentation](https://frappeframework.com/docs)
3. افتح Issue على GitHub
4. انضم إلى [Frappe Forum](https://discuss.frappe.io)

---

**نتمنى لك تثبيتاً ناجحاً! 🎉**
