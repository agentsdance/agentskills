---
name: chart-generator
description: Generate charts and data visualizations. Use when the user needs to create graphs, dashboards, or visual representations of data.
---

# Chart Generator

Create data visualizations with various charting libraries.

## Chart.js

```html
<canvas id="chart"></canvas>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script>
new Chart(document.getElementById('chart'), {
  type: 'line',
  data: {
    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    datasets: [{
      label: 'Sales',
      data: [12, 19, 3, 5, 2, 3],
      borderColor: 'rgb(75, 192, 192)',
      tension: 0.1,
      fill: false
    }]
  },
  options: {
    responsive: true,
    plugins: {
      title: { display: true, text: 'Monthly Sales' }
    }
  }
});
</script>
```

## React with Recharts

```jsx
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

const data = [
  { month: 'Jan', sales: 4000, profit: 2400 },
  { month: 'Feb', sales: 3000, profit: 1398 },
  { month: 'Mar', sales: 2000, profit: 9800 },
];

function SalesChart() {
  return (
    <LineChart width={600} height={300} data={data}>
      <CartesianGrid strokeDasharray="3 3" />
      <XAxis dataKey="month" />
      <YAxis />
      <Tooltip />
      <Legend />
      <Line type="monotone" dataKey="sales" stroke="#8884d8" />
      <Line type="monotone" dataKey="profit" stroke="#82ca9d" />
    </LineChart>
  );
}
```

## D3.js Bar Chart

```javascript
const data = [
  { label: 'A', value: 30 },
  { label: 'B', value: 80 },
  { label: 'C', value: 45 },
];

const svg = d3.select('#chart')
  .append('svg')
  .attr('width', 400)
  .attr('height', 300);

const xScale = d3.scaleBand()
  .domain(data.map(d => d.label))
  .range([0, 400])
  .padding(0.2);

const yScale = d3.scaleLinear()
  .domain([0, d3.max(data, d => d.value)])
  .range([300, 0]);

svg.selectAll('rect')
  .data(data)
  .enter()
  .append('rect')
  .attr('x', d => xScale(d.label))
  .attr('y', d => yScale(d.value))
  .attr('width', xScale.bandwidth())
  .attr('height', d => 300 - yScale(d.value))
  .attr('fill', '#4CAF50');
```

## Python (matplotlib)

```python
import matplotlib.pyplot as plt
import numpy as np

# Line chart
plt.figure(figsize=(10, 6))
plt.plot(['Jan', 'Feb', 'Mar'], [10, 20, 15], marker='o')
plt.title('Monthly Sales')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.savefig('chart.png')
```

## Chart Types

| Type | Use Case |
|------|----------|
| Line | Trends over time |
| Bar | Category comparison |
| Pie | Part-to-whole |
| Scatter | Correlation |
| Area | Volume over time |
