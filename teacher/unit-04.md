# Unit 4: Object Oriented Design — Teacher Guide

## At a glance
**Hours:** 12 (three teaching weeks: sessions 1-3, 5-7 and 9-11 are 60-minute theory sessions; sessions 4, 8 and 12 are the weekly tutorials). Move the tutorials if your timetable differs.

**Learning objectives**
1. Explain what OOD adds to analysis; tell knowing from doing responsibilities.
2. Apply Creator, Information Expert, Low Coupling, Controller and High Cohesion to the POS, and justify each choice.
3. Use Adapter, Factory, Singleton and Observer, and write each in C#.
4. Identify attribute, parameter, local and global visibility in a design and in code.
5. Build CRC cards for a use case and test them by role-play.
6. Draw state diagrams with events, guards and actions, and turn them into code.
7. Draw and compare sequence and communication diagrams for one system operation.
8. Draw component and deployment diagrams, and judge which diagram answers a question.

**Hardest ideas for this class**
- **Patterns are reasons, not answers to memorise.** Students recite "Sale creates SalesLineItem" but cannot say *why*, or pick between Creator and Low Coupling in `MakePayment` (Figure 4.7).
- **Larman's Factory vs GoF Factory Method**: two different patterns with one word in common.
- **Visibility ≠ `public`/`private`.** Students hear "visibility" and think access modifiers.
- **Guard vs event**, and "rejected" vs "self-transition" in the Sale state machine.

Topic 4.2 is half the unit (five theory sessions). Say once that Larman writes `makeNewSale()`, we write `MakeNewSale()`; in diagrams we keep `GetTotal()`, in C# it is the `Total` property.

## Session plan

### Session 1 (60 min): 4.1 What design adds
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions | Before you start |
| 5-20 | Mini-lecture: OOD as assigning responsibilities; knowing vs doing; analysis artifacts feed design | 4.1, Figures 4.1-4.3 |
| 20-28 | Layers: why the UI must not compute the total | Figure 4.4 |
| 28-40 | Example "Listing the responsibilities of EnterItem": the class lists the seven jobs before you reveal them. Leave them on a side board for Session 3 | 4.1 example |
| 40-50 | OOA vs OOD table; the two misconceptions ("design = class diagram") | 4.1 |
| 50-57 | Think-pair-share: 4.1 check Q1 and Q3 | 4.1 check |
| 57-60 | Exit ticket | |

### Session 2 (60 min): Creator, Information Expert
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.1 check Q2 and "name one knowing, one doing job of `Sale`" | 4.1 check |
| 5-10 | What a pattern is: problem, solution, contraindications; the nine GRASP names (five in the syllabus) | 4.2 opening |
| 10-25 | Creator: the four rules; who creates `SalesLineItem`, `Sale`, `Payment` | Creator, Figure 4.5 |
| 25-35 | Information Expert: three experts compute the total | Information Expert, Figure 4.6 |
| 35-45 | **ConcepTest 1** (line subtotal) | |
| 45-55 | Pairs: assign three of the seven EnterItem jobs from Session 1 using Creator/Expert only | 4.1 example |
| 55-60 | Exit ticket | |

### Session 3 (60 min): Low Coupling, Controller, High Cohesion; Program 4.1
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the four Creator rules; who is the expert for the grand total? | Creator, Expert |
| 5-17 | Low Coupling: draw both designs of Figure 4.7; class counts the classes coupled to `Payment` in each | Low Coupling, Figure 4.7 |
| 17-27 | Controller: facade vs use-case controller; bloated controller | Controller, Figure 4.8 |
| 27-35 | High Cohesion: the degree table; the three misconceptions | High Cohesion |
| 35-45 | Program 4.1: read the pattern comments; class predicts the total and change before you show the output (NPR 819.25, NPR 180.75). Then the example "Giving the seven jobs of EnterItem an owner" | Program 4.1, 4.2 example |
| 45-57 | **Interactive page `grasp-chooser.html`** (projected). Do the first four questions as a class; before each choice students vote by hand. For "Who creates the Payment in MakePayment?", count coupled classes first, as the interactive box says | interactive box after Program 4.1 |
| 57-60 | Exit ticket | |

