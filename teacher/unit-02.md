# Unit 2: Unified Modeling Language (UML) — Teacher Guide

## At a glance
**Hours:** 8 (six 60-minute theory sessions and two 60-minute tutorials, i.e. two teaching weeks).

**Learning objectives**
1. Describe what UML is and is not, and how Booch, OMT and OOSE merged into UML 2.
2. Explain the building blocks (things, relationships, diagrams) and the common mechanisms (stereotypes, tagged values, constraints, notes).
3. Draw classes, objects, multiplicities and the six class relationships, and write the matching C#.
4. Classify the UML 2 diagrams as structure or behavior, and choose a diagram for a modeling question.
5. Use include, extend and generalization in use case diagrams, and generalization/specialization in class diagrams.
6. Explain iterative and incremental development and the four UP phases with their milestones.
7. Plan the iterations of a small project and justify which use cases go first.

**Hardest ideas for this class**
- **Aggregation vs composition vs dependency** (Figure 2.5, Program 2.1): any "has" becomes a diamond, and a parameter becomes an association.
- **«extend» vs generalization, and the arrow directions** (Figure 2.11): Java's `extends` makes students read «extend» as inheritance.
- **Phases are not disciplines** (Figure 2.14, discipline table): students map Inception/Elaboration/Construction/Transition onto waterfall stages, which they are also learning in Software Engineering.

Say once that Larman writes `makeNewSale()`, we write `MakeNewSale()`. Many dates in 2.1 carry [verify]; do not test exact years beyond 1997 (UML 1.1, OMG).

## Session plan

### Session 1 (60 min): 2.1 What UML is, and its history
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions | Before you start |
| 5-12 | Story hook: the five students drawing "the design" in five notations. Ask "What would fix this?" and take three answers | The big picture |
| 12-25 | Mini-lecture: definition of UML, model, artifact; the four jobs with the POS examples | 2.1 definition, The four jobs |
| 25-32 | Think-pair-share: "A friend says: we use UML, so we don't need a process." What is wrong? (2.1 Check Q1). Then the three points of "What UML is not" | What UML is not |
| 32-47 | Mini-lecture: method wars, Booch/OMT/OOSE and the strength of each, unification, OMG, UML 2. Draw the timeline of Figure 2.2 on the board as you go | History, Figure 2.2 |
| 47-55 | Pairs write the Q8 marking points from memory, then compare with the notes | Q8 |
| 55-60 | Exit ticket | |

### Session 2 (60 min): 2.2 Building blocks and class notation
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.1 Check Q2 and Q3 | 2.1 Check |
| 5-20 | Mini-lecture: things (structural, behavioral, grouping, annotational) with Figure 2.3; "nouns, verbs, sentences" | 2.2, Figure 2.3, Things table |
| 20-35 | Class notation: compartments, visibility, multiplicity, navigability. Students read Figure 2.4 aloud in one sentence each line, as the notes do | Class notation, Figure 2.4 |
| 35-50 | Common mechanisms: specifications, adornments, common divisions, extensibility. Pairs write one stereotype, one tagged value and one constraint for the POS (2.2 Check Q3) | Rules and common mechanisms |
| 50-55 | Quick board drill: the `{quantity >= 1}` constraint and Program 1.3's invariant are the same rule | |
| 55-60 | Exit ticket | |

### Session 3 (60 min): 2.2 The six relationships, in UML and C#
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the four kinds of structural thing you remember; what is a stereotype? | 2.2 |
| 5-18 | Mini-lecture: the four basic relationships, then the six-row table. Stress "the symbol at the end of the line carries the meaning" | Relationships, six-relationship table |
| 18-28 | Figure 2.5 beside Program 2.1. Students hand-check the output before you show it: 4 × 25 + 2 × 45 = 190, VAT 24.70, total NPR 214.70, change from 500 is NPR 285.30. Point at `Promotion.Add` (shared), `MakeLineItem` (owned), `GetTotal(tax)` (dependency) | Figure 2.5, Program 2.1 |
| 28-35 | **ConcepTest 1** (vote, pair discussion, re-vote) | |
| 35-42 | Worked example "Turning requirement sentences into UML relationships": cover the answers, students decide each line first | Example in 2.2 |
| 42-55 | **Interactive page `uml-relationship-drill.html`** (projected). On item 2 (the Dashain offer) stop and have the class vote: hollow or filled diamond, and at which end? Then go through all twelve; the class votes on each before you click. For each miss, the class says the "is part of" / "is a kind of" sentence aloud | Interactive box in 2.2 |
| 55-60 | Exit ticket | |

