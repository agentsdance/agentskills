---
name: uuid-generator
description: Generate and work with UUIDs and unique identifiers. Use when the user needs to create unique IDs, understand UUID formats, or implement ID generation strategies.
---

# UUID Generator

Generate and manage unique identifiers.

## UUID Formats

| Version | Description | Use Case |
|---------|-------------|----------|
| v1 | Timestamp + MAC address | Sortable, traceable |
| v4 | Random | Most common, privacy |
| v5 | Namespace + name (SHA-1) | Deterministic |
| v7 | Timestamp + random (new) | Sortable + random |

## Generating UUIDs

### Native (Node.js & Browsers)
```javascript
// Built-in crypto API
crypto.randomUUID();  // "550e8400-e29b-41d4-a716-446655440000"
```

### uuid Package
```javascript
import { v4 as uuidv4, v5 as uuidv5, validate, version } from 'uuid';

// Random UUID (v4)
uuidv4();  // "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"

// Deterministic UUID (v5)
const NAMESPACE = '1b671a64-40d5-491e-99b0-da01ff1f3341';
uuidv5('hello', NAMESPACE);  // Always same output for same input

// Validation
validate('9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d');  // true
validate('not-a-uuid');  // false

// Get version
version('9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d');  // 4
```

## Alternative ID Formats

### NanoID (Short IDs)
```javascript
import { nanoid, customAlphabet } from 'nanoid';

nanoid();      // "V1StGXR8_Z5jdHi6B-myT" (21 chars)
nanoid(10);    // "IRFa-VaY2b" (custom length)

// Custom alphabet
const nanoid = customAlphabet('0123456789ABCDEF', 10);
nanoid();      // "4F90D13A42"
```

### ULID (Sortable)
```javascript
import { ulid } from 'ulid';

ulid();  // "01ARZ3NDEKTSV4RRFFQ69G5FAV"
// Sortable by timestamp + random suffix
```

### Snowflake (Twitter-style)
```javascript
// 64-bit IDs with embedded timestamp
// Format: timestamp (41 bits) + worker ID (10 bits) + sequence (12 bits)

class Snowflake {
  constructor(workerId = 1) {
    this.workerId = workerId;
    this.sequence = 0;
    this.lastTimestamp = -1;
  }

  generate() {
    let timestamp = Date.now();

    if (timestamp === this.lastTimestamp) {
      this.sequence = (this.sequence + 1) & 0xFFF;
      if (this.sequence === 0) {
        while (timestamp <= this.lastTimestamp) {
          timestamp = Date.now();
        }
      }
    } else {
      this.sequence = 0;
    }

    this.lastTimestamp = timestamp;

    return (BigInt(timestamp) << 22n) |
           (BigInt(this.workerId) << 12n) |
           BigInt(this.sequence);
  }
}
```

## Database ID Strategies

```javascript
// Auto-increment (SQL)
// Simple but not distributed

// UUID as primary key
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  ...
);

// Prefixed IDs (like Stripe)
function generateId(prefix) {
  return `${prefix}_${nanoid(24)}`;
}
generateId('user');  // "user_abc123..."
generateId('org');   // "org_xyz789..."
```

## When to Use What

| ID Type | Pros | Cons | Best For |
|---------|------|------|----------|
| UUID v4 | Unique, standard | Long, not sortable | General purpose |
| NanoID | Short, URL-safe | Less standardized | URLs, short codes |
| ULID | Sortable, unique | Less common | Time-series data |
| Snowflake | Sortable, compact | Complex setup | High-scale systems |
