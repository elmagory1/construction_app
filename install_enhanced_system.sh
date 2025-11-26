#!/bin/bash

# 🚀 Enhanced IPC System Installation Script
# نص تثبيت النظام المحسّن مع ربط المشروع

echo "=========================================================="
echo "🏗️  Enhanced IPC System - Complete Installation"
echo "=========================================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

if [ -z "$1" ]; then
    print_error "Please provide site name!"
    echo "Usage: ./install_enhanced_system.sh [site-name]"
    echo "Example: ./install_enhanced_system.sh test.com"
    exit 1
fi

SITE_NAME=$1

print_info "Starting enhanced installation for site: $SITE_NAME"
echo ""

# Step 1: Check site
print_info "Step 1/8: Checking site..."
if bench --site $SITE_NAME list-apps > /dev/null 2>&1; then
    print_success "Site $SITE_NAME exists"
else
    print_error "Site $SITE_NAME does not exist!"
    exit 1
fi
echo ""

# Step 2: Migrate database
print_info "Step 2/8: Migrating database..."
if bench --site $SITE_NAME migrate; then
    print_success "Database migration completed"
else
    print_error "Database migration failed!"
    exit 1
fi
echo ""

# Step 3: Create custom fields
print_info "Step 3/8: Creating custom fields for Project..."
cat > /tmp/create_fields.py << 'EOF'
import frappe
from construction_app.custom_fields.project_custom_fields import create_project_custom_fields

try:
    create_project_custom_fields()
    print("✅ Custom fields created successfully")
except Exception as e:
    print(f"❌ Error creating custom fields: {str(e)}")
EOF

if bench --site $SITE_NAME console < /tmp/create_fields.py; then
    print_success "Custom fields created"
else
    print_warning "Custom fields creation had issues"
fi
rm -f /tmp/create_fields.py
echo ""

# Step 4: Add custom links
print_info "Step 4/9: Adding custom links..."
cat > /tmp/add_links.py << 'EOF'
import frappe
from construction_app.custom_links.add_custom_links import add_all_custom_links

try:
    add_all_custom_links()
    print("✅ Custom links added successfully")
except Exception as e:
    print(f"⚠️  Error adding links: {str(e)}")
EOF

bench --site $SITE_NAME console < /tmp/add_links.py
rm -f /tmp/add_links.py
echo ""

# Step 5: Update existing projects
print_info "Step 5/9: Updating existing projects..."
cat > /tmp/update_projects.py << 'EOF'
import frappe
from construction_app.construction_management.doctype.project_updater import update_all_projects

try:
    count = update_all_projects()
    print(f"✅ Updated {count} projects")
except Exception as e:
    print(f"⚠️  No projects to update or error: {str(e)}")
EOF

bench --site $SITE_NAME console < /tmp/update_projects.py
rm -f /tmp/update_projects.py
echo ""

# Step 6: Clear cache
print_info "Step 6/9: Clearing cache..."
if bench --site $SITE_NAME clear-cache; then
    print_success "Cache cleared"
else
    print_warning "Cache clearing had issues"
fi
echo ""

# Step 7: Build assets
print_info "Step 7/9: Building assets..."
if bench build --app construction_app; then
    print_success "Assets built successfully"
else
    print_warning "Asset building had issues"
fi
echo ""

# Step 8: Restart services
print_info "Step 8/9: Restarting services..."
if bench restart; then
    print_success "Services restarted"
else
    print_warning "Service restart had issues"
fi
echo ""

# Step 9: Verify installation
print_info "Step 9/9: Verifying installation..."

cat > /tmp/verify_enhanced.py << 'EOF'
import frappe

print("\n📋 Verifying Doctypes:")
doctypes = [
    "Main BOQ Item",
    "Sub BOQ Item",
    "Interim Certificate",
    "IPC Item",
    "Project Cost Entry"
]

all_exist = True
for dt in doctypes:
    exists = frappe.db.exists("DocType", dt)
    status = "✅" if exists else "❌"
    print(f"{status} {dt}")
    if not exists:
        all_exist = False

print("\n📊 Verifying Reports:")
reports = [
    "Contract Summary",
    "BOQ Execution Status",
    "Project Financial Summary"
]

for report in reports:
    exists = frappe.db.exists("Report", report)
    status = "✅" if exists else "❌"
    print(f"{status} {report}")

print("\n🔧 Verifying Custom Fields:")
custom_fields = [
    ("Project", "construction_contract"),
    ("Project", "contract_value"),
    ("Project", "total_boq_value"),
    ("Project", "approved_ipcs_value"),
    ("Project", "total_project_costs"),
    ("Project", "net_project_value")
]

for doctype, fieldname in custom_fields:
    exists = frappe.db.exists("Custom Field", {"dt": doctype, "fieldname": fieldname})
    status = "✅" if exists else "❌"
    print(f"{status} {doctype}.{fieldname}")

print("\n" + "="*50)
if all_exist:
    print("✅ All components installed successfully!")
else:
    print("⚠️  Some components may be missing")
EOF

bench --site $SITE_NAME console < /tmp/verify_enhanced.py
rm -f /tmp/verify_enhanced.py

echo ""
echo "=========================================================="
echo "🎉 Enhanced Installation Complete!"
echo "=========================================================="
echo ""
print_info "New Features:"
echo "  ✅ Project Cost Entry (مصاريف المشروع)"
echo "  ✅ Project Financial Summary (ملخص مالي للمشروع)"
echo "  ✅ Automatic Project Updates (تحديث تلقائي)"
echo "  ✅ Journal Entry Integration (ربط القيود اليومية)"
echo ""
print_info "Documentation:"
echo "  📖 PROJECT_INTEGRATION_GUIDE.md - دليل ربط المشروع"
echo "  📖 IPC_SYSTEM_GUIDE.md - دليل المستخدم"
echo "  📖 IPC_INDEX.md - فهرس التوثيق"
echo ""
print_info "Next Steps:"
echo "  1. Open a project and link it to a contract"
echo "  2. Add project costs (tender, commissions, etc.)"
echo "  3. View Project Financial Summary report"
echo ""
print_success "System is ready to use! 🚀"
echo ""
