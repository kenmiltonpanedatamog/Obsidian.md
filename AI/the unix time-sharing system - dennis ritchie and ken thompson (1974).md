# The UNIX Time-Sharing System — Dennis M. Ritchie & Ken Thompson (1974)

In their landmark July 1974 *Communications of the ACM* paper (revised from the 4th ACM SOSP, October 1973), Bell Laboratories researchers Dennis M. Ritchie and Ken Thompson describe the architecture, hierarchical file system, process model, and command interface of UNIX—a lean, general-purpose [[time-sharing system]] for DEC PDP-11 minicomputers built around [[everything is a file]], the [[fork-exec model]], [[unix pipes and filters]], and a user-space [[unix shell]].


Source: [ACM Digital Library](https://dl.acm.org/doi/10.1145/357980.358014) | Raw: [[raw/The UNIX Time-Sharing System - Dennis Ritchie and Ken Thompson (1974).pdf]]

---

## 1. Origins, Hardware Environment & Rewrite in C
- **Three generations of UNIX:**
  - *1st version (1969–70):* DEC PDP-7 and PDP-9 computers (initially single-user, started by Thompson for a more hospitable programming environment).
  - *2nd version (operational Feb 1971):* Unprotected DEC PDP-11/20; ~40 Bell System installations put into service (patent/text formatting, telephone switching trouble data, service-order checking).
  - *3rd version (focus of paper):* DEC PDP-11/40 and 11/45 (16-bit word, 8-bit byte) used at Murray Hill for OS, language, network research, and document preparation.
- **Economy of hardware & effort:** Proved powerful interactive time-sharing needed neither huge budgets nor large teams—running on hardware costing as little as \$40,000, built with under two man-years of main system effort.
  - The authors' PDP-11/45 had 144 KB core memory (UNIX occupied 42 KB with generous buffers/drivers; a minimal system needed just 50 KB total), a 1 MB fixed-head disk (root + swapping), four 2.5 MB cartridge drives, one 40 MB removable disk pack drive, tape drives, 14 dataset lines, plus specialty peripherals (Picturephone, voice synthesizer, phototypesetter, satellite PDP-11/20 driving a Tektronix 611 display).
- **Rewrite from [[machine code and assembly|assembly]] to C (summer 1973):** Moving the kernel into the C language (compiled by UNIX's C [[compiler]]) increased system size by about one-third, a trade-off readily accepted for readability, modifiability, multiprogramming, and shared reentrant code.
- **Self-supporting ecosystem:** Over 100 subsystems and a dozen languages—assembler, QED-based editor (`ed`), linking loader, symbolic debugger, C, BASIC, Fortran, Snobol, TMG, YACC, M6 macro processor, text formatter—all written locally and maintained/documented under UNIX itself.

## 2. Hierarchical File System, Special Files & Protection
- **Three kinds of files:**
  - *Ordinary files:* Unstructured byte streams (`\n`-delimited text or raw binary images); the OS imposes no record sizes or internal structure, leaving formatting to user programs.
  - *Directories:* Map filenames (≤14 characters) to files in a strict rooted tree (`/` absolute vs. current-directory relative paths; `.` for self, `..` for parent). Readable like ordinary files with permission, but writable only by the kernel to preserve tree integrity and prevent severed subtrees.
  - *Special files (`/dev`):* Realize [[everything is a file]] by associating every I/O device (e.g., `/dev/ppt` paper tape, disks, comm lines, physical core memory) with a file entry—unifying file/device I/O, naming syntax, and protection checks.
- **[[hard link|Hard links]] & removable volumes (`mount`):**
  - Nondirectory files can appear in multiple directories under different names with equal status; a file exists independently of any single entry and disappears when its last link is removed.
  - `mount(ordinary_file, special_file)` replaces a leaf of the directory tree with the root directory subtree of a removable disk volume. Cross-filesystem links are forbidden so volumes can be cleanly dismounted (`..` at every filesystem root points to itself).
- **Access control & [[setuid (set-user-id)]]:**
  - Each user has a unique user ID; new files carry 7 protection bits: 6 independent read/write/execute bits for owner and others, plus a 7th **set-user-ID** bit that temporarily changes the running process's effective UID to the executable's owner while preserving the invoker's real UID.
  - Enables audited privileged utilities (like `mkdir`, owned by the exempt "super-user," which verifies authorization before creating a directory with `.` and `..`) and allows ordinary users to protect private accounting files (solving the MOO accounting problem) without admin intervention.
- **Uniform I/O system calls:** `open`, `create` (creates or truncates to zero), `read`, `write`, `seek`, and `close` operate over small integer [[file descriptor|file descriptors]] with no random-vs.-sequential distinction and no predetermined file sizes.
  - *No user-visible file locks:* Ritchie and Thompson argue locks are neither necessary (no large shared single-file databases) nor sufficient (locks don't stop confusion when two users edit copies of the same file), though kernel-internal interlocks maintain filesystem consistency.

## 3. File System Implementation, Buffering & Performance
- **[[inode|i-nodes]] & the `i-list`:** A directory entry holds only `(name, i-number)`. The `i-number` indexes the device's linear `i-list` table, whose `i-node` stores owner, protection bits, 8 block addresses, size, last-modified time, link count, and flags (directory, special, large/small).
  - Disks use 512-byte logical blocks: small files store up to 8 direct block addresses (≤4 KB); large files use 8 single-indirect blocks of 256 pointers each, reaching $8 \times 256 \times 512 = 1{,}048{,}576$ bytes (1 MB). For special files, the first address encodes a `(device type, subdevice)` byte pair.
  - `mount` uses a small kernel table mapping `(i-number, device)` to `(root i-number 1, mounted device)` during pathname traversal.
  - *Strengths & trade-offs:* The linear `i-list` enables rapid filesystem consistency checking independent of directory layout, but equal-status [[hard link|links]] make disk-space billing ambiguous (avoided in UNIX by charging no fees).
- **[[buffer cache]]:** Reading and writing appear synchronous and unbuffered to programs, yet an internal 512-byte block cache absorbs single-byte reads/writes in core memory and defers physical writes—meaning 512-byte I/O saves mostly system-call overhead rather than raw disk trips.
- **Measured efficiency:** Assembling a 7,621-line program alone on the machine took 35.9 seconds (212 lines/sec): 63.5% assembler execution, 16.5% system overhead, and 20.0% disk wait time.

## 4. Processes, Memory Images, Pipes & Traps
- **Images & processes:** An *image* is a pseudo-computer state (core memory, registers, open files, cwd); a *process* is its execution, swapped to the fixed-head disk when preempted by higher-priority work.
  - User virtual memory has 3 segments: write-protected, shared program text at address `0`; non-shared writable data starting at the next 8 KB boundary (extendable via syscall); and an automatically downward-growing stack from the top address.
- **[[fork-exec model|Process primitives]]:**
  - `fork(label)` splits a process into parent and child with independent core copies, shared open files, and distinct return points (returning the other's process ID).
  - `execute(file, arg1, ..., argn)` replaces code and data from `file` like a "jump" (returning only on error) while preserving open files, cwd, and interprocess relationships.
  - `wait()` suspends until a descendant terminates and returns its status; `exit(status)` destroys the image, closes files, and propagates status up to parent or surviving ancestors.
- **[[unix pipes and filters|Pipes]] (`pipe()`):** Creates an interprocess channel accessed through standard `read`/`write` [[file descriptor|file descriptors]] passed from parent to child across `fork`, transparently synchronizing reader and writer (limited to processes sharing a common ancestor).
- **[[traps and signals]]:** PDP-11 hardware faults (nonexistent memory, unimplemented instructions, odd addresses) trap to the kernel, by default terminating the process and dumping its image to `core` for debugging.
  - User-generated `interrupt` (delete key) halts execution without a `core` file; `quit` forces a `core` dump. Processes can catch or ignore traps/signals (Shell ignores `quit`, `ed` catches `interrupt` to halt printouts safely, software floating-point emulators catch unimplemented instructions).

## 5. The Shell, Filters & System Initialization
- **[[unix shell]] (`sh`):** An ordinary, swappable user-space command interpreter (consuming no wired-down kernel memory) that tokenizes `command arg1 ... argn`, searches the current directory then `/bin/`, forks, executes, and waits before reprompting.
- **Standard I/O & redirection:** Every program starts with [[file descriptor|file descriptors]] `0` (stdin) and `1` (stdout) inherited from the Shell. Before `execute`, the child implements `<file` or `>file` by closing `0` or `1` and opening the target (exploiting lowest-unused-FD allocation)—requiring zero redirection code inside commands and automatic cleanup on child exit.
- **[[unix pipes and filters|Filters]] & pipelines:** `ls | pr -2 | opr` runs commands concurrently connected by pipes, eliminating clumsy temporary files (`temp1`, `temp2`) and preventing monolithic option creep in programs like `ls`.
- **Multitasking & command files:** Semicolons (`ls; ed`) sequence commands; `&` (`as source >output &`) runs asynchronously because the Shell simply skips `wait` and prints the PID; parentheses (`(date; ls) >x &`) group commands; `sh < tryout` runs shell scripts with parameter substitution, filename matching, and conditionals, terminating cleanly on EOF.
- **Initialization (`init`) & custom shells:** Boot creates one `init` process, which spawns a sub-instance per dial-up terminal opening FDs `0` and `1`, prompts for login, verifies the password file, sets cwd and UID, and `execute`s the user's shell—respawning when any child exits. Replacing `sh` in the password file cleanly creates tailored or restricted interfaces (e.g., `ed` for secretarial editing, or chess/blackjack/3D tic-tac-toe games).

## 6. Design Philosophy, Influences & Operational Statistics
- **Three retrospective pillars of the [[unix philosophy]]:**
  1. *Interactive programming convenience:* Built by programmers for interactive use (interactive adapts easily to batch, not vice versa) with clean [[abstraction layers]] and no kernel-imposed "control blocks" inside user address spaces.
  2. *Size constraints ("salvation through suffering"):* Severe memory limits forced economy and elegance, pushing device-dependent routines into the OS rather than bloating binaries or paying dynamic-linking overhead.
  3. *Self-maintenance ([[dogfooding]]):* Using and modifying UNIX online from the start exposed functional and superficial flaws immediately.
- **Key historical influences:** Berkeley SDS 930 time-sharing system (`fork`), [[multics]] (I/O call design, Shell name/role, early process-per-command idea later dropped by Multics for efficiency), and TENEX.
- **Scale, usage & reliability (1+ year on early PDP-11/45):**
  - *Capacity:* 72 users (14 max simultaneous), 300 directories, 4,400 files, 34,000 512-byte disk blocks.
  - *Daily load:* 1,800 commands, 4.3 CPU hrs (excluding a lowest-priority background idle task that computed $e - 2$ to 1 million digits and generated base-2 composite pseudoprimes), 70 connect hrs, 30 users, 75 logins.
  - *Top CPU / accesses:* CPU led by C compiler (15.7%), users' programs (15.2%), editor (11.7%), Shell (5.8%), chess (5.3%); accesses led by editor (15.3%), `ls` (9.6%), `rm` (6.3%), C compiler (6.3%).
  - *Reliability:* ~1 unscheduled crash every other day (~2/3 hardware such as power dips/spurious interrupts, ~1/3 software), one filesystem loss from repeated power-fail traps (backed up 3 days), longest uptime ~2 weeks, ~98% total uptime.

---

## Concept Index
- **Operating Systems & Architecture:** [[time-sharing system]], [[multics]], [[unix philosophy]], [[everything is a file]], [[abstraction layers]], [[dogfooding]]
- **File Systems & Storage:** [[inode]], [[hard link]], [[file descriptor]], [[buffer cache]]
- **Processes, Shell & Security:** [[fork-exec model]], [[unix pipes and filters]], [[unix shell]], [[setuid (set-user-id)]], [[traps and signals]]
- **Languages & Tooling:** [[compiler]], [[machine code and assembly]], [[turing award]]
