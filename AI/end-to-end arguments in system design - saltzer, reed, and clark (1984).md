# End-to-End Arguments in System Design — J. H. Saltzer, D. P. Reed, and D. D. Clark (1984)

Saltzer, Reed, and Clark articulate the **end-to-end argument** as a principle for placing functions among the modules of a distributed computer system. A function needed for application correctness can usually be implemented completely and correctly only with the knowledge and help of the application at the endpoints; low-level implementations are often incomplete and justified mainly as performance enhancements. Through file transfer, encryption, duplicate suppression, ordering, and transaction examples, the paper shows why reliable distributed systems still require endpoint responsibility and why this guideline—not an absolute rule—should guide layered design.


Source: [MIT (PDF)](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf) | Raw: [[raw/end-to-end arguments in system design - saltzer, reed, and clark (1984).pdf]]

---

## 1. The End-to-End Argument
- **Function placement is central:** Choosing proper boundaries between functions is perhaps the primary activity of a computer system designer, yet guidance for choosing those boundaries is scarce. Communication networks sharpen the question because functions can be placed in the communication subsystem, in its clients, jointly, or redundantly.
- **The argument in brief:** A function in question can be implemented completely and correctly only with the knowledge and help of the application standing at the end points of the communication system. Providing that function as a feature of the communication system itself is therefore impossible in general; an incomplete low-level version may still be useful as a performance enhancement.
- **What the argument does not claim:** Low-level reliability and other mechanisms are not useless; they can reduce how often higher-level checks fail. The claim is about necessity and correctness, not about banning every helpful lower-level measure.
- **A design guideline:** The authors emphasize that the argument is not an absolute rule but a guideline requiring careful identification of the true application endpoints. It acts as an "Occam's razor" for choosing which functions belong in a communication subsystem and gives substance to debates about layered protocols.

## 2. The Core Case: Careful File Transfer
- **The five-step transaction:**
  - Host A's file transfer program asks its file system to read the file from disk in fixed-size blocks.
  - The transfer program asks the data communication system to transmit the file, splitting it into packets whose size differs from file blocks and disk tracks.
  - The network moves the packets from A to B.
  - Host B's communication program removes packets from the protocol and hands data to the local file transfer program.
  - Host B's file transfer program asks its file system to write the received data to disk.
- **Threats to integrity:**
  - The file may have been read incorrectly due to disk hardware faults.
  - File-system, file-transfer, or communication software may make buffering/copying errors.
  - Processor or memory may suffer a transient error while buffering or copying.
  - The network may drop, corrupt, duplicate, or reorder packets.
  - Either host may crash partway through the transaction after an unknown amount of work.
- **End-to-end check and retry:** A checksum with enough redundancy is stored with the file. After transfer, host B reads the transferred copy back from its disk, recomputes the checksum, and sends it to host A for comparison with the original. Only if the checksums match does the application commit; otherwise it retries from the beginning.
  - Even if the communication system guarantees reliable delivery internally using checksums, sequence numbers, and retries, the file transfer application must still counter disk, memory, software, and host-crash threats with its own end-to-end check. Internal reliability only reduces the frequency of retries.
- **The MIT gateway anecdote:** A network connecting local networks through gateways used per-hop packet checksums, assuming bit corruption in transit was the main threat. One gateway suffered a transient error that swapped a byte pair roughly once per million bytes while copying between input and output buffers; data stored inside gateways was unprotected. Repeated source-file transfers through the defective gateway corrupted files, forcing manual comparison with old listings. Per-hop checks did not provide end-to-end protection.
- **Performance is the real lower-level tradeoff:** On a lossy network dropping one message in a hundred, the probability that all packets of a long file arrive correctly decreases exponentially with file length, so expected transfer time grows sharply if only end-to-end retries exist. Intermediate reliability measures can significantly improve performance, but they have costs: redundant data consumes bandwidth, consistency waits add delay, and applications that do not need the function still pay for a shared low-level mechanism.
  - The right amount of lower-level reliability is an engineering tradeoff, not a correctness requirement. Early hop-by-hop retries may also belong in the application or the network; the network may be more efficient via local correction, while application-level placement avoids burdening other applications, but then each application must implement its own reliability. Real-time speech has tighter delay than bit-error constraints.

