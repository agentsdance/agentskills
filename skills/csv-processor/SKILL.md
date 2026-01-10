---
name: csv-processor
description: Process and analyze CSV files. Use when the user needs to parse, filter, aggregate, or transform CSV data.
---

# CSV Processor

Parse, transform, and analyze CSV files.

## Node.js (csv-parse)

```javascript
import { parse } from 'csv-parse';
import { stringify } from 'csv-stringify';
import fs from 'fs';

// Read and process CSV
const records = [];
fs.createReadStream('input.csv')
  .pipe(parse({
    columns: true,
    skip_empty_lines: true,
    trim: true
  }))
  .on('data', (row) => {
    // Transform each row
    records.push({
      ...row,
      total: parseFloat(row.price) * parseInt(row.quantity)
    });
  })
  .on('end', () => {
    console.log(`Processed ${records.length} records`);
  });

// Write CSV
const output = stringify(records, { header: true });
fs.writeFileSync('output.csv', output);
```

## Python (pandas)

```python
import pandas as pd

# Read CSV
df = pd.read_csv('data.csv', parse_dates=['date'])

# Filter
filtered = df[df['status'] == 'active']

# Aggregate
summary = df.groupby('category').agg({
    'sales': 'sum',
    'quantity': 'mean',
    'price': ['min', 'max']
}).round(2)

# Add calculated column
df['total'] = df['price'] * df['quantity']

# Handle missing values
df['name'].fillna('Unknown', inplace=True)
df.dropna(subset=['required_field'], inplace=True)

# Sort
df.sort_values(['date', 'amount'], ascending=[True, False], inplace=True)

# Save
df.to_csv('output.csv', index=False)
```

## Shell (csvkit)

```bash
# View CSV
csvlook data.csv

# Filter rows
csvgrep -c status -m "active" data.csv > filtered.csv

# Select columns
csvcut -c name,email,phone data.csv > contacts.csv

# Sort
csvsort -c amount -r data.csv > sorted.csv

# Statistics
csvstat data.csv

# SQL query on CSV
csvsql --query "SELECT name, SUM(amount) FROM data GROUP BY name" data.csv
```

## Large File Processing

```python
# Process in chunks
chunk_size = 10000
for chunk in pd.read_csv('large.csv', chunksize=chunk_size):
    process(chunk)

# Stream processing (memory efficient)
import csv
with open('large.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        process_row(row)
```

## Common Operations

| Operation | pandas | csvkit |
|-----------|--------|--------|
| View | df.head() | csvlook |
| Filter | df[condition] | csvgrep |
| Select | df[['col1','col2']] | csvcut |
| Sort | df.sort_values() | csvsort |
| Join | df.merge() | csvjoin |
