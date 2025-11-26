# Copyright (c) 2025, Mohamed Almagory and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, get_files_path
import openpyxl
import os
import json


class BOQ(Document):
	def validate(self):
		self.calculate_item_totals()
		self.calculate_totals()
		self.calculate_execution_summary()
	
	def on_submit(self):
		"""Update status and project financials on submit"""
		self.db_set("status", "Submitted")
		self.update_project_financials()
	
	def on_cancel(self):
		"""Update status and project financials on cancel"""
		self.db_set("status", "Cancelled")
		self.update_project_financials()
	
	def update_project_financials(self):
		"""Update project financial summary"""
		if self.project:
			from construction_app.construction_management.doctype.project_updater import update_project_financials
			update_project_financials(self.project)
	
	def calculate_item_totals(self):
		"""Calculate total value, costs, and profitability for each BOQ item"""
		for item in self.items:
			# Calculate total contract value
			item.total_value = flt(item.quantity) * flt(item.unit_rate)
			
			# Calculate total estimated cost
			item.total_estimated_cost = flt(item.quantity) * flt(item.estimated_cost)
			
			# Calculate total actual cost (if available)
			if item.actual_cost:
				item.total_actual_cost = flt(item.quantity) * flt(item.actual_cost)
			
			# Calculate estimated profit
			item.estimated_profit = item.total_value - item.total_estimated_cost
			
			# Calculate actual profit (if actual cost is available)
			if item.total_actual_cost:
				item.actual_profit = item.total_value - item.total_actual_cost
			
			# Calculate profit percentage
			if item.total_value:
				if item.actual_profit:
					item.profit_percentage = (item.actual_profit / item.total_value) * 100
				else:
					item.profit_percentage = (item.estimated_profit / item.total_value) * 100
			
			# Calculate cost variance
			if item.actual_cost and item.estimated_cost:
				item.cost_variance = item.total_actual_cost - item.total_estimated_cost
	
	def calculate_totals(self):
		"""Calculate total contract value, costs, and profitability"""
		self.total_value = 0
		self.total_estimated_cost = 0
		self.total_actual_cost = 0
		
		# Calculate totals from items
		for item in self.items:
			self.total_value += flt(item.total_value)
			self.total_estimated_cost += flt(item.total_estimated_cost)
			self.total_actual_cost += flt(item.total_actual_cost)
		
		# Calculate estimated profit
		self.estimated_profit = self.total_value - self.total_estimated_cost
		
		# Calculate estimated profit percentage
		if self.total_value:
			self.profit_percentage = (self.estimated_profit / self.total_value) * 100
		
		# Calculate actual profit (if actual costs are available)
		if self.total_actual_cost:
			self.actual_profit = self.total_value - self.total_actual_cost
			
			# Calculate actual profit percentage
			if self.total_value:
				self.actual_profit_percentage = (self.actual_profit / self.total_value) * 100
		
		# Calculate cost variance
		if self.total_actual_cost and self.total_estimated_cost:
			self.cost_variance_total = self.total_actual_cost - self.total_estimated_cost
		
		# Calculate profit variance
		if self.actual_profit and self.estimated_profit:
			self.profit_variance = self.actual_profit - self.estimated_profit
	
	def calculate_execution_summary(self):
		"""Calculate execution summary from IPCs"""
		# Get total executed value from approved IPCs
		result = frappe.db.sql("""
			SELECT COALESCE(SUM(gross_amount), 0) as total_executed
			FROM `tabInterim Certificate`
			WHERE boq = %s
				AND docstatus = 1
		""", (self.name,), as_dict=1)
		
		if result:
			self.total_executed_value = result[0].total_executed
			self.total_remaining_value = self.total_value - self.total_executed_value
			
			if self.total_value > 0:
				self.execution_percentage = (self.total_executed_value / self.total_value) * 100


@frappe.whitelist()
def approve_boq(boq_name):
	"""Approve BOQ"""
	boq = frappe.get_doc("BOQ", boq_name)
	if boq.docstatus != 1:
		frappe.throw("BOQ must be submitted before approval")
	
	boq.db_set("status", "Approved")
	frappe.msgprint(f"BOQ {boq_name} has been approved")
	
	return boq


