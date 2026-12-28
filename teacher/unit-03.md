# Unit 3: Object Oriented Analysis — Teacher Guide

## At a glance
**10 hours = 10 sessions of 60 minutes.** Assumed weekly pattern: three theory sessions, then one tutorial, so Sessions 4 and 8 are tutorials. Move them if your timetable differs.

Learning objectives (from the notes):
1. Define a model, classify models and explain why teams build them.
2. Find conceptual classes using the category list and noun phrases, and decide when a description class is needed.
3. Refine a domain model with associations, multiplicities, attributes, generalization and composition.
4. Find and fix domain-model errors: software classes, operations, foreign-key attributes.
5. Draw an activity diagram with partitions, decisions, forks and joins.
6. Draw an SSD for one scenario and name system events by intent.
7. Trace a use-case realization from use case to sequence diagrams to class diagram.
8. Build a full analysis model (domain model, activity diagram, SSD) for a small new system.

What students find hardest:
- **The domain model is not a database schema or a class diagram in code.** Students who know DBMS add foreign keys (`saleID`), and students who know Java add methods.
- **Multiplicity "at a particular moment"**, and that it depends on a stated business rule (Sale–Payment `0..1`).
- **The black box.** Students put `:Sale` and `:ProductCatalog` into the SSD, and later cannot see why Figure 3.16 starts with the same message as Figure 3.11.

## Session plan

### Session 1 (60 min): What a model is (3.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions (UP phases, actor, class box compartments) | Before you start |
| 5-20 | Mini-lecture: definition of a model; the three classifications | 3.1, table of model types, Figure 3.2 |
| 20-30 | Think-pair-share: 3.1 check question 3 (classify three models) | 3.1 check |
| 30-45 | Walk through the example "Choosing models for Sagarmatha Mart": students suggest the model for each of the three questions before you reveal it | 3.1 example, Figure 3.1 |
| 45-55 | Why model: discuss the two misconceptions ("just a diagram", "shows everything"), using 3.1 check question 2 (the pharmacy owner) | 3.1 |
| 55-60 | Exit ticket: "Name the model you would draw to show who does what in the checkout process, and say why." | |

### Session 2 (60 min): Finding conceptual classes (3.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.1 check questions 1-2 | 3.1 |
| 5-20 | Mini-lecture: what a domain model contains (and does not); the representational gap; the three strategies; the category list | 3.2, Figure 3.3, category table |
| 20-40 | **Project `noun-phrase-finder.html`.** Cover the decision table first. Read the Process Sale text aloud. For *item identifier*, *price* and *receipt*, the class votes by hand (class, attribute or out of scope) before you mark it and press **Check**. Ask "what reason does the page give?" | 3.2, noun-phrase table |
| 40-50 | ConcepTest 1 (attribute or class?) | |
| 50-55 | "Attribute or conceptual class?" rule of thumb: Store vs `store : Text` | 3.2 |
| 55-60 | Exit ticket: 3.2 check question 3 (why noun phrases miss Store) | 3.2 check |

### Session 3 (60 min): Description classes, then associations and multiplicity (3.2-3.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name three categories from the category list, with one POS example each | 3.2 |
| 5-17 | Mini-lecture: description classes (empty shelf, price change) | Figure 3.4, Figure 3.5 |
| 17-25 | Pairs: 3.2 check question 2 (the cinema film and its shows) | 3.2 check |
| 25-42 | Mini-lecture: need-to-know associations, the common associations list, association notation, multiplicity "at a particular moment" | 3.3, multiplicity table |
| 42-52 | Read Figure 3.7 together: each pair reads two associations aloud as sentences, with their multiplicities, and gives the reason from the table under the figure | Figure 3.7 |
| 52-60 | Exit ticket: 3.3 check question 2 (Student–IDCard multiplicity) | 3.3 check |

### Session 4 (60 min, tutorial): Domain-model workshop
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: draw Sale–Payment on the board; why `0..1`? | Figure 3.7 table |
| 5-15 | Do the "Finding conceptual classes for Manage Inventory" example on the board, with students giving the categories | 3.2 example |
| 15-50 | In-class activity (below): futsal booking domain model in groups | |
| 50-60 | Two groups present; class spots foreign keys and operations. Set the 3.2 "Conceptual classes for Handle Returns" try as homework | 3.2 try |

### Session 5 (60 min): Attributes, generalization, composition (3.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: answers to the Handle Returns try, steps 3-4 (check against the answer key) | 3.2 try |
| 5-15 | Mini-lecture: finding attributes; foreign-key attribute is wrong | Figure 3.6 |
| 15-25 | ConcepTest 2 (`registerNumber` on Sale) | |
| 25-40 | Mini-lecture: generalization, the 100% and Is-a rules, the four motivations, abstract Payment; composition vs aggregation ("if in doubt, leave it out") | Figure 3.8, 3.3 |
| 40-50 | Pairs: 3.3 check questions 1 and 3 (SalesLineItem attributes; CashCustomer/CardCustomer) | 3.3 check |
| 50-57 | Show the domain model / DCD / ER table; ask which column each DBMS habit belongs to | 3.3 comparison table |
| 57-60 | Exit ticket (below) | |