### Session 4 (60 min, tutorial): GRASP practice
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Q1 and Q2 (short answers) | Q1, Q2 |
| 5-20 | Students finish `grasp-chooser.html` on phones or lab PCs (the remaining questions), aiming for 7/8 at first try; then the Try box "Who knows the number of items?" (answer: 6) | Try box, Answers |
| 20-40 | Q10 in pairs (the bad `Register`): name the patterns broken and redesign. Two pairs present | Q10 |
| 40-55 | Q7 or Q8 written in 250 words; swap and mark with the marking points | Q7, Q8, Answers |
| 55-60 | 4.2 check Q1 aloud | 4.2 check |

### Session 5 (60 min): Adapter, Factory, Singleton
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: "Which pattern?" for three cases (who receives `EndSale`; who knows the subtotal; Design 2 of Figure 4.7) | 4.2 |
| 5-10 | GoF vs GRASP; order Adapter → Factory → Singleton | GoF design patterns |
| 10-25 | Adapter: Figure 4.9, Program 4.2. Ask why `SajiloVatAdapter` needs `Math.Round` before showing the output | Adapter, Program 4.2 |
| 25-35 | Factory: who decides which adapter to create? `ServicesFactory` | Factory |
| 35-52 | Singleton: Program 4.3. Class predicts the four output lines; show error CS0122 by removing the `//`. Contraindications | Singleton, Program 4.3 |
| 52-57 | 4.2 check Q2 (two wallet companies) in pairs | 4.2 check |
| 57-60 | Exit ticket | |

### Session 6 (60 min): Factory Method; Observer
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: three parts of a Singleton; what does `??=` do in Program 4.3? | Singleton |
| 5-15 | Factory Method: Program 4.4 and the comparison table | Factory versus GoF Factory Method |
| 15-22 | **ConcepTest 2** (what decides the payment class) | |
| 22-35 | Observer: the coupling problem, Figures 4.10-4.11, Program 4.5. Trace the totals 152.55, 491.55, 819.25 | Observer, Program 4.5 |
| 35-50 | **Interactive page `observer-sale-total.html`** (projected). Follow the interactive box: subscribe screen and pole, add 3 biscuits and 2 toothpastes; **stop before each step** and ask what each display shows. Then unsubscribe the pole, subscribe the loyalty panel, add 1 cooking oil: predict all three displays first. Finish with "Replay Program 4.5" | Observer interactive box |
| 50-57 | The four GoF patterns side by side; the three misconceptions; 4.2 check Q3 | side-by-side table |
| 57-60 | Exit ticket | |

### Session 7 (60 min): 4.3 Visibility; 4.4 CRC cards
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the publisher, the subscriber interface and one subscriber in Program 4.5 | Observer |
| 5-20 | Visibility as "having the phone number"; the four kinds; Figure 4.12; Program 4.6 | 4.3, Figure 4.12, Program 4.6 |
| 20-27 | **ConcepTest 3** (local visibility) | |
| 27-35 | Example "Checking visibility for MakePayment in Program 4.1" on the board | 4.3 example |
| 35-50 | CRC: card layout, running a session, Figure 4.13; the example with Asha, Bikash, Chandani and Dipesh read as a short play by four students | 4.4, Figure 4.13, 4.4 example |
| 50-57 | CRC vs interaction diagrams table; 4.4 check Q1 | 4.4 |
| 57-60 | Exit ticket | |

### Session 8 (60 min, tutorial): CRC role-play; visibility and GoF practice
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.3 check Q1 and Q3 | 4.3 check |
| 5-35 | **In-class activity** (below): CRC role-play for Handle Returns | Try box "CRC cards for Handle Returns" |
| 35-45 | Try box "Visibility in the Observer program", in pairs | Try box (4.3), Answers |
| 45-57 | Try box "A third tax product": write `TaxSathiAdapter` and its output line; then Q6 | Try box (Adapter), Q6 |
| 57-60 | Set Q9 as homework | Q9 |

### Session 9 (60 min): 4.5 State diagrams and the Sale machine
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the four Process Sale system operations in order (Unit 3) | Before you start Q2 |
| 5-17 | Notation table; state-dependent vs state-independent objects | 4.5 Notation, Which objects |
| 17-27 | Figure 4.14 and its state-transition table; event, guard, action (Q5) | Figure 4.14 |
| 27-35 | **ConcepTest 4** (payment too small) | |
| 35-45 | From diagram to code: Program 4.7. Class predicts each "rejected" line before you show the output | Program 4.7 |
| 45-57 | **Interactive page `sale-state-machine.html`** (projected). Use the sequence in the interactive box: predict the final state and the number of rejected events from Figure 4.14 first, then press "Run sequence". Then reset, `MakeNewSale()`, `EndSale()` with no items: which part of the label stops it? | interactive box after Program 4.7 |
| 57-60 | Exit ticket | |

