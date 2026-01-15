---
name: report-generator
description: Generate reports and export data in various formats. Use when the user needs to create PDF reports, Excel exports, or formatted data summaries.
---

# Report Generator

Create reports and export data in various formats.

## PDF Generation (Node.js)

```javascript
import PDFDocument from 'pdfkit';
import fs from 'fs';

function generateReport(data) {
  const doc = new PDFDocument();
  doc.pipe(fs.createWriteStream('report.pdf'));

  // Header
  doc.fontSize(24).text('Sales Report', { align: 'center' });
  doc.moveDown();
  doc.fontSize(12).text(`Generated: ${new Date().toLocaleDateString()}`);
  doc.moveDown(2);

  // Summary section
  doc.fontSize(16).text('Summary');
  doc.fontSize(12)
    .text(`Total Revenue: $${data.totalRevenue.toLocaleString()}`)
    .text(`Total Orders: ${data.totalOrders}`)
    .text(`Average Order: $${data.avgOrder.toFixed(2)}`);
  doc.moveDown(2);

  // Table
  doc.fontSize(16).text('Top Products');
  doc.moveDown();

  const tableTop = doc.y;
  const columns = { product: 50, quantity: 300, revenue: 400 };

  // Table header
  doc.fontSize(10).font('Helvetica-Bold');
  doc.text('Product', columns.product, tableTop);
  doc.text('Quantity', columns.quantity, tableTop);
  doc.text('Revenue', columns.revenue, tableTop);

  // Table rows
  doc.font('Helvetica');
  let y = tableTop + 20;
  data.topProducts.forEach(product => {
    doc.text(product.name, columns.product, y);
    doc.text(product.quantity.toString(), columns.quantity, y);
    doc.text(`$${product.revenue.toLocaleString()}`, columns.revenue, y);
    y += 20;
  });

  doc.end();
}
```

## Excel Export (Node.js)

```javascript
import ExcelJS from 'exceljs';

async function generateExcel(data) {
  const workbook = new ExcelJS.Workbook();
  const sheet = workbook.addWorksheet('Sales Report');

  // Header row with styling
  sheet.columns = [
    { header: 'Date', key: 'date', width: 15 },
    { header: 'Product', key: 'product', width: 30 },
    { header: 'Quantity', key: 'quantity', width: 12 },
    { header: 'Revenue', key: 'revenue', width: 15 },
  ];

  sheet.getRow(1).font = { bold: true };
  sheet.getRow(1).fill = {
    type: 'pattern',
    pattern: 'solid',
    fgColor: { argb: 'FFE0E0E0' }
  };

  // Add data
  data.forEach(row => sheet.addRow(row));

  // Format currency column
  sheet.getColumn('revenue').numFmt = '$#,##0.00';

  // Add totals row
  const lastRow = sheet.rowCount + 1;
  sheet.getCell(`C${lastRow}`).value = { formula: `SUM(C2:C${lastRow-1})` };
  sheet.getCell(`D${lastRow}`).value = { formula: `SUM(D2:D${lastRow-1})` };

  await workbook.xlsx.writeFile('report.xlsx');
}
```

## Python Report

```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import pandas as pd

def generate_pdf_report(data, filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    # Title
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2, height - 50, "Sales Report")

    # Content
    c.setFont("Helvetica", 12)
    y = height - 100
    for key, value in data.items():
        c.drawString(50, y, f"{key}: {value}")
        y -= 20

    c.save()

# Excel with pandas
df.to_excel('report.xlsx', index=False, sheet_name='Data')
```
