#!/bin/bash

# 🚀 IPC System Installation Script
# نص تثبيت نظام IPC التلقائي

echo "=================================================="
echo "🏗️  IPC System - Automated Installation"
echo "=================================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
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

# Check if site name is provided
if [ -z "$1" ]; then
    print_error "Please provide site name!"
    echo "Usage: ./install_ipc_system.sh [site-name]"
    echo "Example: ./install_ipc_system.sh test.com"
    exit 1
fi

SITE_NAME=$1

print_info "Starting installation for site: $SITE_NAME"
echo ""

# Step 1: Check if site exists
print_info "Step 1/6: Checking if site exists..."
if bench --site $SITE_NAME list-apps > /dev/null 2>&1; then
    print_success "Site $SITE_NAME exists"
else
    print_error "Site $SITE_NAME does not exist!"
    exit 1
fi
echo ""

# Step 2: Migrate database
print_info "Step 2/6: Migrating database..."
if bench --site $SITE_NAME migrate; then
    print_success "Database migration completed"
else
    print_error "Database migration failed!"
    exit 1
fi
echo ""

# Step 3: Clear cache
print_info "Step 3/6: Clearing cache..."
if bench --site $SITE_NAME clear-cache; then
    print_success "Cache cleared"
else
    print_warning "Cache clearing had issues (non-critical)"
fi
echo ""

# Step 4: Build assets
print_info "Step 4/6: Building assets..."
if bench build --app construction_app; then
    print_success "Assets built successfully"
else
    print_warning "Asset building had issues (non-critical)"
fi
echo ""

# Step 5: Restart services
print_info "Step 5/6: Restarting services..."
if bench restart; then
    print_success "Services restarted"
else
    print_warning "Service restart had issues"
fi
echo ""

# Step 6: Verify installation
print_info "Step 6/6: Verifying installation..."

# Create verification script
cat > /tmp/verify_ipc.py << 'EOF'
import frappe

doctypes = [
    "Main BOQ Item",
    "Sub BOQ Item",
    "Interim Certificate",
    "IPC Item"
]

print("\n📋 Verifying Doctypes:")
all_exist = True
for dt in doctypes:
    exists = frappe.db.exists("DocType", dt)
    status = "✅" if exists else "❌"
    print(f"{status} {dt}")
    if not exists:
        all_exist = False

if all_exist:
    print("\n✅ All doctypes installed successfully!")
else:
    print("\n❌ Some doctypes are missing!")

# Check reports
reports = [
    "Contract Summary",
    "BOQ Execution Status"
]

print("\n📊 Verifying Reports:")
for report in reports:
    exists = frappe.db.exists("Report", report)
    status = "✅" if exists else "❌"
    print(f"{status} {report}")

print("\n" + "="*50)
EOF

# Run verification
if bench --site $SITE_NAME console < /tmp/verify_ipc.py; then
    print_success "Verification completed"
else
    print_warning "Verification had issues"
fi

# Clean up
rm -f /tmp/verify_ipc.py

echo ""
echo "=================================================="
echo "🎉 Installation Complete!"
echo "=================================================="
echo ""
print_info "Next Steps:"
echo "  1. Review the documentation:"
echo "     - IPC_SYSTEM_GUIDE.md (User Guide)"
echo "     - IPC_TECHNICAL_DOCUMENTATION.md (Technical)"
echo "     - IPC_INSTALLATION_GUIDE.md (Installation)"
echo ""
echo "  2. Access your site:"
echo "     http://$SITE_NAME"
echo ""
echo "  3. Navigate to:"
echo "     Construction Management > Construction Contract"
echo ""
print_success "System is ready to use! 🚀"
echo ""