### Session 10 (60 min): 4.5 composite states; 4.6 sequence diagrams
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.5 check Q1 and Q2 | 4.5 check |
| 5-15 | Composite states: Figure 4.15; why one `SupervisorLock` arrow is enough | Composite states |
| 15-25 | CardPayment example and Figure 4.16: steps 1-3 (states, events, start and ends), then read the figure as printed. State vs activity diagram table | 4.5 example, Figure 4.16 |
| 25-35 | Pairs start the Try box "State diagram for a return" (hint: two `RequestRefund` arrows) | Try box (4.5) |
| 35-45 | Sequence diagram notation; Figure 4.17 with its `alt` and `loop` frames. Students name the frame for "if loyalty card, add points" (4.6 check Q2) | 4.6, Figure 4.17 |
| 45-55 | Combined fragments: the operator table (`ref` is an interaction use, not an operator), then Figure 4.17a. Ask "which messages are skipped if the card is declined?" (4.6 check Q4), then check Q5 (`loop(1, 3)`) | Combined fragments, Figure 4.17a |
| 55-60 | Exit ticket | |

### Session 11 (60 min): 4.6 communication diagrams; 4.7 component and deployment
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: SSD vs design sequence diagram (misconception in 4.6) | 4.6 |
| 5-15 | Example "Reading code into fragments" (opt, alt vs break, loop) and Figure 4.17b (`ref`). Set Q11 (EndSale with break, opt, loop) as homework | Combined fragments, Figure 4.17b, Q11 |
| 15-22 | Communication notation, decimal numbering; Figure 4.18; example turning Figure 4.6 into Figure 4.19 | 4.6, Figures 4.18-4.19 |
| 22-30 | Try box "Communication diagram for EnterItem" in pairs; check against the answer (message 2.1) | Try box (4.6) |
| 30-32 | Sequence vs communication table | 4.6 |
| 32-40 | Component diagrams: lollipop, socket, assembly connector; Figure 4.20 | Component diagrams |
| 40-55 | Deployment diagrams: nodes, artifacts, paths; Figure 4.21; example "Drawing the deployment diagram for a new branch". Ask its step 5 question before revealing | Deployment diagrams, Figure 4.21 |
| 55-60 | Exit ticket: 4.7 check Q1 and Q3 | 4.7 check |

### Session 12 (60 min, tutorial): case study and unit review
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: one question per topic, 4.1-4.7 (from the key-idea boxes) | Summary |
| 5-35 | Q13 (library case) in groups of 3: each group does (a) and (b), then one of (c)/(d). Groups mark themselves with the marking points in the Answers | Q13 |
| 35-50 | Q14 outline only: list components, nodes and paths; compare with the marking points | Q14 |
| 50-57 | Exam technique for Q12: which two diagrams, what each must show | Q12 |
| 57-60 | Set the assignment | |

## ConcepTests

**ConcepTest 1 (Session 2).** Who should know the subtotal of one line (3 biscuits × NPR 45)?
- A. `Sale`: "the big object does the sums"; it knows the lines but not their quantity and price directly.
- **B. `SalesLineItem` (correct):** it knows its quantity and its description (Expert).
- C. `ProductDescription`: knows the price but not the quantity of this line.
- D. `Register`: thinks the controller does the work (bloated controller).

**ConcepTest 2 (Session 6).** In Program 4.4, what decides that `CashCheckout` creates a `CashPayment`?
- A. A setting read by `ServicesFactory`: confuses GoF Factory Method with Larman's Factory.
- **B. `CashCheckout` overrides `CreatePayment` (correct):** the subclass decides, by inheritance.
- C. `ServicesFactory.Instance`: confuses Singleton with creation choice.
- D. A `switch` inside `Payment`'s constructor: thinks the created object chooses its own class.

**ConcepTest 3 (Session 7).** In `Register.EnterItem`, `desc = catalog.GetProductDescription(itemID)`. What visibility does `Register` have to `desc`?
- A. Attribute: confuses the field `catalog` with the object it returns.
- B. Parameter: confuses it with `Sale.MakeLineItem(desc, quantity)`, where `Sale` does get parameter visibility.
- **C. Local (correct):** a local variable holding a return value, gone when the method ends.
- D. Global: thinks a `public` class is globally visible; mixes visibility with access modifiers.

