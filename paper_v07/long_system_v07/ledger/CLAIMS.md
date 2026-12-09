# v07 System claim boundaries
Doan Van Tai. Paper 3 RAN–MEC.

- System integration: two replica sockets transmit actual simulated releases from the selected site. Earlier TCP loopback checks two real local replica endpoints and a RAN controller. UDP loopback checks retirement request/reply and expiry with local socket endpoints. The LTE feedback channel is modeled with explicit latency and loss. These measurements are not live RAN hardware.
- Conditional certificate: finite-window FIFO result assumes a valid arrival envelope, available service, backlog and clock offset. The radio measurements at reassembly and the old/new cutoff are not physical-layer service contracts.
- Old protection: Property 1 follows from the common data-path prefix and complete list and correctly processed return/expiry. Empirical evidence is the prefix audit and observed old-cohort outcome equality. No guarantee for competing packets or after-switch packets comes from the property.
- Utility: Report both EPA and EVA, stock/fixed and aggressive baselines, and every claimed harm. Faster lending eligibility is not an increase in the number of compliant episodes. Return feedback has a measured bytes-and-latency cost and its channel has no simulated radio footprint.
- Route action: 0/54 improvements across a finite tested list of seven switch epochs on one shared-bearer configuration. Do not generalize to all timing or path choices.
- Competing fit: residual TBS covers reported demand plus a margin, under the scheduler's information at that opportunity. Per-packet deadline preservation is observed, never inferred from that fit expression.
- Novelty and results: the main claim is an implemented receiver-gated RAN–MEC procedure and measurements of its trade-offs. No first implementation, RF deployment or 6G validation claim.

- Transmitter-only comparison: independent 108 EVA-case mac_confirm.json. With zero or two ms cool-off the transmitter rule and receiver variant have identical compliance labels (56/108), with 6,740/6,865/6,888 protected misses, respectively. Zero observed old/competing reversals in this subset does not give the receiver rule's guarantee for the transmitter. All trials preserve the same 12-ms app release clock.
- Bounds in the theory and clock structure: common deadline time or explicit skew margin \(u-\delta>d_i\); message can be accepted only for its cutover. A valid message is strictly causal, and the proof covers admitted inherited packets with unchanged pre-action data path. Refused packet outcomes use the fixed enqueue record outside the proof.
