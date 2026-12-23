# Setuid (Set-User-ID)

**Setuid** (*set-user-ID*) is a Unix permission bit that temporarily sets a process's effective user ID to the executable's owner—keeping the caller's real UID—for scoped privilege elevation without full super-user access.

- Invented and patented by Dennis Ritchie (U.S. Patent 4,135,240, placed in the public domain) to power audited utilities like `mkdir` and `passwd`.
- Usable by any owner without admin intervention, though flawed setuid binaries risk privilege escalation (modern kernels disable core dumps and strip unsafe environment variables).
- Introduced in [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]] as the seventh protection bit.

Related: [[attack surface]], [[defense in depth]], [[traps and signals]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
Sources: [Wikipedia](https://en.wikipedia.org), [Google Patents](https://patents.google.com)