@frappe.whitelist()
def import_boq_from_excel(boq_name, file_url):
	"""Import BOQ items from Excel file"""
	try:
		# Validate BOQ exists
		if not frappe.db.exists("BOQ", boq_name):
			frappe.throw(_("BOQ {0} not found. Please save the BOQ first before importing.").format(boq_name))
		
		boq = frappe.get_doc("BOQ", boq_name)
		
		# Check if BOQ is in draft status
		if boq.docstatus != 0:
			frappe.throw(_("Cannot import items. BOQ must be in Draft status."))
		
		# Get file path
		if not file_url:
			frappe.throw(_("Please select a file to import"))
		
		# Use Frappe's file utility to get the correct file path
		try:
			# Try using frappe.get_site_path with files path
			import urllib.parse
			file_url_clean = file_url.lstrip('/')
			
			# First try: Use Frappe's get_file_path if file is in File doctype
			file_doc = None
			try:
				# Check if it's a File doctype entry
				file_name = os.path.basename(file_url_clean)
				file_list = frappe.get_all("File", 
					filters={"file_url": file_url}, 
					fields=["name", "file_url", "file_name", "is_private"]
				)
				if file_list:
					file_doc = file_list[0]
					frappe.logger().info(f"BOQ Import: Found file in File doctype: {file_doc}")
			except Exception as e:
				frappe.logger().info(f"BOQ Import: File not in File doctype: {str(e)}")
			
			# Try different possible paths
			possible_paths = []
			
			# Decode URL encoding
			file_url_decoded = urllib.parse.unquote(file_url_clean)
			
			# Build possible paths
			for filename in [file_url_clean, file_url_decoded]:
				# Remove 'files/' prefix if exists
				clean_filename = filename.replace('files/', '').replace('private/files/', '').replace('public/files/', '')
				
				# Get just the filename (remove directory path)
				basename = os.path.basename(clean_filename)
				basename_decoded = os.path.basename(file_url_decoded)
				
				possible_paths.extend([
					frappe.get_site_path('private', 'files', basename),
					frappe.get_site_path('public', 'files', basename),
					frappe.get_site_path('private', 'files', basename_decoded),
					frappe.get_site_path('public', 'files', basename_decoded),
					frappe.get_site_path('private', 'files', clean_filename),
					frappe.get_site_path('public', 'files', clean_filename),
					frappe.get_site_path('private', 'files', filename),
					frappe.get_site_path('public', 'files', filename),
					frappe.get_site_path('public', filename),
					frappe.get_site_path('private', filename),
				])
			
			# Also try with full path
			if file_url.startswith('/'):
				site_path = frappe.get_site_path()
				# Remove trailing slash from site_path
				if site_path.endswith('/'):
					site_path = site_path[:-1]
				possible_paths.insert(0, site_path + file_url)
				possible_paths.insert(0, site_path + urllib.parse.unquote(file_url))
			
			# Find the file
			file_path = None
			for path in possible_paths:
				if os.path.exists(path):
					file_path = path
					frappe.logger().info(f"BOQ Import: Found file at {path}")
					break
			
			if not file_path:
				# Log all attempted paths for debugging
				frappe.logger().error(f"BOQ Import: File not found")
				frappe.logger().error(f"Original file_url: {file_url}")
				frappe.logger().error(f"Attempted paths (first 10): {possible_paths[:10]}")
				
				# List files in private/files directory to help debug
				try:
					files_dir = frappe.get_site_path('private', 'files')
					if os.path.exists(files_dir):
						files_in_dir = os.listdir(files_dir)[:20]
						frappe.logger().error(f"Files in private/files: {files_in_dir}")
						
						# Try to find similar file names
						search_name = os.path.basename(file_url_decoded)
						frappe.logger().error(f"Looking for file similar to: {search_name}")
						for f in files_in_dir:
							if search_name.lower() in f.lower() or f.lower() in search_name.lower():
								frappe.logger().error(f"Similar file found: {f}")
								# Try this file
								similar_path = os.path.join(files_dir, f)
								if os.path.exists(similar_path):
									file_path = similar_path
									frappe.logger().info(f"BOQ Import: Using similar file: {file_path}")
									break
				except Exception as debug_e:
					frappe.logger().error(f"Debug listing error: {str(debug_e)}")
				
				if not file_path:
					frappe.throw(_("File not found. Please make sure the file is uploaded correctly.<br>File: {0}<br><br>{1}").format(
						file_url,
						_("Try re-uploading the file.")
					))
				
		except Exception as e:
			frappe.logger().error(f"BOQ Import: Error processing file path: {str(e)}")
			import traceback
			frappe.logger().error(f"Traceback: {traceback.format_exc()}")
			frappe.throw(_("Error processing file: {0}").format(str(e)))
		
		# Load Excel file
		wb = openpyxl.load_workbook(file_path)
		ws = wb.active
		
		# Check if this is ONLY the template file (all rows are sample data)
		sample_codes = ["CONC-001", "STEEL-001", "FORM-001", "BLOCK-001", "PLAST-001"]
		
		# Count total rows and sample rows
		total_data_rows = 0
		sample_data_rows = 0
		
		for row in ws.iter_rows(min_row=2, values_only=True):
			# Skip empty rows
			if not any(row):
				continue
			total_data_rows += 1
			# Check if this row is sample data
			if len(row) > 1 and row[1] in sample_codes:
				sample_data_rows += 1
		
		# Only block if ALL rows are sample data (template not modified)
		if total_data_rows > 0 and sample_data_rows == total_data_rows and total_data_rows <= 5:
			msg = f"""
				<div style="text-align: center; padding: 20px;">
					<h3>⚠️ {_('This appears to be the template file!')}</h3>
					<p>{_('You are trying to import the template file with sample data.')}</p>
					<p><strong>{_('Please follow these steps:')}</strong></p>
					<ol style="text-align: left; display: inline-block;">
						<li>{_('Open the Excel file')}</li>
						<li><strong>{_('Delete the sample rows')}</strong> (rows 2-6)</li>
						<li>{_('Add your actual BOQ items')}</li>
						<li>{_('Save the file')}</li>
						<li>{_('Try importing again')}</li>
					</ol>
				</div>
			"""
			frappe.throw(msg, title=_("Template File Detected"))
		
		# Warn if some sample rows still exist (but allow import)
		if sample_data_rows > 0 and total_data_rows > sample_data_rows:
			frappe.msgprint(
				_("Warning: {0} sample rows detected. Make sure you've replaced all template data with your actual BOQ items.").format(sample_data_rows),
				indicator="orange",
				title=_("Sample Data Detected")
			)
		
		# Clear existing items
		boq.items = []
		
		# Read items from Excel (starting from row 2, assuming row 1 is headers)
		# Expected columns: Seq No, Item Code, Description, UOM, Quantity, Unit Rate, Estimated Cost
		row_count = 0
		for row in ws.iter_rows(min_row=2, values_only=True):
			# Skip empty rows
			if not any(row):
				continue
			
			try:
				seq_no = row[0] if len(row) > 0 else row_count + 1
				item_code = row[1] if len(row) > 1 else f"ITEM-{row_count + 1:04d}"
				description = row[2] if len(row) > 2 else ""
				uom = row[3] if len(row) > 3 else "Nos"
				quantity = flt(row[4]) if len(row) > 4 else 0
				unit_rate = flt(row[5]) if len(row) > 5 else 0
				estimated_cost = flt(row[6]) if len(row) > 6 else 0
				
				# Add item
				boq.append("items", {
					"sequence_no": seq_no,
					"item_code": item_code,
					"description": description,
					"uom": uom,
					"quantity": quantity,
					"unit_rate": unit_rate,
					"estimated_cost": estimated_cost,
					"total_value": quantity * unit_rate
				})
				
				row_count += 1
			except Exception as e:
				frappe.log_error(f"Error importing row {row_count + 2}: {str(e)}")
				continue
		
		# Save BOQ
		boq.save()
		
		frappe.msgprint(f"Successfully imported {row_count} items from Excel")
		return {
			"success": True,
			"message": f"Imported {row_count} items",
			"items_count": row_count
		}
		
	except Exception as e:
		frappe.log_error(f"Excel import error: {str(e)}", "BOQ Excel Import")
		frappe.throw(f"Error importing Excel file: {str(e)}")


