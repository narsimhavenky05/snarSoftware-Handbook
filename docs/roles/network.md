# Network Engineer

Category: Infrastructure

## Responsibility
Design and troubleshoot reliable connectivity and segmentation.

## Roadmap: foundation to advanced

- Foundation: OSI/TCP-IP; IPv4/IPv6; subnetting; DNS; DHCP; routing.
- Intermediate: VLANs; NAT; VPN; firewalls; TLS; packet captures; load balancing.
- Advanced: BGP concepts; overlay networks; network automation; QoS; resilient topology.

## Tools and technologies
Wireshark, iproute2, dig, traceroute, lab simulators. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Map topology → establish connectivity baseline → inspect route/DNS/TLS → capture authorized traffic → isolate fault → validate changes.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Build an isolated virtual network with segmented subnets, DNS, routing and packet-loss investigation.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain TCP handshake, MTU, NAT, DNS cache and asymmetric routing.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
