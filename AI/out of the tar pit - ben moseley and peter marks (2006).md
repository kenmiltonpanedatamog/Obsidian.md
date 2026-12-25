# Out of the Tar Pit — Ben Moseley and Peter Marks (2006)

Ben Moseley and Peter Marks diagnose complexity as the root cause of most software failures and argue that most of it is accidental rather than inherent. They adopt Brooks's essential/accidental vocabulary but define "essential" more strictly as complexity users must care about; most mutable state, explicit control, and code volume are accidental. After critiquing object-oriented, functional, and logic programming, they propose two rules—**avoid and separate**—and sketch a hypothetical **Functional Relational Programming (FRP)** architecture built from [[functional programming]] and Codd's [[relational model]].


Source: [Papers We Love (PDF)](https://curtclifton.net/papers/MoseleyMarks06a.pdf) | Raw: [[raw/out of the tar pit - ben moseley and peter marks (2006).pdf]]

---

## 1. Complexity as the Root Cause
- **The central problem:** Unreliability, late delivery, lack of security, and poor performance can all be traced to unmanageable complexity, because complexity destroys the ability to understand a system. The authors cite Dijkstra, Corbato, Backus, Hoare, and an *Economist* estimate that software problems cost the U.S. economy $59 billion annually.
- **Simplicity is hard:** Simplicity must be deliberately recognized, sought, and prized; the first solution is often not the simplest, especially under time pressure. "Complexity breeds complexity," and "power corrupts" when languages do not enforce restrictions.
- **Two ways to understand systems:** Testing treats a system as a black box; informal reasoning examines it from the inside. Testing is inherently limited—as Dijkstra said, testing shows the presence of bugs but never their absence—and both approaches are fallible, so simplicity is more valuable than investment in either alone.
- **Scope caveat:** "Complexity" here means difficulty of understanding large systems, not computational complexity theory. A tiny program can be very simple in this sense while having a high complexity class.

## 2. Three Major Causes of Complexity
- **State:** Mutable state is arguably the largest single cause. Every added bit doubles the possible states, and a test in one state says nothing about behavior in another.
  - Hidden state produces "bad state" failures whose familiar remedies are restart, reload, or reinstall. State contamination spreads: a stateless procedure that calls a stateful one can no longer be understood locally.
  - Informal reasoning by case-by-case simulation breaks down as possible states multiply, and hidden state makes it hard to know what a procedure depends on.
- **Control:** Imperative languages force programmers to specify ordering, branching, and sequence even when they care only about relationships among values. Readers must reconstruct which ordering is significant; concurrency worsens matters, and shared-state concurrency makes even repeated tests with identical inputs and start states non-reproducible.
- **Code volume:** The easiest complexity to measure. Code managing state and control produces nonlinear growth in current systems, though Dijkstra noted this is not a law of nature—abstraction can make intellectual effort proportional to program length. Other causes include duplication, dead code, unnecessary abstraction, missed abstraction, poor modularity, and poor documentation.

## 3. Critique of the Classical Paradigms
- **Object-oriented programming (OOP):** OOP is essentially an imperative, state-centric approach. Objects bundle mutable state with access methods; encapsulation helps single-object constraints but scatters multi-object constraints across methods.
  - Intensional object identity—each object uniquely identifiable regardless of attributes—clashes with extensional identity and the relational view of the world. Value Objects and custom equivalence methods attempt to recover equality, adding code and risking non-transitive equivalence.
  - Control is conventional; actor-style message passing is an exception, but not widespread. Overall, OOP inherits the state- and control-derived problems it was meant to manage.
- **Functional programming:** Pure functional languages shun state and side effects and gain [[referential transparency]]: a function's result depends only on its visible arguments. This removes one of testing's two major weaknesses and strengthens informal reasoning.
  - The catch is modularity: simulating mutable state with extra input/output parameters forces changes through every caller that must thread the state, though it makes dependencies explicit. Monads can recover some convenience, but can easily be abused to embed a stateful, side-effecting sublanguage inside Haskell.
- **Logic programming:** Pure logic programming states axioms and searches for proofs using no mutable state. Prolog has a pure core but is read operationally—left-to-right, top-down depth-first search—so non-termination and extra-logical "cuts" complicate reasoning. Oz shows that control strategies can be specified separately from logic.

## 4. Defining Essential and Accidental Complexity
- **Stricter definition:** *Essential complexity* is inherent in, and the essence of, the users' problem; *accidental complexity* is everything else—complexity the development team would not face in an ideal world, including performance concerns and suboptimal languages or infrastructure.
- **Disagreement with Brooks:** Brooks called complexity an essential property of software and thought most remaining complexity is essential. Moseley and Marks disagree: complexity is not inherently essential, and much observed complexity is accidental. Something is essential only if the team must be concerned with it even in the ideal world; by definition, users must be concerned with it.
- **The ideal world:** Informal requirements are formalized with no ambiguity and no view to execution, then executed directly on a general-purpose infrastructure. This is the essence of declarative programming: specify what is required, not how to achieve it.
  - **State in the ideal world:** Input data that may be referenced later is the only state that must be kept; derived data—whether immutable or mutable—can be re-derived on demand and is accidental state, though mutable derived data requires an inverse. Cached derived calculations are clearly accidental; the goal is to eliminate all non-essential state, leaving no caches or hidden stores.
  - **Control in the ideal world:** Control is entirely accidental and should not appear in formal requirements. Results should be independent of which control mechanism runs them; under the "synchrony hypothesis," stateless computations take zero time, so sequential versus parallel execution is irrelevant.
  - **Practical limits:** Executable specifications may restrict expressiveness, e.g. a requirement such as ¬∃y f(y,x) has no direct operational reading; performance often makes direct execution impractical. Formal specifications also split into property-based approaches such as Larch/OBJ and model-based/state-based ones such as Z/VDM.
  - **Ease of expression:** Some derived data is most naturally modeled as state with history and previous values—for example a computer-controlled opponent's position in an interactive game. This is a second reason, after performance, to retain accidental complexity.
- **Required accidental complexity:** Performance and ease of expression can make accidental state or control necessary. Reintroducing it explicitly exposes the system to "bad state" risks from bugs in logic that manages it, so it must be handled carefully.

## 5. Recommendations: Avoid and Separate
- **Avoid:** Eliminate state and control wherever they are not truly essential. This is the overriding aim, though true essential complexity and useful accidental complexity sometimes cannot be avoided.
- **Separate:** Split the remaining complexity into independently specified components, each in a restricted language. The weaker each language, the easier its component is to reason about; the separation allows reasoning about each part alone and the whole together.
- **Kowalski's equation:** The recommendations echo Kowalski's "Algorithm = Logic + Control": logic determines meaning, while control only affects efficiency. Essential components should remain correct—if slow—when accidental pieces are removed.
- **Four-part architecture:**
  - **Essential state:** Base relvars, specified self-contained with no references to other components; changes elsewhere never require changing this specification.
  - **Essential logic:** Derived-relvar definitions using relational algebra plus pure user-defined functions, and declarative integrity constraints. It expresses what must be true and cannot modify state; it never references accidental components.
  - **Accidental state and control:** Isolated, declarative performance hints—such as storing a derived relvar, caching, indexing, parallel evaluation, or eager/lazy evaluation policies. Hints cannot refer to each other or to essential logic; changes here never force changes to essential logic.
  - **Separation benefits:** You can ignore accidental state while writing logic; the logic is referentially transparent; integrity constraints add complexity only linearly because they cannot interact; declarative constraints may even enable optimizations.
- **Handling performance:** Never manage accidental state explicitly in the logic. Declare what accidental state or physical storage is useful and let the infrastructure maintain and derive it correctly.
- **Handling ease of expression:** When derived state is the natural way to express logic, treat it as if it were essential—for example, an external observer can feed the derived data back in as if the user had typed it, preserving separation.

## 6. The Relational Model
- **Four aspects:** The relational model contributes *structure* (relations as sets of records with named attributes), *manipulation* (relational algebra/calculus), *integrity* (declarative constraints), and *data independence* (separating logical from physical layers). SQL, though widely used, is not an accurate reflection of Codd's model.
- **Access-path independence:** Relations have no duplicate rows and no inherent ordering; derived relations (views) are defined from base or derived relations. Unlike hierarchical, network, or object references, relations avoid encoding subjectively chosen access paths and avoid distinguishing entities from relationships.
- **Manipulation and closure:** The relational algebra's operations—restrict, project, product, union, intersection, difference, join, divide—all take and return relations, so expressions nest arbitrarily. Common extensions add arithmetic, aggregates, grouping, and renaming.
- **Integrity:** Constraints, including candidate/primary keys and foreign keys, are declared declaratively and must hold at all times; imperative triggers are not part of the model.
- **Parallel to essential/accidental split:** Data independence resembles the separation of logical meaning from physical representation, motivating the model's role in FRP.

## 7. Functional Relational Programming (FRP)
- **Hypothetical architecture:** FRP has never been proven in practice; the authors built token experimental implementations, including a 1,500-line Scheme prototype of the essential state and logic infrastructure. It is unrelated to functional reactive programming despite the shared acronym.
- **System components:**
  - **Essential state:** Defined solely as base relvars—for example Property, Offer, Decision, Room, Floor, and Commission in the estate-agency example.
  - **Essential logic:** Derived relations computed with relational algebra and pure functions, plus integrity constraints. The estate-agency example derives PropertyInfo, SalesCommissions, OpenOffers, PropertyForWebSite, and CommissionDue, and rejects state changes that violate constraints such as "every property has at least one room," "no one bids on their own property," "no offers after a sale," "fewer than 50 premium properties advertised," and "no more than 10 offers per bidder per property."
  - **Accidental state and control:** Declarations such as `declare store PropertyInfo`, `declare store shared Room Floor`, and `declare store separate Property (photo)` express caching and physical storage choices without touching essential logic.
  - **Interfacing (feeders and observers):** Feeders translate outside input into relational assignments to base relvars; observers react to changed derived relvars and produce output. They should be minimal, and hybrid feeders/observers should not feed observed data straight back into essential state—doing so would create accidental derived state. Exceptions for ease of expression are possible but should remain isolated.
- **Infrastructure obligations:** Store relations, evaluate relational expressions and pure functions, enforce integrity constraints, support declarative hints, accept relational assignments, and notify observers. The paper argues a custom infrastructure is feasible in lines of code small relative to large-system cost.
- **Claimed benefits:**
  - Eliminates useless accidental state and prevents logic errors from corrupting essential state with a "bad state"; bugs are fixed by correcting logic rather than scrubbing state, and systems need not be rebooted.
  - Pure functions and relational logic are testable in isolation; declarative constraints grow only linearly; no intrinsic control ordering exists in the relational component, so distributed implementations become easier (no pointers or access paths to maintain).
  - Relations avoid subjective data abstraction; allowing only disjoint union/enumeration types and forbidding nested product types discourages hidden data and excess abstraction.
  - Smaller code volume and clean team separation: one team can own essential state, another logic, another accidental performance, another interfacing, and another infrastructure.
- **Example workflow:** Owners make decisions recorded in Decision; CurrentOffer keeps the newest offer per bidder per property; Acceptance and RawSales join accepted decisions with offers and properties; PropertyForWebSite filters unsold properties; CommissionDue sums per-agent commissions. Hints like storing PropertyInfo are performance choices layered over the same declarative logic.
- **Related work and conclusion:** The authors cite Darwen and Date's *Third Manifesto*, Backus's Applicative State Transition systems, and McGill's Aldat project. They conclude that the way out of the tar pit "may not be FRP," but that it must be simplicity—achieved by avoiding complexity where possible and separating what remains.

---

## Concept Index
- **Complexity & Essence:** [[essential and accidental complexity]], [[software crisis]], [[mutable state]], [[referential transparency]]
- **Programming Paradigms:** [[object-oriented programming (oop)]], [[functional programming]], [[logic programming]], [[declarative vs imperative programming]], [[monad]]
- **Data & Architecture:** [[relational model]], [[data independence]], [[functional relational programming (frp)]], [[software invariants]], [[information hiding]], [[abstraction layers]]
- **Verification & Performance:** [[formal methods]], [[program verification]], [[static analysis]], [[performance profiling]], [[caching]]
