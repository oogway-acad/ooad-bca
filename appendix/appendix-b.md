# Appendix B: Telling Similar Diagrams Apart

Many UML diagrams look alike: boxes, arrows, diamonds. Students often lose marks because they draw the right shapes on the **wrong diagram**, for example decisions and parallel bars on a sequence diagram, or `:Sale` on an SSD. This appendix compares the pairs that are confused most often. For each pair there is a comparison table and a **10-second test**: one quick question that tells the two apart.

The trick behind every test is the same: first ask **what question the diagram answers**. Then look at **what the boxes stand for** (steps? objects? states? machines?) and **how time is shown** (not at all, top to bottom, left to right, or by numbers). Appendix A gives the full notation of each diagram.

## B.0 Which diagram do I draw?

| The question you want to answer | Draw | Appendix A |
|---|---|---|
| Who uses the system, and for which goals? | Use case diagram | A.8 |
| What are the steps of a business process, and who does each step? | Activity diagram (with partitions) | A.9 |
| Which events does the cashier send to the system in one scenario? | System sequence diagram (SSD) | A.11 |
| Which concepts does the shop have, and how are they related? | Domain model (class diagram, no operations) | A.1 |
| Which object sends which message to whom, in time order, for one operation? | Design sequence diagram | A.11 |
| Which objects are linked, and what messages pass along each link? | Communication diagram | A.12 |
| Which software classes, methods and references does the code need? | Design class diagram (DCD) | A.1 |
| Which states does one object pass through, and which events are allowed in each? | State machine diagram | A.10 |
| What do the objects and their values look like at one moment? | Object diagram | A.2 |
| How is the model grouped into folders or layers? | Package diagram | A.3 |
| Which parts of the software can be replaced separately, and through which interfaces? | Component diagram | A.4 |
| Which file runs on which machine, and how do machines talk? | Deployment diagram | A.5 |
| What is inside one class at run time, and how are its parts wired? | Composite structure diagram | A.6 |
| Which new stereotypes do we add to UML? | Profile diagram | A.7 |
| How do several sequence diagrams fit into one larger flow? | Interaction overview diagram | A.13 |
| Exactly when does each object change state, in seconds? | Timing diagram | A.14 |

## B.1 Activity diagram vs sequence diagram

This is the most important pair. Both can show the "flow" of Process Sale, so students mix them up. But they answer different questions.

- An **activity diagram** answers: *What steps happen, in what order, under which conditions, and who does each step?* The boxes are **actions** (verbs).
- A **sequence diagram** answers: *Which participant sends which message to which other participant, in time order?* The boxes at the top are **participants** (objects or actors); the arrows are **messages**.

| Criterion | Activity diagram | Sequence diagram |
|---|---|---|
| Purpose | Show the flow of a process or use case | Show the messages between participants for one scenario or one operation |
| What is on it | Actions, decisions, merges, forks, joins, partitions, object nodes | Lifelines, activation bars, messages, replies, combined fragments |
| Boxes stand for | Steps (things done) | Participants (things that act) |
| Arrows stand for | "Then": control flow from one step to the next | A message (a call, a signal, a reply) from sender to receiver |
| Time shown how | By following the arrows; the layout has no time meaning | Top to bottom: lower means later |
| Choices and loops | Decision and merge diamonds with guards | `alt`, `opt`, `loop` frames |
| Parallel work | Fork and join bars: easy and natural | `par` frame: possible but clumsy |
| Who does each step | Partitions (optional) | Always: each arrow starts at a sender |
| Focus | *What* is done | *Who asks whom* |
| Typical phase / who uses it | Business modeling and requirements; analysts, users, the shop owner | Analysis (SSD) and design (design sequence diagrams); designers, programmers |
| Mart example | Figure 3.9: Process Sale across Customer, Cashier and POS System | Figure 3.16 and Figure 4.17: EnterItem among Register, ProductCatalog and Sale |

**10-second test:** *Are the boxes at the top named objects with dashed lines hanging below them?* Then it is a sequence diagram. *Are the boxes rounded verb phrases joined by arrows, with diamonds?* Then it is an activity diagram.

