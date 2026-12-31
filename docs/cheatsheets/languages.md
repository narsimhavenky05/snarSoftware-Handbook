# Python, JavaScript, TypeScript and C reference

## Python
```python
def total(values: list[int]) -> int:
    return sum(values)
assert total([1, 2]) == 3
```
Use with for resources, comprehensions for transformation, generator for lazy iteration, exceptions for exceptional failures. Avoid mutable default arguments; use None sentinel.
## JavaScript / TypeScript
```ts
type Item = { id: string; quantity: number };
const total = (items: Item[]) => items.reduce((n, x) => n + x.quantity, 0);
async function load(url: string) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(String(response.status));
  return response.json();
}
```
Use const by default; numbers are floating-point; use appropriate decimal/integer representation for money. Promise rejections need handling. Validate external data at runtime; types alone do not validate JSON.
## C
```c
#include <stddef.h>
int sum(const int *a, size_t n) {
    int s = 0;
    for (size_t i = 0; i < n; ++i) s += a[i];
    return s;
}
```
The caller must provide valid memory and values whose sum fits int. Check bounds, allocation, overflow and lifetime. Build with warnings and sanitizers in development.
## Practice
Reimplement one data structure in each language and explain the memory and error model.