## 3. Other Applications of the Argument
- **Delivery guarantees:** ARPANET's Request For Next Message (RFNM) acknowledged delivery to a host, but applications need an end-to-end "I did it" or "I didn't" from the target application—disasters can occur after message delivery but before action. If the target host accepts responsibility for eventual action, an end-to-end acknowledgement may sometimes be avoided, but applications requiring coordinated action across hosts still need a [[two-phase commit]] protocol; negative outcomes also require application-level acknowledgement.
- **Secure transmission:** Encryption performed by the communication system must be trusted to manage keys, leaves data exposed when it enters the target node and is fanned out to the application, and still leaves authenticity to the application. End-to-end encryption lets the application control authentication and key management without exposing data outside it. Network-level encryption remains complementary—for example as a firewall ensuring a misbehaving user cannot leak data; it can use a shared key with frequent changes rather than per-user keys.
- **Duplicate message suppression:** Network retries can deliver a message twice, but an application's own failure/retry procedures can also originate duplicates that look like distinct messages to the network—for example a user retrying login after no response or a system restarting a crashed transaction. Since the application must suppress its own duplicates anyway, it can also suppress network-generated duplicates, so the network need not do so.
- **FIFO message delivery:** Guaranteeing FIFO order on one virtual circuit does not order messages across independent virtual circuits or through intermediate processes. Distributed applications whose requests initiate actions at several sites need higher-level ordering control anyway.
- **Transaction management in SWALLOW:** In the SWALLOW distributed data storage system, repositories store and retrieve versioned objects via read/write messages. Duplicate writes are detected by object identifier plus version; duplicate reads merely produce duplicate responses that the originator discards. No delivery acknowledgements are needed: a read response itself acknowledges delivery, and a write acknowledgement must come from high levels confirming the data was stored safely. Eliminating delivery ACKs halves message count and reduces host and network load.
- **Identifying the ends:** Packet voice conversations and stored speech behave differently. Real-time voice dislikes retransmission delays—dropped packets are better treated as silence, a repeated packet, or noise, with human-level "please repeat that" handling occasional dropouts. Stored speech has no such delay sensitivity and benefits from reliability, while still needing end-to-end ordering and duplicate control. The argument's application depends on the actual endpoints.
- **History and other domains:**
  - CTSS printed a "wait" message on each command; early intermediate acknowledgements offered reassurance, but the authors view them as questionable end-to-end design.
  - Encryption arguments trace to Branstad (1973), Diffie–Hellman, Kent, and Needham–Schroeder; two-phase commit arguments to Gray, Lampson–Sturgis, and Reed.
  - Banking's high-level auditing, airline reservation agents who retry through crashes, and telephone exchanges that do not recover every lost call illustrate application-level recovery.
  - The datagram versus virtual-circuit debate is a debate over end-to-end placement: virtual circuits offer a convenient reliable FIFO stream, while the end-to-end view says centrally provided functions will be incomplete for some applications, which can build their own functions over datagrams.
  - Tape backup systems found that flaky drives, operators, and crashes defeated narrow low-level reliability measures; applications instead provided their own checks and recovery, as Multics's backup system did with record labels and multiple copies.
  - RISC architecture arguments resemble end-to-end reasoning: primitive instructions let clients implement exactly what they need, rather than guessing features they will end up reimplementing anyway. Lampson's open operating system argument similarly favors replaceable low-level functions and inspired kernelization efforts.

## 4. Conclusions
- **Occam's razor for subsystem design:** Because communication subsystems are often specified before their applications are known, designers are tempted to "help" by taking on too much function. Awareness of end-to-end arguments curbs that temptation.
- **Layering needs criteria:** Layered protocols are desirable for modularity, but the end-to-end argument supplies rational principles for assigning functions to layers and avoiding redundant or misplaced mechanisms.

---

## Concept Index
- **Core Principles & Networking:** [[end-to-end principle]], [[datagram]], [[abstraction layers]], [[distributed systems]]
- **Reliability & Transactions:** [[two-phase commit]], [[atomic actions]], [[idempotence]], [[shadow paging]], [[hints (computer systems)]]
- **Systems & Reasoning:** [[buffer cache]], [[time-sharing system]], [[formal methods]], [[software invariants]], [[hints for computer system design - butler w. lampson (1983)]]
