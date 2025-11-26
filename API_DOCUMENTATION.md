# API Documentation - Construction Management ERP

## 📚 نظرة عامة

يوفر Construction Management ERP مجموعة شاملة من REST API endpoints للتكامل مع الأنظمة الخارجية.

**Base URL**: `https://your-site.com`  
**Authentication**: Token-based Authentication

---

## 🔐 Authentication

### الحصول على API Token

```python
# Via UI:
1. اذهب إلى User → Your Profile
2. API Access → Generate Keys
3. احفظ API Key و API Secret

# مثال Token:
API_KEY = "abc123def456"
API_SECRET = "xyz789uvw012"
```

### استخدام Token في Requests

```bash
curl -X GET \
  'https://your-site.com/api/resource/Construction%20Contract' \
  -H 'Authorization: token API_KEY:API_SECRET'
```

---

## 📋 Endpoints الأساسية

### 1. Construction Contract

#### List All Contracts
```http
GET /api/resource/Construction Contract
```

**Response:**
```json
{
  "data": [
    {
      "name": "CON-2025-00001",
      "contract_name": "Building Project A",
      "project": "PRO-001",
      "customer": "ABC Company",
      "contract_value": 1000000,
      "status": "Active"
    }
  ]
}
```

#### Get Single Contract
```http
GET /api/resource/Construction Contract/CON-2025-00001
```

#### Create Contract
```http
POST /api/resource/Construction Contract
Content-Type: application/json

{
  "contract_name": "New Building Contract",
  "project": "PRO-002",
  "customer": "XYZ Company",
  "contract_value": 500000,
  "currency": "LYD",
  "start_date": "2025-01-01",
  "end_date": "2025-12-31",
  "mobilization_percent": 10,
  "retention_percent": 5
}
```

#### Update Contract
```http
PUT /api/resource/Construction Contract/CON-2025-00001
Content-Type: application/json

{
  "contract_value": 1100000,
  "status": "Active"
}
```

#### Delete Contract
```http
DELETE /api/resource/Construction Contract/CON-2025-00001
```

---

### 2. BOQ (Bill of Quantities)

#### List BOQs
```http
GET /api/resource/BOQ
```

#### Get BOQ with Items
```http
GET /api/resource/BOQ/BOQ-2025-00001?fields=["*","items.*"]
```

**Response:**
```json
{
  "data": {
    "name": "BOQ-2025-00001",
    "boq_name": "Building A BOQ",
    "contract": "CON-2025-00001",
    "total_value": 1000000,
    "items": [
      {
        "item_code": "ITEM-001",
        "description": "Excavation",
        "quantity": 500,
        "unit_rate": 25,
        "total_value": 12500
      }
    ]
  }
}
```

#### Create BOQ
```http
POST /api/resource/BOQ
Content-Type: application/json

{
  "boq_name": "Project X BOQ",
  "contract": "CON-2025-00001",
  "project": "PRO-001",
  "boq_date": "2025-01-15",
  "currency": "LYD",
  "items": [
    {
      "sequence_no": 1,
      "item_code": "ITEM-001",
      "description": "Excavation works",
      "uom": "Cubic Meter",
      "quantity": 500,
      "unit_rate": 25,
      "estimated_cost": 20
    }
  ]
}
```

---

### 3. Measurement Book Entry

#### List Measurements
```http
GET /api/resource/Measurement Book Entry?filters=[["status","=","Approved"]]
```

#### Get Measurement with Items
```http
GET /api/resource/Measurement Book Entry/MB-2025-00001?fields=["*","items.*"]
```

#### Create Measurement
```http
POST /api/resource/Measurement Book Entry
Content-Type: application/json

{
  "contract": "CON-2025-00001",
  "project": "PRO-001",
  "boq": "BOQ-2025-00001",
  "measurement_date": "2025-02-01",
  "engineer": "EMP-001",
  "site_location": "Building A - Foundation",
  "items": [
    {
      "boq_item": "ITEM-001",
      "measured_qty": 150,
      "measurement_details": "Excavation completed for foundation area"
    }
  ]
}
```