### Worked example: one Process Sale scenario, three ways

The scenario is the main success scenario of Process Sale, paid in cash: the cashier starts a new sale, enters items one by one, ends the sale and takes cash; the system prints the receipt and updates the inventory. We draw it three times: as an activity diagram (Figure B.1), a design sequence diagram (Figure B.2) and a communication diagram (Figure B.3). Compare them one after the other.

```mermaid
%% caption: Figure B.1 — Process Sale (cash) as an activity diagram
flowchart TB
  subgraph CA["Cashier"]
    S(( )):::start --> A1(Start new sale)
    M{ } --> A3(Enter item)
    D{ }
    A5(End sale)
    A7(Take cash, enter amount)
  end
  subgraph SY["POS System"]
    A2(Create empty sale)
    A4(Look up product, record line item, show running total)
    A6(Show total with VAT)
    A8(Record payment, show change)
    F[fork]:::bar
    A9(Print receipt)
    A10(Update inventory)
    J[join]:::bar
    E((( ))):::stop
  end
  A1 --> A2 --> M
  A3 --> A4 --> D
  D -- "[more items]" --> M
  D -- "[no more items]" --> A5
  A5 --> A6 --> A7 --> A8 --> F
  F --> A9 & A10
  A9 & A10 --> J --> E
  classDef start fill:#000,stroke:#000
  classDef stop fill:#000,stroke:#000,stroke-width:4px
  classDef bar fill:#000,stroke:#000,color:#fff
```

In Figure B.1 the black boxes labelled *fork* and *join* stand for the thick UML bars; the empty diamonds are a merge (before *Enter item*) and a decision (after the line is recorded); the large filled circle stands for the bull's-eye final node.

```mermaid
%% caption: Figure B.2 — The same scenario as a design sequence diagram
sequenceDiagram
  actor Cashier
  participant R as :Register
  participant C as :ProductCatalog
  Cashier->>R: MakeNewSale()
  create participant S as :Sale
  R->>S: create()
  loop more items
    Cashier->>+R: EnterItem(itemID, quantity)
    R->>C: desc = GetProductDescription(itemID)
    R->>+S: MakeLineItem(desc, quantity)
    create participant L as :SalesLineItem
    S->>L: create(desc, quantity)
    S-->>-R: done
    R-->>-Cashier: description, running total
  end
  Cashier->>R: EndSale()
  R->>S: BecomeComplete()
  R-->>Cashier: total with VAT
  Cashier->>R: MakePayment(amount)
  R->>S: MakePayment(amount)
  create participant P as :Payment
  S->>P: create(amount)
  R-->>Cashier: change due
```

For space, Figure B.2 starts each system operation at the Cashier; Unit 4 puts a `:CashierScreen` between them. Mermaid draws create messages as solid arrows; in UML they are dashed with an open head. Printing and updating inventory are left out: to show them running in parallel you would add a `par` frame (Unit 4, topic 4.6, 'Combined fragments').

```mermaid
%% caption: Figure B.3 — The same scenario as a communication diagram (approximation: messages drawn on the links)
flowchart LR
  CA["Cashier"] -- "1: MakeNewSale()<br/>2 *[more items]: EnterItem(itemID, quantity)<br/>3: EndSale()<br/>4: MakePayment(amount)" --> R[":Register"]
  R -- "2.1: desc = GetProductDescription(itemID)" --> C[":ProductCatalog"]
  R -- "1.1: create()<br/>2.2: MakeLineItem(desc, quantity)<br/>3.1: BecomeComplete()<br/>4.1: MakePayment(amount)" --> S[":Sale"]
  S -- "2.2.1: create(desc, quantity)" --> L[":SalesLineItem"]
  S -- "4.1.1: create(amount)" --> P[":Payment"]
```

Figure B.3 numbers the four system operations 1 to 4 because it shows a whole scenario; when a communication diagram shows only one operation, its first message is usually left unnumbered (Unit 4, topic 4.6). In real UML each message is a small arrow drawn *beside* a plain link line.

**What each one shows and hides**