@frappe.whitelist()
def download_boq_template():
	"""Generate and download BOQ Excel template"""
	try:
		# Create workbook
		wb = openpyxl.Workbook()
		ws = wb.active
		ws.title = "BOQ Items"
		
		# Add headers with styling
		headers = ["Seq No", "Item Code", "Description", "UOM", "Quantity", "Unit Rate", "Estimated Cost"]
		for col_num, header in enumerate(headers, 1):
			cell = ws.cell(row=1, column=col_num)
			cell.value = header
			cell.font = openpyxl.styles.Font(bold=True, size=12)
			cell.fill = openpyxl.styles.PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
			cell.font = openpyxl.styles.Font(bold=True, color="FFFFFF")
			cell.alignment = openpyxl.styles.Alignment(horizontal="center", vertical="center")
		
		# Add sample data
		sample_data = [
			[1, "CONC-001", "Foundation Concrete Grade 30", "Cubic Meter", 100, 250, 200],
			[2, "STEEL-001", "Steel Reinforcement 16mm", "Ton", 50, 4800, 4500],
			[3, "FORM-001", "Formwork Timber", "Square Meter", 200, 85, 70],
			[4, "BLOCK-001", "Concrete Blocks 20x20x40", "Square Meter", 300, 45, 40],
			[5, "PLAST-001", "Internal Plastering", "Square Meter", 500, 35, 30]
		]
		
		for row_num, row_data in enumerate(sample_data, 2):
			for col_num, value in enumerate(row_data, 1):
				cell = ws.cell(row=row_num, column=col_num)
				cell.value = value
				if col_num in [5, 6, 7]:  # Numeric columns
					cell.number_format = '#,##0.00'
		
		# Adjust column widths
		column_widths = [10, 15, 40, 15, 12, 12, 15]
		for col_num, width in enumerate(column_widths, 1):
			ws.column_dimensions[openpyxl.utils.get_column_letter(col_num)].width = width
		
		# Add instructions sheet
		ws_instructions = wb.create_sheet("Instructions")
		instructions = [
			["BOQ Import Template - Instructions"],
			[""],
			["1. Fill in your BOQ items in the 'BOQ Items' sheet"],
			["2. Do not modify the header row (Row 1)"],
			["3. Keep the column order as shown"],
			["4. Required columns:"],
			["   - Seq No: Sequential number (1, 2, 3...)"],
			["   - Item Code: Unique code for the item"],
			["   - Description: Detailed item description"],
			["   - UOM: Unit of measurement (e.g., Cubic Meter, Ton, Square Meter)"],
			["   - Quantity: Item quantity"],
			["   - Unit Rate: Price per unit"],
			["   - Estimated Cost: Estimated cost per unit"],
			[""],
			["5. Delete the sample rows before importing"],
			["6. Save the file and import it in BOQ"],
			[""],
			["Common UOM values:"],
			["   - Cubic Meter (متر مكعب)"],
			["   - Square Meter (متر مربع)"],
			["   - Linear Meter (متر طولي)"],
			["   - Ton (طن)"],
			["   - Kilogram (كيلوجرام)"],
			["   - Nos (عدد)"],
			["   - Lump Sum (مقطوع)"]
		]
		
		for row_num, row_data in enumerate(instructions, 1):
			cell = ws_instructions.cell(row=row_num, column=1)
			cell.value = row_data[0]
			if row_num == 1:
				cell.font = openpyxl.styles.Font(bold=True, size=14, color="4472C4")
		
		ws_instructions.column_dimensions['A'].width = 80
		
		# Save to temp file
		import tempfile
		temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
		wb.save(temp_file.name)
		temp_file.close()
		
		# Read file content
		with open(temp_file.name, 'rb') as f:
			file_content = f.read()
		
		# Clean up temp file
		os.unlink(temp_file.name)
		
		# Return file
		frappe.local.response.filename = "BOQ_Import_Template.xlsx"
		frappe.local.response.filecontent = file_content
		frappe.local.response.type = "download"
		
	except Exception as e:
		frappe.log_error(f"Template generation error: {str(e)}", "BOQ Template Download")
		frappe.throw(_("Error generating template file: {0}").format(str(e)))


@frappe.whitelist()
def copy_boq_from_project(source_project, target_contract):
	"""Copy BOQ from another project"""
	# TODO: Implement BOQ copy functionality
	pass
