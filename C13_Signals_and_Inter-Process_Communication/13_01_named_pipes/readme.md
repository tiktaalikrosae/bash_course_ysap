```
## FIFO opened read/write with exec

```text
        ┌─────────────────────┐
        │   Your Bash Script  │
        │                     │
stdin ──┤ fd 0                │
stdout ─┤ fd 1                │
stderr ─┤ fd 2                │
        │                     │
        │ fd 10  (read+write) ├──────────────┐
        │                     │              │
        └─────────────────────┘              │
                                             ▼
                                       ┌───────────┐
                                       │   FIFO     │
                                       │  "pipe"   │
                                       └───────────┘
```