| Question | Activity (B.1) | Sequence (B.2) | Communication (B.3) |
|---|---|---|---|
| What are the steps, in business words? | **Shows** clearly: "Enter item", "Take cash" | Partly: hidden in message names | Partly: hidden in message names |
| Who does each step? | Shows, but only as Cashier vs "POS System" | **Shows exactly** which object: Register, Sale, ProductCatalog | **Shows exactly**, as in the sequence |
| Which object creates the line item? | **Hides** it: inside "record line item" | **Shows** it: Sale creates SalesLineItem | **Shows** it: message 2.2.1 |
| Time order | Follow the arrows | **Easiest**: read top to bottom | Read the numbers (1, 1.1, 2, 2.1, 2.2, 2.2.1, ...) |
| Repetition | Decision + merge loop | `loop` frame | `*` on message 2 |
| Parallel work (receipt and inventory) | **Shows** easily: fork and join | Needs a `par` frame (left out) | Hard to show |
| Which objects are linked (visibility) | Hides it | Hides it (only implied by arrows) | **Shows it**: each line is a link |
| Real-world steps outside the software (bagging goods) | Can show them | Cannot: only messages to objects | Cannot |
| Best reader | Shop owner, analyst | Programmer writing `Register.EnterItem` | Designer at a whiteboard |

So the activity diagram is the best for *understanding the process*; the sequence diagram is the best for *writing the code* of each method (Unit 5, topic 5.2), and the communication diagram is the best for *seeing which object needs a reference to which*.

## B.2 Sequence diagram vs communication diagram

Both are interaction diagrams and show **the same information**; many tools convert one into the other.

| Criterion | Sequence diagram | Communication diagram |
|---|---|---|
| Purpose | Messages between objects, with time order easy to read | Messages between objects, with links easy to see |
| What is on it | Lifelines, activation bars, arrows, frames | Object boxes, link lines, numbered messages |
| Time shown how | Vertical position: top to bottom | Sequence numbers: 1, 1.1, 1.2, 2 |
| Nesting of calls | Activation bars | Decimal numbers |
| Choices and loops | Frames: `alt`, `opt`, `loop`, `break`, `par` | Guards `[ ]`, `1a`/`1b`, and `*` |
| Focus | Order in time | Structure: who is linked to whom |
| Space | Grows sideways with every new object | Compact; objects go anywhere |
| Typical phase / who uses it | Design documentation, textbooks, tools | Quick design sketches on a whiteboard |
| Mart example | Figure 4.17: EnterItem with `alt` and `loop` | Figure 4.19: GetTotal with `1 *[each line]` and `1.1` |

**10-second test:** *Are there dashed lifelines and is time running down the page?* Sequence. *Are there numbers like 1.1 in front of the message names?* Communication.

## B.3 System sequence diagram (SSD) vs design sequence diagram

Same notation, different level. The SSD treats the POS as one **black box**; the design sequence diagram **opens the box**.

| Criterion | SSD | Design sequence diagram |
|---|---|---|
| Purpose | List the system events (inputs) of one scenario | Decide which objects handle one system event, and how |
| What is on it | Actors, `:System`, outside systems (Payment Authorization Service) | Software objects: `:Register`, `:Sale`, `:ProductCatalog` ... |
| Messages | System events only: `MakeNewSale()`, `EnterItem(itemID, quantity)`, `EndSale()`, `MakePayment(amount)` | One system event at the top, then the internal messages: `MakeLineItem`, `GetTotal` ... |
| Time shown how | Top to bottom | Top to bottom |
| Scope | A whole scenario (several system operations) | Usually one system operation |
| Focus | *What* the system must do | *How* the objects do it |
| Typical phase / who uses it | Analysis (Unit 3, topic 3.5); analysts | Design (Unit 3, topic 3.6; Unit 4); designers, programmers |
| Mart example | Figure 3.11: Cashier and `:System` | Figure 3.16: the same `EnterItem` arriving at `:Register` |

**10-second test:** *Is there a lifeline called `:System`?* Then it is an SSD, and there must be no `:Sale` on it.

## B.4 Activity diagram vs state machine diagram

