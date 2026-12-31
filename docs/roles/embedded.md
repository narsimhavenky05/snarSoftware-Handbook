# Embedded / Firmware Engineer

Category: Systems

## Responsibility
Create hardware-constrained software with deterministic behavior.

## Roadmap: foundation to advanced

- Foundation: C/C++; MCU registers; GPIO; timers; interrupts; electronics basics.
- Intermediate: UART/I2C/SPI; RTOS tasks; DMA; bootloader; watchdog; power.
- Advanced: Real-time scheduling; memory budgets; secure boot; OTA rollback; hardware-in-loop testing.

## Tools and technologies
ARM toolchains, Zephyr/FreeRTOS, JTAG, logic analyzer. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Read datasheets → map interfaces and timing → prototype driver → test with instrumentation → handle faults → package firmware and rollback.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Build a sensor logger with ring buffer, watchdog, power budget and hardware simulation.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain ISR constraints, volatile vs atomic, priority inversion and watchdogs.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
