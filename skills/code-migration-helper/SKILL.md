---
name: code-migration-helper
description: Help migrate code between versions, frameworks, or languages. Use when the user needs to upgrade dependencies, migrate to new APIs, or convert code between technologies.
---

# Code Migration Helper

Assist with code migrations and upgrades.

## Version Migration Strategies

### Incremental Migration
```
v1.0 → v1.1 → v1.2 → v2.0
```
Upgrade step by step, fixing deprecation warnings.

### Big Bang Migration
```
v1.0 ─────────────────────→ v2.0
```
Complete rewrite, higher risk but faster.

### Strangler Fig Pattern
```
v1.0 ──┬── new feature → v2.0
       ├── new feature → v2.0
       └── migrate ────→ v2.0
```
Gradually replace old code with new.

## React Migration Examples

### Class to Functional Components

```jsx
// Before (Class)
class UserProfile extends React.Component {
  state = { user: null, loading: true };

  componentDidMount() {
    this.fetchUser();
  }

  fetchUser = async () => {
    const user = await api.getUser(this.props.userId);
    this.setState({ user, loading: false });
  };

  render() {
    if (this.state.loading) return <Loading />;
    return <div>{this.state.user.name}</div>;
  }
}

// After (Functional + Hooks)
function UserProfile({ userId }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchUser() {
      const user = await api.getUser(userId);
      setUser(user);
      setLoading(false);
    }
    fetchUser();
  }, [userId]);

  if (loading) return <Loading />;
  return <div>{user.name}</div>;
}
```

## Python 2 to Python 3

```python
# Python 2
print "Hello"
raw_input("Enter: ")
xrange(10)
dict.iteritems()
unicode("text")

# Python 3
print("Hello")
input("Enter: ")
range(10)
dict.items()
str("text")
```

```bash
# Automated conversion
2to3 -w script.py

# Check compatibility
python -m py_compile script.py
```

## Database Migration

```sql
-- Add column with default
ALTER TABLE users ADD COLUMN status VARCHAR(20) DEFAULT 'active';

-- Backfill data
UPDATE users SET status = 'active' WHERE status IS NULL;

-- Make non-nullable after backfill
ALTER TABLE users ALTER COLUMN status SET NOT NULL;
```

## Migration Checklist

| Phase | Tasks |
|-------|-------|
| Prepare | Backup, read changelogs, plan rollback |
| Test | Run on staging, check for issues |
| Migrate | Apply changes, monitor |
| Verify | Run tests, check functionality |
| Cleanup | Remove old code, update docs |

## Codemods (jscodeshift)

```javascript
// codemod.js - Rename imports
module.exports = function(fileInfo, api) {
  const j = api.jscodeshift;

  return j(fileInfo.source)
    .find(j.ImportDeclaration, {
      source: { value: 'old-package' }
    })
    .forEach(path => {
      path.node.source.value = 'new-package';
    })
    .toSource();
};

// Run: jscodeshift -t codemod.js src/
```