**ConcepTest 4 (Session 9).** A sale is in *AwaitingPayment* with total NPR 152.55. `MakePayment(100)` arrives. Using Figure 4.14, what happens?
- A. It moves to *Paid*: reads the event and ignores the guard.
- **B. It stays in *AwaitingPayment* (correct):** the guard `[amount >= total]` is false, so the transition does not fire.
- C. It moves to *Cancelled*: thinks a failed payment cancels the sale.
- D. It goes back to *EnteringItems*: invents an arrow that is not in the diagram.

## In-class activity
**CRC role-play: Handle Returns (Session 8), 30 minutes, groups of 4, index cards or torn A4 quarters.**

1. (5 min) Each group writes cards for Register, Sale, ProductCatalog, ProductDescription, plus the two new classes from the Try box: ReturnLineItem and Refund.
2. (12 min) Role-play the scenario: a customer returns 2 damaged toothpastes with the receipt. Hand the request card to card, lifting the active card. Whenever no card can do a job, use GRASP to choose one or add a card.
3. (5 min) Re-run with a refund above NPR 5,000: what now needs a Supervisor, and which card notices it?
4. (8 min) Two groups show their ReturnLineItem and Refund cards; the class asks "Who created the ReturnLineItem, and by which Creator rule?"

**Expected output:** cards like those in the Try box answer (ReturnLineItem knows product, quantity, reason, refund amount; Refund knows amount and sale, pays cash only). Many groups invent a `ReturnRequest` that contains the return lines and so creates them (Creator rule 1); accept `Sale` as the fallback creator. Register stays a coordinator.

## Exit ticket
Two short questions for the session you taught (tutorials have none).
- **S1:** (1) Knowing or doing: `Register` coordinates `EndSale`? (2) Why should the UI not compute the total?
- **S2:** (1) Name two Creator rules. (2) Who is the expert for the grand total, and why?
- **S3:** (1) Why is Design 2 of Figure 4.7 better? (2) Name the two kinds of controller.
- **S5:** (1) Name target, adapter and adaptee in Program 4.2. (2) Why is the `ServicesFactory` constructor private?
- **S6:** (1) One difference between Factory and Factory Method. (2) Why does `Sale` not change when a loyalty panel is added?
- **S7:** (1) Name the four kinds of visibility. (2) What are the two columns of a CRC card?
- **S9:** (1) Event, guard, action in `EndSale [items > 0]`. (2) Why does `ProductDescription` need no state diagram?
- **S10:** (1) What does a composite state save? (2) Draw the `alt` frame for "item found / not found".
- **S11:** see the table above.

## Common sticking points
- **Reciting instead of reasoning.** Insist on the exam sentence "X gets job J by pattern P, because …". Marks in Q7 and Q12 go to the "because".
- **Creator vs Low Coupling.** In Figure 4.7 both designs pass Creator; Low Coupling is the tie-breaker. Count the arrows to `Payment` on the board: two vs one.
- **Patterns everywhere.** After Session 6, ask: "Would you write an adapter for the shop's own `Sale` class?" No variation, no adapter.
- **Factory names.** Write on the board for the whole unit: "Factory = another object decides. Factory Method = a subclass decides."
- **Visibility = public/private.** Use the phone-number analogy: a `public` number you never saved is no use.
- **States named as actions** ("Calculate total"). Ask "Can the sale *be* in it for a while?" If not, it is an action.
- **Order in communication diagrams.** Students number by position. Cover the layout with a sheet of paper; only the numbers must still tell the order.
- **Component vs artifact vs node.** One line: component = logical part, artifact = file, node = machine or runtime. `TaxAdapters.dll` manifests `TaxAdapters` and runs in the .NET runtime on a counter PC.

## Assignment idea
**Design the "Apply Discount Coupon" feature.** Sagarmatha Mart lets a cashier scan a coupon (10% off, maximum NPR 500) before `EndSale`. Students (a) assign the new responsibilities with GRASP, with one reason each; (b) draw the sequence diagram for `ApplyCoupon(code)`; (c) say whether an outside coupon service would need an Adapter and Factory, and sketch the C#; (d) update Figure 4.14 to show when a coupon is allowed.

| Criterion | Marks |
|---|---|
| Responsibilities assigned with correct pattern and reason | 3 |
| Sequence diagram is correct notation and matches the assignment | 3 |
| Adapter/Factory decision justified; C# sketch compiles in principle | 2 |
| State diagram change is consistent (event, guard, state) | 2 |
| **Total** | **10** |
