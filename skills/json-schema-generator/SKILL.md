---
name: json-schema-generator
description: Generate JSON Schema definitions for data validation. Use when the user needs to create schemas for API validation, document data structures, or configure validators.
---

# JSON Schema Generator

Create JSON Schema definitions for data validation.

## Basic Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.com/user.schema.json",
  "title": "User",
  "description": "A user account",
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid"
    },
    "email": {
      "type": "string",
      "format": "email"
    },
    "name": {
      "type": "string",
      "minLength": 1,
      "maxLength": 100
    },
    "age": {
      "type": "integer",
      "minimum": 0,
      "maximum": 150
    },
    "role": {
      "type": "string",
      "enum": ["admin", "user", "guest"]
    },
    "tags": {
      "type": "array",
      "items": { "type": "string" },
      "uniqueItems": true
    },
    "settings": {
      "$ref": "#/$defs/Settings"
    }
  },
  "required": ["id", "email", "name"],
  "additionalProperties": false,
  "$defs": {
    "Settings": {
      "type": "object",
      "properties": {
        "theme": { "type": "string" },
        "notifications": { "type": "boolean" }
      }
    }
  }
}
```

## Complex Validation

```json
{
  "type": "object",
  "properties": {
    "paymentMethod": {
      "type": "string",
      "enum": ["card", "bank"]
    }
  },
  "allOf": [
    {
      "if": {
        "properties": { "paymentMethod": { "const": "card" } }
      },
      "then": {
        "properties": {
          "cardNumber": { "type": "string", "pattern": "^[0-9]{16}$" }
        },
        "required": ["cardNumber"]
      }
    }
  ]
}
```

## TypeScript to JSON Schema

```typescript
// Using typescript-json-schema
import * as TJS from 'typescript-json-schema';

const program = TJS.getProgramFromFiles(['./types.ts']);
const schema = TJS.generateSchema(program, 'User');
```

## Validation (AJV)

```javascript
import Ajv from 'ajv';
import addFormats from 'ajv-formats';

const ajv = new Ajv({ allErrors: true });
addFormats(ajv);

const validate = ajv.compile(schema);

const data = { email: 'test@example.com', name: 'John' };
const valid = validate(data);

if (!valid) {
  console.log(validate.errors);
}
```

## Common Formats

| Format | Description |
|--------|-------------|
| email | Email address |
| uri | URI |
| uuid | UUID |
| date | ISO date |
| date-time | ISO datetime |
| ipv4 | IPv4 address |
| regex | Regular expression |