#### Approve Measurement
```http
POST /api/method/construction_app.construction_management.doctype.measurement_book_entry.measurement_book_entry.approve_measurement
Content-Type: application/json

{
  "mb_name": "MB-2025-00001"
}
```

---

### 4. Progress Billing

#### List Progress Billings
```http
GET /api/resource/Progress Billing
```

#### Get Progress Billing Details
```http
GET /api/resource/Progress Billing/PB-2025-00001?fields=["*","items.*","deductions.*"]
```

**Response:**
```json
{
  "data": {
    "name": "PB-2025-00001",
    "contract": "CON-2025-00001",
    "billing_date": "2025-02-15",
    "gross_amount": 80000,
    "retention_amount": 4000,
    "mobilization_recovery": 8000,
    "net_payable": 68000,
    "workflow_state": "Finance Approval",
    "items": [...],
    "deductions": [...]
  }
}
```

#### Create Progress Billing
```http
POST /api/resource/Progress Billing
Content-Type: application/json

{
  "contract": "CON-2025-00001",
  "project": "PRO-001",
  "boq": "BOQ-2025-00001",
  "billing_date": "2025-02-15",
  "period_from": "2025-01-01",
  "period_to": "2025-01-31",
  "currency": "LYD",
  "retention_percent": 5,
  "items": [
    {
      "boq_item": "ITEM-001",
      "current_measured_qty": 150
    }
  ]
}
```

#### Get Measured Quantities
```http
GET /api/method/construction_app.construction_management.doctype.progress_billing.progress_billing.get_measured_quantities?contract=CON-2025-00001&boq=BOQ-2025-00001&period_from=2025-01-01&period_to=2025-01-31
```

#### Create Sales Invoice from Progress Billing
```http
POST /api/method/construction_app.construction_management.doctype.progress_billing.progress_billing.create_sales_invoice
Content-Type: application/json

{
  "pb_name": "PB-2025-00001"
}
```

---

### 5. Variation Order

#### List Variation Orders
```http
GET /api/resource/Variation Order
```

#### Create Variation Order
```http
POST /api/resource/Variation Order
Content-Type: application/json

{
  "contract": "CON-2025-00001",
  "project": "PRO-001",
  "vo_date": "2025-03-01",
  "vo_type": "Addition",
  "description": "Additional excavation works",
  "reason": "Site conditions require additional work",
  "delta_value": 50000,
  "time_extension_days": 15
}
```

#### Approve Variation Order
```http
POST /api/method/construction_app.construction_management.doctype.variation_order.variation_order.approve_variation_order
Content-Type: application/json

{
  "vo_name": "VO-2025-00001"
}
```

---

### 6. Mobilization Advance

#### Create Mobilization Advance
```http
POST /api/resource/Mobilization Advance
Content-Type: application/json

{
  "contract": "CON-2025-00001",
  "advance_date": "2025-01-05",
  "advance_amount": 100000,
  "recovery_percentage": 10,
  "notes": "Initial mobilization advance"
}
```

---

## 🔍 Query Parameters

### Filters
```http
# Simple filter
GET /api/resource/Construction Contract?filters=[["status","=","Active"]]

# Multiple filters
GET /api/resource/Progress Billing?filters=[["workflow_state","=","Finance Approval"],["billing_date",">","2025-01-01"]]

# OR filters
GET /api/resource/Construction Contract?filters=[[["status","=","Active"],["status","=","Completed"]]]
```

### Fields Selection
```http
# Select specific fields
GET /api/resource/Construction Contract?fields=["name","contract_name","contract_value"]

# Include child table fields
GET /api/resource/BOQ/BOQ-2025-00001?fields=["*","items.*"]
```

### Pagination
```http
# Limit results
GET /api/resource/Construction Contract?limit_page_length=10&limit_start=0

# Get page 2
GET /api/resource/Construction Contract?limit_page_length=10&limit_start=10
```

### Sorting
```http
GET /api/resource/Construction Contract?order_by=contract_value desc
```

---

## 📊 Reporting APIs

