---
name: code-refactorer
description: Refactor code for better readability, performance, and maintainability. Use when the user wants to improve code structure, reduce complexity, or apply design patterns.
---

# Code Refactorer

Transform code to improve quality without changing behavior.

## Refactoring Techniques

### Extract Method
Turn code blocks into well-named functions:
```python
# Before
def process_order(order):
    total = 0
    for item in order.items:
        total += item.price * item.quantity
    tax = total * 0.1
    return total + tax

# After
def calculate_subtotal(items):
    return sum(item.price * item.quantity for item in items)

def process_order(order):
    subtotal = calculate_subtotal(order.items)
    tax = subtotal * 0.1
    return subtotal + tax
```

### Replace Conditionals with Polymorphism
```python
# Before
def get_speed(vehicle_type):
    if vehicle_type == "car":
        return 120
    elif vehicle_type == "bike":
        return 25
    elif vehicle_type == "plane":
        return 900

# After
class Vehicle:
    def get_speed(self): pass

class Car(Vehicle):
    def get_speed(self): return 120

class Bike(Vehicle):
    def get_speed(self): return 25
```

## Code Smells to Address

| Smell | Solution |
|-------|----------|
| Long Method | Extract smaller methods |
| Large Class | Split into focused classes |
| Duplicate Code | Extract shared function |
| Long Parameter List | Introduce parameter object |
| Feature Envy | Move method to appropriate class |
| Magic Numbers | Replace with named constants |

## Process

1. **Understand the code** - Read and comprehend current behavior
2. **Identify smells** - Find areas needing improvement
3. **Write tests first** - Ensure behavior is preserved
4. **Refactor incrementally** - Small, safe changes
5. **Verify tests pass** - Confirm no regressions
