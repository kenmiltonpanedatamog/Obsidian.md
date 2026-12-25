# Reflections on Trusting Trust — Ken Thompson (1984)

In his August 1984 *Communications of the ACM* [[turing award]] lecture (for the 1983 award shared with Dennis Ritchie), Ken Thompson demonstrates the [[trusting trust attack]]—combining a [[quine (self-reproducing program)|self-reproducing program]] with [[compiler bootstrapping]] to build a self-perpetuating compiler backdoor that leaves zero trace in source code, exposing the fundamental limits of source-level trust and [[supply chain attack|software supply chain]] security.


Source: [ACM Digital Library](https://dl.acm.org/doi/10.1145/358198.358210) | Raw: [[raw/Reflections on Trusting Trust - Ken Thompson (1984).pdf]]

---

## 1. Turing Award Context & Collaboration with Ritchie
- **Humility on UNIX's rise:** Thompson attributes receiving the [[turing award]] to timing and serendipity as much as technical merit—UNIX rode the industry shift from central mainframes to autonomous minicomputers (quipping that Daniel Bobrow would be on stage instead had he been unable to afford a PDP-10 for TENEX and had to "settle" for a PDP-11).
- **Credit to the community & Dennis Ritchie:** Declining to give a standard UNIX talk ("I have not worked on mainstream UNIX in many years"), Thompson credits UNIX's broader contributors and praises his 10-year collaboration with Ritchie: across a decade, they miscoordinated only once—when both independently wrote the same 20-line [[machine code and assembly|assembly]] routine matching character-for-character.
- **Framing as a programmer:** Calling himself simply a programmer ("on my 1040 form, that is what I put down as my occupation"), he introduces "the cutest program I ever wrote" in three escalating stages.

## 2. Stage I — Self-Reproducing Programs (Quines)
- **The college puzzle:** Before video games, programmers competed to write the shortest [[quine (self-reproducing program)|self-reproducing program]]—a source program whose compiled execution outputs an exact copy of its own source (often in FORTRAN, "for the same reason that three-legged races are popular").
  - Thompson urges readers to discover the trick themselves because the insight surpasses being told.
- **Key properties of the C example (Figure 1):** Using an initialized character array `s[]` representing the rest of the program body (printed once as array entries and once as literal code), Thompson highlights two properties essential for Stage III:
  1. The program can be generated easily by another program.
  2. It can carry an arbitrary amount of "excess baggage" (even comments) that is faithfully reproduced alongside the main algorithm.

## 3. Stage II — Compiler Bootstrapping & Self-Referencing "Learning"
- **The chicken-and-egg problem:** Because the C [[compiler]] is written in C, adding new language features triggers [[compiler bootstrapping]] paradoxes.
- **The `\v` vertical-tab example (Figures 2.1–2.3):**
  - The compiler's escape-sequence parser (e.g., `if (c == 'n') return('\n');`) "knows" character codes portably across character sets and perpetuates that knowledge every time it recompiles itself.
  - Adding `if (c == 'v') return('\v');` initially fails to compile because the existing binary compiler does not yet recognize `\v`.
  - *Training phase:* Temporarily hardcode the ASCII decimal value `11` (`return(11)`), compile with the old compiler, and install the resulting binary as the official compiler. Now the portable self-referencing `return('\v')` compiles cleanly and persists forever in the binary lineage.
- **A "learning" program:** Thompson notes this is "as close to a 'learning' program as I have seen"—teach the compiler once, and self-referencing compilation preserves the knowledge without ever stating `11` in source again.

## 4. Stage III — The Self-Perpetuating Compiler Trojan Horse
- **Trojan #1 — Backdooring UNIX `login` (Figure 3.2):** Deliberately modify the C compiler's `compile()` function to match a pattern in the UNIX `login` command and miscompile it to accept either the user's encrypted password or a hardcoded master password—letting Thompson log in as any user.
  - Left in source, even a casual reading of the compiler code would immediately expose this blatant backdoor.
- **Trojan #2 — Backdooring the compiler itself (Figure 3.3):** Add a second pattern matching the C compiler's own source code, injecting a Stage I [[quine (self-reproducing program)|self-reproducing]] payload that reinserts *both* Trojans into any newly compiled C compiler.
- **Training & erasing the evidence:** Compile the modified compiler once to produce an infected binary, install it as the official C compiler, and delete both Trojans from the source files.
  - Every subsequent clean rebuild regenerates the infected compiler binary and backdoors `login` **with zero trace in source anywhere**—the canonical [[trusting trust attack]] (later addressed by David Wheeler's [[diverse double-compiling (ddc)]]).

## 5. Moral — Limits of Verification, Lower Layers & Hacker Ethics
- **No blind trust in code:** "You can't trust code that you did not totally create yourself. (Especially code from companies that employ people like me.)"
  - No amount of [[static analysis]] or source-level scrutiny protects against untrusted binaries or compromised [[supply chain attack|build toolchains]]—ultimately, you must trust the people who built the software.
- **Deeper [[abstraction layers]] widen the [[attack surface]]:** The C [[compiler]] is merely one illustrative target; the exact same attack applies to assemblers, loaders, or hardware [[microcode]]—becoming harder to detect at each lower layer ("a well-installed microcode bug will be almost impossible to detect").
- **Critique of media & teenage "hackers":** Shifting from technical warning to ethics, Thompson criticizes the press, TV, and movies for romanticizing teenage vandals (the 414 gang, Dalton gang) as "whiz kids" while vulnerable companies push state legislatures and Congress to punish unauthorized computer access with years in prison.
  - Watching teenagers testify before Congress, he warns of an "explosive" cultural gap: breaking into a computer—even when the "neighbor's door is unlocked"—must carry the same social stigma as breaking into a house or drunk driving.
- **Historical acknowledgment:** Thompson notes he first encountered this Trojan concept in an unnamed U.S. Air Force critique of early [[multics]] security (later identified as Paul Karger and Roger Schell's 1974 *Multics Security Evaluation*).

---

## Concept Index
- **Security & Trust:** [[trusting trust attack]], [[diverse double-compiling (ddc)]], [[supply chain attack]], [[attack surface]], [[static analysis]]
- **Compilers, Self-Reference & Hardware:** [[compiler]], [[compiler bootstrapping]], [[quine (self-reproducing program)]], [[machine code and assembly]], [[microcode]], [[abstraction layers]]
- **Systems & Computing History:** [[turing award]], [[multics]], [[the unix time-sharing system - dennis ritchie and ken thompson (1974)]]