Both have rounded boxes, arrows, a black start dot and a bull's-eye end. But the rounded boxes mean opposite things.

| Criterion | Activity diagram | State machine diagram |
|---|---|---|
| Purpose | The flow of a process | The life of **one** object |
| What is on it | Actions, decisions, forks, partitions | States, transitions `event [guard] / action`, composite states |
| A rounded box means | An **action**: something being **done** ("Enter item") | A **state**: a condition the object **is in** ("AwaitingPayment") |
| An arrow means | Go to the next action when this one ends | Change state when an **event** arrives |
| Time shown how | Follow the arrows | Follow the arrows; the object waits in a state until an event |
| How many objects | Many (partitions for different roles) | One object (or one use case) |
| Focus | Steps and who does them | Which events are allowed in which state |
| Typical phase / who uses it | Business modeling, requirements | Design of state-dependent classes (Unit 4, topic 4.5) |
| Mart example | Figure 3.10: Reorder Stock | Figure 4.14: Sale, EnteringItems → AwaitingPayment → Paid |

**10-second test:** *Read a box name aloud. Is it a verb phrase ("Print receipt")?* Activity. *Is it a condition or adjective ("Paid", "EnteringItems")?* State machine. *Are the arrows labelled with events like `EndSale`?* State machine.

## B.5 Activity diagram vs flowchart

An activity diagram grew out of the flowchart, but it can say more.

| Criterion | UML activity diagram | Traditional flowchart |
|---|---|---|
| Purpose | Business processes, use-case flows, workflows | Program logic and algorithms |
| What is on it | Actions, decisions/merges, fork/join, partitions, object nodes, signals, time events | Process boxes, decision diamonds, input/output parallelograms, start/stop ovals |
| Start and end | Filled circle; bull's-eye (and flow final ⊗) | Oval terminators "Start" and "Stop" |
| Parallel work | Yes: fork and join | No |
| Who does each step | Yes: partitions | No |
| Signals and timers | Yes: send, accept, hourglass | No |
| Meaning | Defined by token rules in the UML standard | Informal |
| Typical phase / who uses it | OOAD analysis, business modeling | Structured programming, beginners' algorithms |
| Mart example | Figure 3.9 with Customer, Cashier, POS System partitions | "Read price; total = total + price; repeat" |

**10-second test:** *Is there a thick bar or a swimlane?* Then it is an activity diagram; a flowchart has neither.

## B.6 Use case diagram vs activity diagram vs SSD (the same use case)

All three can describe **Process Sale**. Each shows a different slice of it.

| Criterion | Use case diagram | Activity diagram | SSD |
|---|---|---|---|
| Purpose | Name the goal and who takes part | Show the steps and who does them | List the system events of one scenario |
| What is on it | Actors, ovals, system boundary, include/extend | Actions, decisions, forks, partitions | Actor, `:System`, system events, replies |
| Time shown how | **Not at all** | Arrows from step to step | Top to bottom |
| Detail of Process Sale | One oval: "Process Sale" | Every step, including ones outside the software (bag the goods) | Only what crosses the system boundary: `MakeNewSale()`, `EnterItem(...)`, `EndSale()`, `MakePayment(amount)` |
| Steps outside the computer | Not shown | Shown | Not shown ("Cashier tells customer the total" is left out) |
| Typical phase / who uses it | Inception: scope with the shop owner | Requirements: process with users | Analysis: input list for design |
| Mart example | Figure 2.7 | Figure 3.9 | Figure 3.11 |

**10-second test:** *Ovals and stick figures?* Use case diagram. *Rounded action boxes with diamonds?* Activity. *One `:System` lifeline?* SSD.

Order of use in the Unified Process: use case diagram → use case text → (activity diagram if the flow is complex) → SSD → design sequence diagrams (Unit 3, topic 3.6, Figure 3.15).

## B.7 Class diagram vs object diagram

