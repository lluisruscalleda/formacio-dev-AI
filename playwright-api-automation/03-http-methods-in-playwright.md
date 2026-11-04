# Step 3 — HTTP methods in Playwright API testing

## HTTP methods overview

### GET — fetch data

- **Purpose:** read resources without changing server state.
- **Example:** fetch a user profile or list of orders.

### POST — create data

- **Purpose:** create a new resource.
- **Body:** JSON or form payload in the request.
- **Example:** create an order or register a user.

### PUT — update full resource

- **Purpose:** replace an entire resource representation.
- **Example:** update all fields on a user record.

### PATCH — partial update

- **Purpose:** change only supplied fields.
- **Example:** update a user’s display name without touching other columns.

### DELETE — remove data

- **Purpose:** delete or cancel a resource.
- **Example:** delete a test user or cancel an order.

## HTTP methods comparison

| Method | Purpose | Example use |
|--------|---------|-------------|
| GET | Fetch data | Get user profile |
| POST | Create new data | Create order or user |
| PUT | Update full resource | Replace user details |
| PATCH | Partial update | Change one field |
| DELETE | Remove data | Delete user or order |

## Request and response samples (conceptual)

**GET user profile**

```http
GET /api/users/123 HTTP/1.1
Host: api.example.com
Accept: application/json
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": 123,
  "name": "John Doe",
  "email": "john.doe.example"
}
```

**POST create order**

```http
POST /api/orders HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
  "productId": 101,
  "quantity": 2
}
```

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "orderId": 555,
  "status": "created"
}
```

## Tips for testers

- Assert **status codes** for happy path and error paths (200, 201, 400, 404).
- Verify **payload** fields, types, and required keys—not only status.
- Cover **negative cases**: invalid id, missing auth, wrong content type.
- Send **invalid input**: empty strings, out-of-range numbers, malformed JSON.
- **Clean up** data created in POST tests (DELETE or dedicated teardown API).

## Simple API request flow

```mermaid
flowchart LR
  C[Client: Playwright test] --> M[HTTP method]
  M --> S[API server]
  S --> R[Response: status and data]
```

## Hands-on — one spec sketch (JSONPlaceholder)

JSONPlaceholder simulates CRUD; ids 1–100 exist for PUT/PATCH/DELETE. Created POST bodies are not persisted server-side, but the pattern matches real APIs.

Save as `tests/http-verbs.spec.ts`:

```typescript
import { test, expect } from 'PLAYWRIGHT_TEST';

const base = 'https://jsonplaceholder.typicode.com';

test.describe('HTTP verbs', () => {
  test('GET post', async ({ request }) => {
    const response = await request.get(`${base}/posts/1`);
    expect(response.status()).toBe(200);
    const post = await response.json();
    expect(post.id).toBe(1);
  });

  test('POST new post', async ({ request }) => {
    const response = await request.post(`${base}/posts`, {
      data: { title: 'api lab', body: 'created in test', userId: 1 },
    });
    expect(response.status()).toBe(201);
    const created = await response.json();
    expect(created.title).toBe('api lab');
    // Real APIs: store created.id and DELETE in afterEach
  });

  test('PUT replace post', async ({ request }) => {
    const response = await request.put(`${base}/posts/1`, {
      data: {
        id: 1,
        title: 'replaced title',
        body: 'full replace',
        userId: 1,
      },
    });
    expect(response.status()).toBe(200);
    const updated = await response.json();
    expect(updated.title).toBe('replaced title');
  });

  test('PATCH partial post', async ({ request }) => {
    const response = await request.patch(`${base}/posts/1`, {
      data: { title: 'patched title only' },
    });
    expect(response.status()).toBe(200);
    const patched = await response.json();
    expect(patched.title).toBe('patched title only');
  });

  test('DELETE post', async ({ request }) => {
    const response = await request.delete(`${base}/posts/1`);
    expect(response.ok()).toBeTruthy();
  });
});
```

### Cleanup pattern for real environments

```typescript
let resourceId: number | undefined;

test.afterEach(async ({ request }) => {
  if (resourceId !== undefined) {
    await request.delete(`${base}/items/${resourceId}`);
    resourceId = undefined;
  }
});
```

Register `resourceId` inside POST tests when your API returns a persistent id.

---

[Index](index.md) | [← Prev](02-playwright-api-basics.md) | [Next →](04-assertions-validations-and-authentication.md)
