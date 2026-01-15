---
name: performance-optimizer
description: Optimize code for better performance. Use when the user wants to improve speed, reduce memory usage, or optimize algorithms.
---

# Performance Optimizer

Identify and fix performance bottlenecks in code.

## Optimization Areas

| Area | Tools | Techniques |
|------|-------|------------|
| Algorithm | Big-O analysis | Better data structures |
| Memory | Profilers | Reduce allocations |
| I/O | Benchmarks | Caching, batching |
| Network | DevTools | Compression, CDN |
| Database | Query analyzers | Indexing, query optimization |

## Common Optimizations

### Avoid N+1 Queries
```python
# Bad: N+1 queries
for user in users:
    orders = Order.query.filter_by(user_id=user.id).all()

# Good: Single query with join
users_with_orders = User.query.options(
    joinedload(User.orders)
).all()
```

### Memoization
```javascript
// Bad: Recalculates every time
function fibonacci(n) {
  if (n <= 1) return n;
  return fibonacci(n - 1) + fibonacci(n - 2);
}

// Good: Cached results
const memo = {};
function fibonacci(n) {
  if (n in memo) return memo[n];
  if (n <= 1) return n;
  memo[n] = fibonacci(n - 1) + fibonacci(n - 2);
  return memo[n];
}
```

### Lazy Loading
```javascript
// Bad: Load everything upfront
import { heavyModule } from './heavy';

// Good: Load when needed
const heavyModule = await import('./heavy');
```

## Profiling Commands

```bash
# Node.js
node --prof app.js
node --prof-process isolate-*.log > profile.txt

# Python
python -m cProfile -o output.prof script.py
snakeviz output.prof

# Go
go test -bench=. -cpuprofile=cpu.prof
go tool pprof cpu.prof
```

## Benchmarking

```javascript
console.time('operation');
// ... code to measure
console.timeEnd('operation');
```