| Criterion | Class diagram | Object diagram |
|---|---|---|
| Purpose | All possible objects: the rules | Actual objects at one moment: an example |
| What is on it | Classes, attributes with types, operations, associations with multiplicities | Objects with **underlined** names, attribute **values**, links |
| Names | `Sale` | <u>sale1043 : Sale</u> |
| Attributes | `quantity : Integer` | `quantity = 4` |
| Multiplicities | Yes: `1..*` | No: you can count the objects |
| Time shown how | Not at all | One instant (a snapshot) |
| Typical phase / who uses it | Analysis and design; everyone | Checking a class diagram, explaining with data, testing |
| Mart example | Figure 3.7 / Figure 5.4 | Figure 2.8 / Figure A.4 (sale1043) |

**10-second test:** *Are the names underlined, with a colon (`sale1043 : Sale`)?* Object diagram.

## B.8 Domain model vs design class diagram (DCD)

Both are class diagrams. One describes the **shop**, the other the **software**.

| Criterion | Domain model | Design class diagram |
|---|---|---|
| Purpose | Learn and record the shop's vocabulary | Specify the C# classes to write |
| What is on it | Conceptual classes, attributes (types optional, and only conceptual ones such as `Money`), associations with names | Software classes, typed attributes, **methods**, interfaces |
| Operations | **None** | Yes: `+MakeLineItem(desc, quantity)` |
| Visibility (`+`, `-`) | No | Yes |
| Arrows on associations | No: plain lines with names like *Captures* | Yes: navigability (`Register → Sale : currentSale`) |
| Pure software classes | No (`ProductCatalog` appears only as a real catalog) | Yes: `QuickPayAdapter`, `ITaxCalculatorAdapter`, `CashierScreen` |
| Time shown how | Not at all | Not at all |
| Typical phase / who uses it | Analysis (Unit 3, topics 3.2–3.3); analysts with users | Design (Unit 3, topic 3.6; Units 4–5); designers, programmers |
| Mart example | Figure 3.7 / Figure A.2 | Figure 5.4 / Figure A.3 |

**10-second test:** *Are there operations with brackets `()` and `+`/`-` signs?* Then it is a DCD. A domain model never has operations.

## B.9 Component diagram vs deployment diagram

Both are about how the system is built and installed (implementation), so they are often drawn together. The component diagram is about **software parts**; the deployment diagram is about **machines**.

| Criterion | Component diagram | Deployment diagram |
|---|---|---|
| Purpose | Which replaceable parts, joined by which interfaces | What runs where, and how machines connect |
| What is on it | Components, lollipops (provided), sockets (required), ports, assembly connectors | Nodes (3-D boxes): devices, execution environments; artifacts; communication paths |
| Box shape | Rectangle with «component» or the two-tab icon | 3-D cube |
| Lines mean | One part needs an interface another part offers | A network or cable link, with a protocol («HTTPS», «USB») |
| Time shown how | Not at all | Not at all |
| Focus | Replaceable software parts | Hardware and installation |
| Typical phase / who uses it | Architecture design; developers | Architecture and roll-out; system administrators |
| Mart example | Figure 4.20: Sales requires ITaxCalculatorAdapter | Figure 4.21: SagarmathaPos.exe on each counter PC |

How they connect: an **artifact** (a file such as `TaxAdapters.dll`) **manifests** a component and is **deployed** on a node.

**10-second test:** *Are there 3-D boxes or the words «device» or «executionEnvironment»?* Deployment. *Lollipops and sockets?* Component.

## B.10 Package diagram vs component diagram

| Criterion | Package diagram | Component diagram |
|---|---|---|
| Purpose | Organise the **model** into groups | Divide the **system** into replaceable, deliverable parts |
| What is on it | Folder shapes, elements inside, dependencies «import», «access» | Components, provided and required interfaces, ports |
| Is it something you build and deploy? | No: only a grouping of model elements (like a namespace) | Yes: a component is built and replaced as a unit (like a `.dll`) |
| Interfaces | Not shown | Central: lollipops and sockets |
| Time shown how | Not at all | Not at all |
| Typical phase / who uses it | Any phase, to keep a large model tidy; layering | Architecture design |
| Mart example | Figure A.5: UI, Domain (Sales, Catalog, Payments), Technical Services | Figure A.6: CashierUI, Sales, TaxAdapters, Payments |

