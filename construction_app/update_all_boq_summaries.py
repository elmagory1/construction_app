"""
تحديث ملخص التنفيذ لجميع المقايسات
"""
import frappe

def execute():
	"""Update execution summary for all BOQs"""
	
	print("\n" + "="*80)
	print("تحديث ملخص التنفيذ لجميع المقايسات")
	print("="*80 + "\n")
	
	# Get all BOQs
	boqs = frappe.get_all("BOQ", 
		filters={"docstatus": ["!=", 2]},
		fields=["name", "boq_name", "total_value"]
	)
	
	if not boqs:
		print("❌ لا توجد مقايسات")
		return
	
	print(f"📊 عدد المقايسات: {len(boqs)}\n")
	
	updated_count = 0
	error_count = 0
	
	for boq in boqs:
		try:
			print(f"🔄 معالجة: {boq.name} - {boq.boq_name}")
			
			# Get BOQ document
			boq_doc = frappe.get_doc("BOQ", boq.name)
			
			# Calculate execution summary
			boq_doc.calculate_execution_summary()
			
			# Show values
			print(f"   قيمة العقد: {boq_doc.total_value:,.2f}")
			print(f"   القيمة المنفذة: {boq_doc.total_executed_value:,.2f}")
			print(f"   القيمة المتبقية: {boq_doc.total_remaining_value:,.2f}")
			print(f"   نسبة التنفيذ: {boq_doc.execution_percentage:.2f}%")
			
			# Update database
			boq_doc.db_set("total_executed_value", boq_doc.total_executed_value, update_modified=False)
			boq_doc.db_set("total_remaining_value", boq_doc.total_remaining_value, update_modified=False)
			boq_doc.db_set("execution_percentage", boq_doc.execution_percentage, update_modified=False)
			
			print(f"   ✅ تم التحديث\n")
			updated_count += 1
			
		except Exception as e:
			print(f"   ❌ خطأ: {str(e)}\n")
			error_count += 1
			frappe.log_error(f"Error updating BOQ {boq.name}: {str(e)}", "BOQ Summary Update")
	
	print("="*80)
	print("الملخص")
	print("="*80)
	print(f"✅ تم التحديث: {updated_count}")
	print(f"❌ أخطاء: {error_count}")
	print(f"📊 الإجمالي: {len(boqs)}")
	print("="*80 + "\n")
	
	if updated_count > 0:
		frappe.db.commit()
		print("✅ تم حفظ التغييرات في قاعدة البيانات\n")
	
	return f"Updated {updated_count} BOQs successfully"
