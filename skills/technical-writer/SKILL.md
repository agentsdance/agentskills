---
name: technical-writer
description: Write technical documentation and guides. Use when the user needs to create user guides, technical specifications, or how-to articles.
---

# Technical Writer

Create clear, comprehensive technical documentation.

## Documentation Types

| Type | Purpose | Audience |
|------|---------|----------|
| Tutorial | Learn by doing | Beginners |
| How-to Guide | Accomplish a task | Practitioners |
| Reference | Technical details | Developers |
| Explanation | Understand concepts | All levels |

## Tutorial Structure

```markdown
# How to Build a REST API with Express

## Overview
In this tutorial, you'll learn how to create a REST API using Express.js.
By the end, you'll have a working API with CRUD operations.

**Prerequisites:**
- Node.js 18+ installed
- Basic JavaScript knowledge
- Familiarity with HTTP concepts

**Time:** 30 minutes

## Step 1: Set Up the Project

First, create a new directory and initialize npm:

```bash
mkdir my-api && cd my-api
npm init -y
npm install express
```

## Step 2: Create the Server

Create `server.js` with the following code:

```javascript
const express = require('express');
const app = express();
// ... rest of code
```

## Step 3: Add Routes
...

## What You Learned

- How to set up an Express server
- How to create RESTful routes
- How to handle JSON data

## Next Steps

- Add authentication
- Connect to a database
- Deploy to production
```

## How-to Guide Structure

```markdown
# How to Deploy to AWS Lambda

## Problem
You need to deploy your Node.js function to AWS Lambda.

## Solution

1. Package your code:
   ```bash
   zip -r function.zip .
   ```

2. Upload to Lambda:
   ```bash
   aws lambda update-function-code \
     --function-name my-function \
     --zip-file fileb://function.zip
   ```

## Discussion
This approach works for functions under 50MB. For larger
deployments, consider using container images or S3.
```

## Writing Tips

| Tip | Example |
|-----|---------|
| Use active voice | "Create a file" not "A file should be created" |
| Be concise | Remove unnecessary words |
| Show, don't tell | Include code examples |
| Use consistent terms | Pick one term and stick with it |
| Add visuals | Diagrams, screenshots where helpful |