### Session 6 (60 min): Activity diagrams (3.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: state the 100% rule and the Is-a rule; is Payment abstract? | 3.3 |
| 5-20 | Mini-lecture: notation (initial, action, decision, merge, fork, join, final), partitions. Explain the Mermaid stand-ins: black "fork"/"join" boxes are the thick bars | 3.4, Figure 3.9 |
| 20-30 | ConcepTest 3 (fork vs decision) | |
| 30-45 | Build Figure 3.10 (Reorder Stock) live, following the seven guideline steps; students call out each next step | 3.4 example, Figure 3.10 |
| 45-55 | Pairs: 3.4 check questions 1 and 2 (fork vs decision in Figure 3.9; overlapping guards at 1000) | 3.4 check |
| 55-60 | Exit ticket: 3.4 check question 3 (activity or sequence diagram for an online order) | 3.4 check |

### Session 7 (60 min): System sequence diagrams (3.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: why must a loop re-enter through a merge node? | 3.4 misconceptions |
| 5-20 | Mini-lecture: black box; notation; build Figure 3.11 from the step table: for each use-case step, the class says "event, reply or nothing" before you fill the row | 3.5, Figure 3.11 |
| 20-28 | ConcepTest 4 (naming by intent) | |
| 28-35 | External system: Figure 3.12; generic vs instance SSD, Figure 3.13 (total 418.10, change 81.90, as in Unit 1's Program 1.6) | Figures 3.12, 3.13 |
| 35-52 | **Project `ssd-builder.html`.** Part A: class votes on each step before you mark it, then press **Check**. Part B: pairs predict the four replies for `1003 x 2, 1005 x 1` with NPR 500 before **Run all** (expected total 271.20, change 228.80). Then predict what happens with NPR 250 (refused: less than 271.20) | 3.5 interactive |
| 52-60 | Exit ticket: 3.5 check question 1 (library system event) | 3.5 check |

### Session 8 (60 min, tutorial): Activity diagram and SSD practice
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.5 check questions 2-3 | 3.5 check |
| 5-30 | Groups do the "Activity diagram for Handle Returns" try (merge before the loop, complete guards at NPR 5,000, fork for slip + stock). Compare with the answer key figure | 3.4 try |
| 30-50 | Groups do the "SSD for Handle Returns" try, steps 3 and 5 | 3.5 try |
| 50-60 | Board review of the most common errors you saw; set practice Q14 (college admission activity diagram) as homework | Practice Q14 |

### Session 9 (60 min): Use-case realization and sequence diagrams (3.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: list the four system operations of Process Sale | Figure 3.11 |
| 5-20 | Mini-lecture: what a realization is (Figure 3.14), the chain from use case to design (Figure 3.15), the traceability table | 3.6, Figures 3.14-3.15 |
| 20-35 | Put Figure 3.11 and Figure 3.16 side by side. Ask: "Which message is the same? What is new?" Then explain that Unit 4 (GRASP Controller) will justify `Register` | Figure 3.16 |
| 35-50 | Walk through the example "Realizing the EnterItem system operation", steps 1-4. Students say where each word of the contract comes from in Figure 3.7 | 3.6 example |
| 50-60 | Exit ticket: 3.6 check question 1 (`ApplyDiscount` with no SSD) | 3.6 check |

### Session 10 (60 min): Class diagram and use cases; unit review (3.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.6 check question 3 (`:System` vs `:Register`) | 3.6 check |
| 5-18 | Mini-lecture: where DCD classes, methods, attributes and arrows come from; compare Figure 3.17 with Figure 3.7 (why Customer is missing) | Figure 3.17, comparison table |
| 18-38 | Pairs: the "Realize EndSale" try, steps 3-5; then 3.6 check question 2 | 3.6 try, check |
| 38-55 | Unit review: groups each take one of practice Q8, Q10, Q12 and list the marking points; compare with the answer key | Practice questions |
| 55-60 | Exit ticket (below), used as the unit check | |

## ConcepTests

**ConcepTest 1 (Session 2).** Which noun phrase from the Process Sale text should become an *attribute*, not a conceptual class?
- A. Store — catches "a store is just a name, so `store : Text`". The store has registers and staff; it is a class.
- B. **price — correct.** It is a money amount, a number in the real world.
- C. payment — catches "a payment is only an amount". It is a business transaction that must be remembered.
- D. POS checkout — catches "hardware is not part of the domain". It is a synonym for Register, a real concept.

**ConcepTest 2 (Session 5).** A student's domain model gives `Sale` the attribute `registerNumber : Integer`. What is the best judgement?
- A. Correct: it records which register captured the sale — catches the DBMS foreign-key habit.
- B. **Wrong: remove it; the association Register *Captures* Sale already records the link — correct.**
- C. Wrong: replace it with an operation `GetRegister()` — catches "domain models have methods".
- D. Wrong: make a subclass `RegisterSale` — catches using generalization for any relationship.

**ConcepTest 3 (Session 6).** After "Record payment", the POS prints the receipt *and* the store's stock is updated; both must finish before the customer leaves. Which symbols?
- A. A decision, then a merge — catches "a fork is a decision with two answers". A decision takes only one path.
- B. **A fork, then a join — correct.** Both paths run; the join waits for both.
- C. A fork, then a merge — catches "a merge waits for both". A merge passes on each flow as it arrives; only a join waits.
- D. Two separate activity diagrams — catches "parallel work cannot be drawn".

**ConcepTest 4 (Session 7).** The cashier scans a barcode with a hand scanner. Which message belongs in the SSD?
- A. `ScanBarcode()` — catches naming by device, not intent.
- B. **`EnterItem(itemID, quantity)` — correct.**
- C. `ProductCatalog.GetProductDescription(itemID)` — catches putting internal objects into the black box.
- D. Nothing; scanning is hardware — catches "only typed input counts".

## In-class activity
**Group design task: Futsal booking domain model (Session 4, 35 minutes, groups of 3-4).**

Read this aloud and write it on the board: *"A player books a court at a futsal centre in Kathmandu for a one-hour slot on a date and pays an advance by eSewa. Each centre has several courts. The hourly rate is the same for every court on weekdays and higher at weekends. The centre manager can cancel a booking."*

1. (8 min) Each student underlines noun phrases alone; the group sorts them into class, attribute, synonym and out of scope (the 3.2 method).
2. (5 min) Use the category list to find one class the text does not name.
3. (15 min) Draw the domain model: associations with names, multiplicities at a moment, attributes. No operations, no foreign keys.
4. (7 min) Write one sentence for the hardest multiplicity, stating the business rule.

**Expected output.** Classes: FutsalCentre, Court, Booking, Player, Payment (or AdvancePayment), Manager, and a description class for the rate (for example `Rate` with `dayType` and `pricePerHour`), because the rate is shared and must exist even when a court has no booking. Associations such as FutsalCentre *Has* Court (`1` to `1..*`), Player *Makes* Booking (`1` to `*`), Booking *Reserves* Court (`*` to `1`), Booking *Paid-by* Payment (`1` to `0..1` before payment). Attributes: `date`, `startTime` on Booking; `amount` on Payment. eSewa is an external system, not a class with attributes. Errors to look for: `courtID` on Booking, a method `CancelBooking()`.

## Exit ticket
Use at the end of Session 5, and again as the unit check at the end of Session 10.
1. A domain model shows `Payment` with `amount : Money`, `saleID : Integer` and `Authorize()`. Name the two errors and fix them. (This is practice Q7.)
2. In one sentence each: what is a system event, and why does the SSD show `:System` and not `:Sale`?

## Common sticking points
- **Foreign keys in the domain model.** Students are not careless here; their DBMS course taught this. Say it plainly: "In the ER diagram the key *is* the link. In the domain model the line *is* the link. Do not draw it twice." Use the comparison table at the end of 3.3.
- **Methods in the domain model.** Ask "who would do this in the real shop?" A real payment does not authorize itself. Deciding which object does the work is Unit 4.
- **Every noun becomes a class.** Ask the Larman test aloud: "Do you think of it as a number or text in the real world?" Price, yes; store, no.
- **Multiplicity over the whole lifetime.** Use a local example: a motorbike has many owners over 15 years but one blue book owner today. Then ask for the business rule behind each number.
- **Fork vs decision.** Act it out: for a decision, one student walks one way; for a fork, two students walk at once, and the join waits until both arrive.
- **Loops back into an action.** Show the implicit-join problem: the action waits for two arrivals that never come together.
- **Objects inside the SSD.** Draw a box on the board, label it `:System` and shade it. "You cannot see in. You only see what goes in and what comes out."
- **The DCD is "the domain model plus methods".** Point at Figure 3.17: Customer is missing, and there are arrows. The DCD contains only what the realized use cases need.

## Assignment idea
**Analysis model for a college canteen.** Students write a short use case "Order Meal" (main success scenario, 6-10 steps): a student orders from the counter, pays by cash or a mobile wallet, gets a token, and collects food when the token number is called. They submit:
1. Noun-phrase table and the domain model, with at least one description class.
2. An activity diagram with partitions (Student, Counter staff, Kitchen, System), including one decision and one fork/join.
3. A generic SSD for the main success scenario, and an instance SSD with real NPR values (VAT 13%).
4. A short trace: one system event to the classes it would touch.

**Rubric (20 marks):**
| Part | Marks | Full marks when |
|---|---|---|
| Domain model | 7 | Correct classes, named associations, justified multiplicities, no operations or foreign keys |
| Activity diagram | 5 | Partitions used; complete guards; fork/join used correctly; loops through a merge |
| SSDs | 5 | One black box; events named by intent; instance values and totals correct |
| Trace | 3 | Event links clearly to the use case step and to domain-model classes |