**10-second test:** *Folder with a tab?* Package. *Lollipops and sockets?* Component.

## B.11 Interaction overview diagram vs activity diagram

| Criterion | Interaction overview diagram | Activity diagram |
|---|---|---|
| Purpose | Show how several interactions fit together | Show how actions fit together |
| Nodes are | Interaction frames: `ref EnterItem`, or an inline `sd` mini sequence diagram | Actions: "Enter item" |
| Control symbols | Same: start, final, decision, merge, fork, join | Same |
| Partitions | Not used | Common |
| Typical phase / who uses it | Design, when many sequence diagrams already exist | Business modeling, requirements, algorithms |
| Mart example | Figure A.15: Process Sale as `ref` frames | Figure B.1: Process Sale as actions |

**10-second test:** *Is every node a frame labelled `ref` or `sd`?* Interaction overview.

## B.12 Timing diagram vs state machine diagram

Both show **states**. The timing diagram adds **exact time**.

| Criterion | Timing diagram | State machine diagram |
|---|---|---|
| Purpose | When exactly each state change happens, and how long it lasts | Which states exist and which events move between them |
| What is on it | Lifelines with a list of states, a stepped state line, a time axis, duration constraints `{0..30 s}` | States, transitions, guards, actions |
| Time shown how | **Left to right, with a scale** | Not measured: only order |
| Number of objects | Often two or more, drawn one under another | One |
| Shows all possible paths? | No: one example run | Yes: every legal path |
| Typical phase / who uses it | Real-time and device design | Design of state-dependent classes |
| Mart example | Figure A.16: CardPayment and CardTerminal over 20 s | Figure 4.16: CardPayment states and events |

**10-second test:** *Is there a time scale along the bottom?* Timing diagram.

## B.13 Relationships that get confused: a notation cheat-sheet

### Class relationships

Read each line by its **end symbol** and whether the line is **solid or dashed**.

| Relationship | Line | End symbol (at which end) | Read it as | Mart example | Usual C# form |
|---|---|---|---|---|---|
| Association | Solid | None, or an open arrow for navigability | "is linked to", "knows" | Register — ProductCatalog | A field holding a reference |
| Aggregation | Solid | **Hollow** diamond at the **whole** | "has, but shares" | Promotion ◇— ProductDescription | A list of objects made elsewhere |
| Composition | Solid | **Filled** diamond at the **whole** | "owns; parts die with it" | Sale ◆— SalesLineItem | A private list the whole creates |
| Generalization | Solid | **Hollow triangle** at the **parent** | "is a kind of" | CashPayment → Payment | `class CashPayment : Payment` |
| Realization | **Dashed** | **Hollow triangle** at the **interface** | "implements" | SajiloVatAdapter ⇢ ITaxCalculatorAdapter | `class SajiloVatAdapter : ITaxCalculatorAdapter` |
| Dependency | **Dashed** | Open arrow at the **supplier** | "uses for a moment" | Sale ⇢ ITaxCalculatorAdapter | A parameter or local variable |

```mermaid
%% caption: Figure B.4 — The six class relationships on one page
classDiagram
  direction LR
  class ITaxCalculatorAdapter {
    <<interface>>
  }
  class Payment {
    <<abstract>>
  }
  Register --> ProductCatalog : association (navigable)
  Promotion o-- ProductDescription : aggregation
  Sale *-- SalesLineItem : composition
  CashPayment --|> Payment : generalization
  SajiloVatAdapter ..|> ITaxCalculatorAdapter : realization
  Sale ..> ITaxCalculatorAdapter : dependency
```

Two pairs cause most mistakes:

- **Aggregation vs composition.** Ask: *if the whole is deleted, do the parts go too?* A cancelled sale takes its line items with it: composition (filled). A Dashain promotion ends but the biscuits stay on the shelf: aggregation (hollow). If unsure, Larman's advice is to draw a plain association.
- **Generalization vs realization.** Both have a hollow triangle. **Solid** line: a class inherits from a class. **Dashed** line: a class implements an interface.

**10-second test:** solid or dashed? Then: diamond (whole–part), triangle (kind-of or implements) or plain arrow (link or use)?

