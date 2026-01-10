---
name: mock-data-generator
description: Generate mock data for testing and development. Use when the user needs fake data for tests, seeding databases, or prototyping.
---

# Mock Data Generator

Generate realistic fake data for testing and development.

## Faker.js

```javascript
import { faker } from '@faker-js/faker';

// Basic data types
faker.person.fullName();        // 'John Smith'
faker.internet.email();         // 'john.smith@example.com'
faker.internet.password();      // 'x7Fg2pQ9mN'
faker.phone.number();           // '555-123-4567'
faker.location.streetAddress(); // '123 Main St'
faker.date.past();              // Date object

// Generate users
function generateUser() {
  return {
    id: faker.string.uuid(),
    firstName: faker.person.firstName(),
    lastName: faker.person.lastName(),
    email: faker.internet.email(),
    avatar: faker.image.avatar(),
    createdAt: faker.date.past(),
    role: faker.helpers.arrayElement(['admin', 'user', 'guest']),
  };
}

// Generate many
const users = faker.helpers.multiple(generateUser, { count: 100 });

// Consistent data (seeded)
faker.seed(123);
const user1 = generateUser();
faker.seed(123);
const user2 = generateUser(); // Same as user1
```

## Custom Generators

```javascript
class MockDataGenerator {
  generateOrder(userId) {
    const items = faker.helpers.multiple(
      () => ({
        productId: faker.string.uuid(),
        name: faker.commerce.productName(),
        price: parseFloat(faker.commerce.price()),
        quantity: faker.number.int({ min: 1, max: 5 }),
      }),
      { count: faker.number.int({ min: 1, max: 5 }) }
    );

    return {
      id: faker.string.uuid(),
      userId,
      items,
      total: items.reduce((sum, item) => sum + item.price * item.quantity, 0),
      status: faker.helpers.arrayElement(['pending', 'processing', 'shipped', 'delivered']),
      createdAt: faker.date.recent(),
    };
  }

  generateProduct() {
    return {
      id: faker.string.uuid(),
      name: faker.commerce.productName(),
      description: faker.commerce.productDescription(),
      price: parseFloat(faker.commerce.price()),
      category: faker.commerce.department(),
      image: faker.image.url(),
      stock: faker.number.int({ min: 0, max: 100 }),
      rating: faker.number.float({ min: 1, max: 5, fractionDigits: 1 }),
    };
  }
}
```

## Factory Pattern (factory.js)

```javascript
import { Factory } from 'fishery';

const userFactory = Factory.define(({ sequence }) => ({
  id: sequence,
  email: `user${sequence}@example.com`,
  name: `User ${sequence}`,
  role: 'user',
}));

// Usage
const user = userFactory.build();
const adminUser = userFactory.build({ role: 'admin' });
const users = userFactory.buildList(10);
```

## Python (Faker)

```python
from faker import Faker

fake = Faker()

def generate_user():
    return {
        'id': fake.uuid4(),
        'name': fake.name(),
        'email': fake.email(),
        'address': fake.address(),
        'created_at': fake.date_time_this_year(),
    }

# Generate many
users = [generate_user() for _ in range(100)]

# Seed for reproducibility
Faker.seed(123)
```

## Database Seeding

```javascript
async function seedDatabase() {
  const users = faker.helpers.multiple(generateUser, { count: 50 });

  for (const user of users) {
    await prisma.user.create({ data: user });

    // Create related data
    const orderCount = faker.number.int({ min: 0, max: 10 });
    for (let i = 0; i < orderCount; i++) {
      await prisma.order.create({
        data: generateOrder(user.id),
      });
    }
  }
}
```
