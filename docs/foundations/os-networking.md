# Operating systems and networking

## OS
Processes own address spaces; threads share process resources. Virtual memory maps pages to physical frames, faults when mapping/access is absent. System calls cross a privilege boundary. Scheduling balances throughput, latency and fairness. Locks protect invariants; deadlock requires circular wait among other conditions; impose lock ordering.
Filesystems map names to metadata/data. Caching and write buffering mean successful writes may not imply durable storage; consider fsync and atomic rename semantics. Study inode, permissions, descriptors, signals, IPC, mmap, interrupts, context switches.
## Network
DNS resolves names; TCP provides ordered byte stream, UDP datagrams; TLS authenticates peers and encrypts transit. HTTP semantics operate over transport; HTTP/3 uses QUIC. Status classes: 2xx success, 3xx redirect, 4xx client-side error, 5xx server-side error. Timeouts bound waits; retries need budgets and idempotency.
## Troubleshooting
Verify address and route, DNS resolution, port connectivity, TLS certificate, HTTP status, app logs and downstream dependency. Record evidence before changes. Practice with local VMs, a minimal TCP server and authorized packet capture.
## Advanced
Congestion control, MTU, NAT, reverse proxies, load balancers, connection pools, epoll/kqueue concepts, kernel/user mode and resource isolation.