### Session 4 (60 min, tutorial): relationships practice and exam technique
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.2 Check Q1 and Q2 | 2.2 Check |
| 5-17 | Pairs do the Try box "Read the notation" (items 2 and 3, with the C# for each line). Two pairs write theirs on the board | Try box (2.2) |
| 17-30 | Short-answer drill: Q3, Q4 and Q7, each in 60 words; swap and mark with the answer key | Q3, Q4, Q7 |
| 30-50 | Students use the drill page's "Draw your own" panel on their phones or laptops: draw three links from their own major project and justify each in one sentence | `uml-relationship-drill.html` |
| 50-57 | Q2 and Q1 as a 2-minute written quiz; neighbour marks | Q1, Q2 |
| 57-60 | Preview: bring one question you would ask about a library system | |

### Session 5 (60 min): 2.3 UML diagrams
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the six class relationships and draw the end symbol of each | 2.2 |
| 5-15 | Hook: the Bhaktapur house with many plans. Definitions: diagram, view, structure vs behavior; model vs diagram | 2.3 definition |
| 15-25 | Figure 2.6 (the 14 types) and the purpose table. Students sort the 14 names into two columns before you reveal | Figure 2.6, table |
| 25-40 | Tour: use case (Figure 2.7), object (Figure 2.8: same sale as Program 2.1), state machine (Figure 2.9), activity (Figure 2.10). For each, say what the real UML symbol looks like | A short tour, Figures 2.7-2.10 |
| 40-47 | **ConcepTest 2** | |
| 47-55 | Worked example "Which diagram answers the team's question?": read each question, class names the diagram before you reveal | Choosing a diagram, example |
| 55-60 | Exit ticket | |

### Session 6 (60 min): 2.4 Include, extend, generalization, specialization
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.3 Check Q1 and Q3 | 2.3 Check |
| 5-18 | Mini-lecture: include (Look Up Product), extend (Apply Loyalty Discount at "before payment"), the include/extend table. Say "the arrow starts at the use case that knows about the other" | Include, Extend, table |
| 18-25 | **ConcepTest 3** | |
| 25-33 | Actor and use case generalization; read Figure 2.11 aloud, including what real UML draws | Generalization of actors and use cases, Figure 2.11 |
| 33-45 | Class generalization/specialization: Figure 2.12, then Program 2.2. Ask "what price does the milk print?" before showing output (NPR 88.00) | Figure 2.12, Program 2.2 |
| 45-55 | The 100% rule and the is-a rule; worked example "Should this be a subclass of Payment?" Students judge each of the four before you reveal | When is a subclass justified?, example |
| 55-60 | Exit ticket | |

### Session 7 (60 min): 2.5 Iterative development and the Unified Process
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.4 Check Q1 and Q2 | 2.4 Check |
| 5-15 | Hook: the 8-month waterfall POS. Definitions: iteration, iterative vs incremental, timeboxing; Figure 2.13; the waterfall vs UP table | 2.5, Figure 2.13 |
| 15-25 | The four UP characteristics, the four phases and milestones (Figure 2.14, phase table) | The Unified Process, The four phases |
| 25-30 | Disciplines and the "hump" table: phases are about time, disciplines about kinds of work | Disciplines |
| 30-37 | **ConcepTest 4** | |
| 37-52 | **Interactive page `up-iterations.html`** (projected). First at 3-week iterations: class predicts the milestone weeks (1, 7, 16, 19) before you step. Then follow the interactive box: set 2 weeks, press "Apply length", have the class predict the Lifecycle Architecture week (5) and the Product Release week (13) and what works when elaboration ends, then step with "Next →". Finally tick "Compare with waterfall": when does the owner first see a working sale in each plan? | Example and interactive box in 2.5 |
| 52-55 | Ask: "13 weeks instead of 19: is it the same project?" (Try box "Shorter iterations" item 3: no, each timebox holds less work) | Try box (2.5) |
| 55-60 | Exit ticket | |

### Session 8 (60 min, tutorial): case practice
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.5 Check Q3 | 2.5 Check |
| 5-15 | Pairs do Try "Model returns" items 2 and 3; check against the unit's course rule (Supervisor approves refunds above NPR 5,000; cash only) | Try box (2.4) |
| 15-45 | **In-class activity** (below): the bus ticket case, Q13 | Q13 |
| 45-55 | Show the Q13 marking points and model answer; groups mark their own work | Answers, Q13 |
| 55-60 | Set Q11 or Q12 (written, word limit) or the assignment as homework | Q11, Q12 |

## ConcepTests

**ConcepTest 1 (Session 3).** In Program 2.1, `Sale.GetTotal(ITaxCalculator tax)` uses the calculator passed in, and `Sale` has no field of that type. The UML line from `Sale` to `ITaxCalculator` is:
- A. Association: thinks any use of another class is a lasting link; an association needs a stored reference.
- **B. Dependency (correct):** a dashed arrow; the calculator is used only during one call.
- C. Realization: confuses "uses an interface" with "implements an interface"; only `VatCalculator` realizes it.
- D. Aggregation: treats "the sale needs a calculator" as whole–part.

**ConcepTest 2 (Session 5).** The team asks: "After a refund is paid out, can it still be cancelled?" Which diagram answers this best?
- A. Class diagram: thinks a `status` attribute shows the allowed changes; it shows only that the attribute exists.
- B. Sequence diagram: thinks "events in time" means messages between objects.
- **C. State machine diagram of `Refund` (correct):** the life of one object and which events are allowed in each state.
- D. Use case diagram: mixes up the user's goal with the rules of one object.

**ConcepTest 3 (Session 6).** At Sagarmatha Mart, a customer *may* ask for a gift-wrap during Process Sale; Process Sale is complete without it. Which is right?
- A. Process Sale «include» Gift Wrap: confuses optional with always-performed.
- B. Gift Wrap is a generalization of Process Sale: reads «extend» as Java `extends`.
- **C. Gift Wrap «extend» Process Sale, arrow from Gift Wrap to Process Sale (correct):** optional behavior plugged in at an extension point; the base does not know it.
- D. Process Sale «extend» Gift Wrap: right relationship, wrong direction; draws the arrow from the base.

**ConcepTest 4 (Session 7).** During the Sagarmatha Mart elaboration phase, which work is done?
- A. Only requirements and diagrams: maps elaboration onto a waterfall "design phase".
- B. Only coding, because inception already finished the requirements: thinks inception is the requirements phase.
- **C. Requirements, design, coding and testing, with the core architecture and risky wallet payment built in real code (correct):** every phase has all disciplines; only the mix changes.
- D. Beta testing and cashier training: confuses elaboration with transition.

## In-class activity
**Group case: the bus ticket system (Q13), 30 minutes, groups of 3-4.**

1. (5 min) Each student alone underlines actors, use cases and nouns in the Q13 description.
2. (10 min) The group draws part (a): Passenger, Counter Agent, Payment Gateway; one «include» and one «extend», with arrow directions checked by the "who knows about whom" rule; the agent's generalization.
3. (10 min) Part (b): five classes, one composition, one association with multiplicities, one generalization; each with a one-line justification sentence ("is part of" / "is a kind of").
4. (5 min) Part (c) in three lines: phases, iterations, first use case and why. One group presents; the others check arrow directions only.

**Expected output:** Book Seat and Change Booking «include» Check Seat Availability; Apply Student Discount «extend» Book Seat; Counter Agent is a kind of Passenger; classes such as `Bus`, `Trip`, `Seat`, `Passenger`, `Booking`, `Payment` with `CardPayment`/`WalletPayment` (`Trip` ◆— `Seat`); Book Seat built first in elaboration (core of the business, double-booking risk), the payment gateway in the second elaboration iteration.

## Exit ticket
Use the two questions for the session you taught.
- **Session 1:** (1) Name the three methods merged into UML and their authors. (2) Is UML a process? One sentence.
- **Session 2:** (1) Name the four kinds of thing. (2) Write `{quantity >= 1}`: which extensibility mechanism is it?
- **Session 3:** (1) Draw the end symbols for composition and generalization. (2) `Printer.Print(Sale s)`, no fields: which relationship?
- **Session 5:** (1) Name two structure and two behavior diagrams. (2) Which diagram shows hardware nodes?
- **Session 6:** (1) Which way does the «include» arrow point? (2) Should `LargeCashPayment` be a subclass? Why?
- **Session 7:** (1) Name the four phases and the milestone after elaboration. (2) Why does risky work go first?

## Common sticking points
- **A diamond for every "has".** Ask two questions: "Does the whole create and own it, and does it die with the whole?" (filled) "Does it live on its own and get shared?" (hollow). Neither? Plain association. Only a parameter? Dependency. Say the notes' advice: a plain association is safer than a wrong diamond.
- **The generalization triangle at the child.** Read every arrow as a sentence from its tail: "CashPayment *is a kind of* Payment". The triangle is where the sentence ends.
- **«extend» = inheritance.** Write `class CashPayment extends Payment` (Java) next to Apply Loyalty Discount «extend» Process Sale and cross out the link: same word, different meaning. Compare extend to a plug-in or event handler, include to a function call (the table in 2.4).
- **Include for everything.** If a student's diagram looks like a function-call chart, ask "Is this step shared by two use cases?" If not, it stays inside the base.
- **Activity vs sequence diagram.** Activity: *what steps*, no owner needed. Sequence: *who asks whom*. Hold up Figure 2.10 and Figure 1.7 side by side.
- **UP phases as waterfall.** Show the discipline table: Implementation is "Medium" in elaboration and Test is "Medium" in transition. If elaboration has no code, it is not elaboration.
- **Memorizing dates.** For exams, the anchors are: three methods, Rational 1994-95, OMG adopts UML 1.1 in 1997, UML 2.x, 2.5.1 latest. The rest is context.

## Assignment idea
**Model a canteen ordering app (extends Q10 and Q13).** Students (a) draw a use case diagram with one «include», one «extend» (with extension point and condition) and one actor generalization; (b) draw a class diagram with all six relationships, each with a one-sentence justification and its C# form; (c) apply the 100% and is-a rules to one proposed subclass they reject; (d) plan 1 inception + 5 iterations of 2 weeks in UP phases, stating milestone weeks and the first use case with its risk.

| Criterion | Marks |
|---|---|
| Use case diagram: include/extend/generalization correct, arrows in the right direction | 3 |
| Class diagram: six relationships with correct symbols and multiplicities, justified | 3 |
| Subclass test applied correctly to the rejected subclass | 1 |
| Iteration plan: phases, milestone weeks correct, risk-first ordering justified | 3 |
| **Total** | **10** |