### Use case relationships

| Relationship | Line and arrow | Direction | Is it always performed? | Mart example |
|---|---|---|---|---|
| Association | Solid line, no arrow | Actor — use case | — | Cashier — Process Sale |
| «include» | Dashed open arrow | **From base to included** | Yes, every time | Process Sale «include» Look Up Product |
| «extend» | Dashed open arrow, with a condition | **From extension to base** | No, only when the condition holds | Apply Loyalty Discount «extend» Process Sale [membership card shown] |
| Generalization (actors) | Solid line, hollow triangle at the general actor | Child → parent | — | Supervisor → Cashier |
| Generalization (use cases) | Solid line, hollow triangle at the general use case | Child → parent | — | Pay by Cash → Make Payment |

**10-second test:** *Does the base use case make sense without the other one?* If **no**, it is «include» (arrow points away from the base). If **yes**, it is «extend» (arrow points **to** the base). If the other one is "a kind of" it, it is generalization.

## B.14 Self-check

**Q1.** The Sagarmatha Mart owner wants to see how a supplier delivery moves from the store manager to the supplier and then to accounts, with stock update and payment of the invoice happening at the same time. Which diagram do you draw, and why not a sequence diagram?

*Answer.* An **activity diagram** with partitions (Store Manager, Supplier, Inventory System, Accounts), like Figure 3.10. The question is about steps, who does them and parallel work; an activity diagram shows parallel work with a fork and a join and responsibility with partitions. A sequence diagram shows messages between objects; it would need a `par` frame for the parallel part and would not show the business steps naturally.

**Q2.** A student draws an SSD for Process Sale with lifelines `Cashier`, `:System`, `:Sale` and `:ProductCatalog`. What is wrong?

*Answer.* An SSD treats the system as a **black box**: only the actor, `:System` and outside systems (such as the Payment Authorization Service) appear. `:Sale` and `:ProductCatalog` are internal software objects; they belong on a **design** sequence diagram, which opens the box (Unit 3, topics 3.5–3.6).

**Q3.** On a diagram you see a rounded box labelled `AwaitingPayment` with an arrow labelled `MakePayment(amount) [amount >= total] / record payment`. Is this an activity diagram or a state machine diagram? Give two clues.

*Answer.* A **state machine diagram**. Clue 1: the box name is a condition the object is in, not an action being done. Clue 2: the arrow has the form `event [guard] / action`; activity-diagram arrows carry only guards on flows leaving a decision.

**Q4.** In a communication diagram you read `2.2.1: create(desc, quantity)`. Which message is it nested in, and what is the equivalent in a sequence diagram?

*Answer.* It is sent while handling message **2.2** (`MakeLineItem`), which itself is inside message **2** (`EnterItem`). In a sequence diagram the same nesting is shown by position and activation bars: the `create` arrow starts from `:Sale`'s activation bar, below the `MakeLineItem` arrow, while `:Register` is still active for `EnterItem` (compare Figures B.2 and B.3).

**Q5.** Draw the correct line for each, in words: (a) `Sale` and `SalesLineItem`; (b) `QuickPayAdapter` and `IPaymentGatewayAdapter`; (c) `Supervisor` and `Cashier` on a use case diagram; (d) Approve Large Refund and Handle Returns.

*Answer.* (a) Composition: solid line, filled diamond at `Sale`. (b) Realization: dashed line, hollow triangle at `IPaymentGatewayAdapter`. (c) Actor generalization: solid line, hollow triangle at `Cashier`. (d) «extend»: dashed open arrow **from** Approve Large Refund **to** Handle Returns, with the condition [refund > NPR 5,000].

**Q6.** The IT manager asks: "If we replace the tax module with one from another vendor, and move the database to a new server, which diagrams change?"

*Answer.* Replacing the tax module changes the **component diagram** (a new component providing `ITaxCalculatorAdapter`) and, because the new `.dll` file is installed on the counter PCs, the artifact on the **deployment diagram**. Moving the database to a new server changes only the **deployment diagram** (a new node and communication path). The class and sequence diagrams of the domain layer do not change, because `Sales` depends only on the interface.