### Custom Report Data
```http
POST /api/method/frappe.desk.query_report.run
Content-Type: application/json

{
  "report_name": "Contract Summary",
  "filters": {
    "status": "Active",
    "from_date": "2025-01-01",
    "to_date": "2025-12-31"
  }
}
```

---

## 🔔 Webhooks

### إعداد Webhook

```
1. Setup → Webhook → New
2. Webhook Name: Progress Billing Created
3. Webhook DocType: Progress Billing
4. Webhook Condition: doc.workflow_state == "Finance Approval"
5. Request URL: https://your-external-system.com/webhook
6. Webhook Data:
{
  "pb_name": "{{ doc.name }}",
  "contract": "{{ doc.contract }}",
  "net_payable": "{{ doc.net_payable }}",
  "status": "{{ doc.workflow_state }}"
}
```

### Webhook Payload Example

```json
{
  "pb_name": "PB-2025-00001",
  "contract": "CON-2025-00001",
  "net_payable": 68000,
  "status": "Finance Approval"
}
```

---

## 💡 أمثلة برمجية

### Python Example

```python
import requests

# Configuration
BASE_URL = "https://your-site.com"
API_KEY = "your_api_key"
API_SECRET = "your_api_secret"

headers = {
    "Authorization": f"token {API_KEY}:{API_SECRET}",
    "Content-Type": "application/json"
}

# Get all active contracts
response = requests.get(
    f"{BASE_URL}/api/resource/Construction Contract",
    headers=headers,
    params={
        "filters": [["status", "=", "Active"]],
        "fields": ["name", "contract_name", "contract_value"]
    }
)

contracts = response.json()["data"]

# Create a new measurement
measurement_data = {
    "contract": "CON-2025-00001",
    "project": "PRO-001",
    "boq": "BOQ-2025-00001",
    "measurement_date": "2025-02-01",
    "engineer": "EMP-001",
    "items": [
        {
            "boq_item": "ITEM-001",
            "measured_qty": 150
        }
    ]
}

response = requests.post(
    f"{BASE_URL}/api/resource/Measurement Book Entry",
    headers=headers,
    json=measurement_data
)

measurement = response.json()["data"]
print(f"Created measurement: {measurement['name']}")
```

### JavaScript Example

```javascript
const axios = require('axios');

const BASE_URL = 'https://your-site.com';
const API_KEY = 'your_api_key';
const API_SECRET = 'your_api_secret';

const headers = {
  'Authorization': `token ${API_KEY}:${API_SECRET}`,
  'Content-Type': 'application/json'
};

// Get BOQ with items
async function getBOQ(boqName) {
  const response = await axios.get(
    `${BASE_URL}/api/resource/BOQ/${boqName}`,
    {
      headers,
      params: {
        fields: JSON.stringify(['*', 'items.*'])
      }
    }
  );
  
  return response.data.data;
}

// Create Progress Billing
async function createProgressBilling(data) {
  const response = await axios.post(
    `${BASE_URL}/api/resource/Progress Billing`,
    data,
    { headers }
  );
  
  return response.data.data;
}

// Usage
getBOQ('BOQ-2025-00001').then(boq => {
  console.log('BOQ Total Value:', boq.total_value);
});
```

---

## ⚠️ Error Handling

### Error Response Format

```json
{
  "exc_type": "ValidationError",
  "exception": "Contract value cannot be negative",
  "_server_messages": "[...]"
}
```

### Common Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 417 | Validation Error |
| 500 | Server Error |

---

## 🔒 Security Best Practices

1. **Never expose API keys in client-side code**
2. **Use HTTPS only in production**
3. **Implement rate limiting**
4. **Rotate API keys regularly**
5. **Use IP whitelisting if possible**
6. **Log all API access**

---

## 📞 Support

للمزيد من المعلومات:
- [Frappe API Documentation](https://frappeframework.com/docs/user/en/api)
- [ERPNext API Guide](https://docs.erpnext.com/docs/user/manual/en/automation/rest-api)

---

**Happy Coding! 🚀**
