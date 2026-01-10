---
name: readme-generator
description: Generate professional README files for projects. Use when the user needs to create project documentation, onboarding guides, or repository descriptions.
---

# README Generator

Create comprehensive, well-structured README files.

## README Template

```markdown
# Project Name

Brief description of what this project does and who it's for.

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)
![Version](https://img.shields.io/badge/version-1.0.0-orange)

## Features

- Feature 1: Description
- Feature 2: Description
- Feature 3: Description

## Prerequisites

- Node.js >= 18
- npm or yarn
- PostgreSQL 15+

## Installation

```bash
# Clone the repository
git clone https://github.com/username/project.git
cd project

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env

# Run migrations
npm run migrate

# Start development server
npm run dev
```

## Usage

```javascript
import { Client } from 'project';

const client = new Client({ apiKey: 'your-key' });
const result = await client.doSomething();
```

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | `3000` |
| `DATABASE_URL` | Database connection string | - |
| `LOG_LEVEL` | Logging verbosity | `info` |

## API Reference

### `GET /api/users`

Returns a list of users.

**Parameters:**
- `page` (optional): Page number
- `limit` (optional): Items per page

**Response:**
```json
{
  "data": [...],
  "meta": { "total": 100 }
}
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open a Pull Request

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Acknowledgments

- Library A for inspiration
- Contributors who helped
```

## Sections Checklist

| Section | Required | Description |
|---------|----------|-------------|
| Title & Description | Yes | What the project does |
| Installation | Yes | How to set up |
| Usage | Yes | How to use |
| Configuration | If applicable | Environment variables |
| API Reference | If applicable | Endpoint documentation |
| Contributing | Recommended | How to contribute |
| License | Recommended | Legal terms |
