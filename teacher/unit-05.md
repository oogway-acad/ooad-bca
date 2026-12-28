# Unit 5: Object Oriented Implementation — Teacher Guide

## At a glance
**Hours:** 11 (about three teaching weeks: sessions 1-3, 5-7 and 9-11 are 60-minute theory sessions; sessions 4 and 8 are the weekly tutorials).

**Learning objectives**
1. Compare structured and OO implementation of the same POS and explain why the OO one is easier to change.
2. Write C# class definitions from a design class diagram (attributes, reference attributes, multiplicity, visibility, operations).
3. Write method bodies from interaction diagrams (`EnterItem`, `MakePayment`) and choose a least-coupled-first order.
4. Explain forward, reverse and round-trip engineering, and list what a recovered diagram cannot show.
5. Draw a class diagram and a sequence diagram from given C# code.
6. Use `try`/`catch`/`finally`, custom exceptions and `throw` correctly, and predict output of code that throws.
7. Decide in which layer an exception is caught, translated or passed on, and show exceptions in UML.

**Hardest ideas for this class**
- **Reference attributes come from association lines**, not from the class box: students write `SalesLineItem` without its `description` field.
- **Reading a sequence diagram per receiver**: which messages belong in *which* method body (Figure 5.5).
- **Exception propagation**: that the statements after a failed call are skipped, and that a `catch` which cannot fix the problem is a bug, not "safety".

Students know Java exceptions: name the difference (no checked exceptions in C#) once, early, and move on.

## Session plan

### Session 1 (60 min): 5.1 structured vs OO implementation
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" questions (Creator, `1..*`, solid vs dashed arrow) | Before you start |
| 5-12 | Big picture: show Figure 5.1; say the unit turns Unit 4's diagrams into running C# and back | The big picture, Figure 5.1 |
| 12-25 | Mini-lecture: where implementation fits; how an OO language carries the design. Walk through Program 5.1 (parallel arrays, `-1` error code) | 5.1, Program 5.1 |
| 25-35 | Program 5.2 beside it; draw Figure 5.2 on the board. Ask "Where does the sale's data live in each?" | Program 5.2, Figure 5.2 |
| 35-50 | Think-pair-share on the example "Counting the cost of one change": pairs list every place the 5% member discount touches in each program *before* you show the four steps. Then the comparison table | Example, comparison table |
| 50-57 | Read the two misconceptions aloud; "Check yourself" 5.1 Q2 in pairs | Misconception, 5.1 Check |
| 57-60 | Exit ticket | |

### Session 2 (60 min): 5.2 class diagram to class definitions
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.1 "Check yourself" Q1 and Q3 | 5.1 Check |
| 5-12 | Forward vs reverse engineering, Figure 5.3. Then project Figure 5.4 and name each mark (`-`, `+`, arrowhead, role name) | 5.2 opening, Figures 5.3, 5.4 |
| 12-27 | Table 5.1, then the example "Writing SalesLineItem from its class box": students write each step before you show it; compare with Program 5.3 (NPR 100.00) | Table 5.1, Example, Program 5.3 |
| 27-35 | **ConcepTest 1** (vote, pair discussion, re-vote) | |
| 35-50 | **Interactive page `uml-to-csharp.html`** (projected). Follow the interactive box: pick `Sale → SalesLineItem`, class predicts the field for `1..*`, then switch to `0..1` and `1` (predict field and constructor each time), then **navigable both ways**: which class gains a field? End with "Reset to the design (Figure 5.4)" | Interactive box (5.2) |
| 50-57 | Collections table and the `1..*` lower-bound point; generalization, abstract classes and interfaces in one minute each | Collections; Generalization |
| 57-60 | Exit ticket | |

### Session 3 (60 min): 5.2 interaction diagram to method bodies
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: write the C# field for `Register --> "0..1" Sale : currentSale` (5.2 Check Q1) | 5.2 Check |
| 5-20 | Mini-lecture: the rule "message received = method; messages sent = its statements, in order". Read Figure 5.5 from `Register`'s view, then from `Sale`'s view. Visibility reminder | Interaction diagram to method bodies, Figure 5.5 |
| 20-28 | **ConcepTest 2** | |
| 28-40 | Pairs write `MakeNewSale`, `EndSale`, `MakePayment` from Figure 5.6 and `GetTotal` from Figure 5.7, then compare with Program 5.4 | Figures 5.6, 5.7, Program 5.4 |
| 40-52 | Example "Writing Sale.GetBalance from the design": class does the hand check (418.10 total, NPR 81.90 change) before you show the output. Ask why `payment?.Amount ?? 0m` | Example, Program 5.4 output |
| 52-57 | Read the three 5.2 misconceptions; ask which one they believed | Misconception (5.2) |
| 57-60 | Exit ticket | |

### Session 4 (60 min, tutorial): implementation order, test-first, practice
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.2 Check Q2 (write `Sale.MakePayment`) | 5.2 Check |
| 5-15 | Order of implementation: pairs fill the "Uses / Level" table before you show it, then Figure 5.8 | Order of implementation, Figure 5.8 |
| 15-25 | Test-first: Program 5.5. Students compute the expected values (113.00, 87.00) by hand | Test-first, Program 5.5 |
| 25-35 | Try box "Add Sale.LineCount from the design" in pairs; check with the answer | Try box, Answers |
| 35-50 | Short-answer drill: Q3 and Q4 in 60 words each, then Q8 outline (5 marks); swap and mark with the marking points | Q3, Q4, Q8 |
| 50-57 | 5.2 Check Q3 (why `Register` cannot be tested before `Sale`) as a whole-class question | 5.2 Check |
| 57-60 | Set Q11 as homework (long answer) | Q11 |

### Session 5 (60 min): 5.3 reverse engineering a class diagram
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Q1 and Q2 (forward, reverse, round-trip) | Q1, Q2 |
| 5-12 | Why reverse engineer: the four reasons, with the "second shop" story | Why reverse engineer? |
| 12-22 | Code-to-diagram rules table: say each rule as "Table 5.1 backwards" | Code to class diagram |
| 22-35 | What a tool does: Figure 5.9, Program 5.6 (only its four steps, not every line), then Figure 5.10 | Figure 5.9, Program 5.6, Figure 5.10 |
| 35-43 | **ConcepTest 3** | |
| 43-50 | "What is lost on the way back" table: put Figure 5.10 next to Figure 5.4 and let students spot the differences first | What is lost |
| 50-57 | Example "Recovering a class diagram by hand" (`Refund`): students draw it alone, then compare | Example (Refund) |
| 57-60 | Exit ticket | |

### Session 6 (60 min): 5.3 legacy code and recovering sequence diagrams
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.3 Check Q1 (why `*` and not `1..*`) | 5.3 Check |
| 5-15 | The five-step process for legacy code | A process for understanding legacy code |
| 15-25 | Static vs dynamic analysis; when each is used | Code to sequence diagram |
| 25-40 | Example "Recovering the sequence diagram for Register.EndSale and MakePayment": students draw it from the three code lines, then compare with Figure 5.6 | Example, Figure 5.6 |
| 40-50 | Pairs recover the sequence diagram for `Sale.GetTotal`; compare with Figure 5.11 and find the extra VAT rounding detail | Figure 5.11 |
| 50-57 | 5.3 Check Q2 and Q3 aloud | 5.3 Check |
| 57-60 | Exit ticket | |

### Session 7 (60 min): 5.4 return codes, try/catch/finally, custom exceptions
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.1 Check Q2 again (what if the `-1` check is forgotten?) | 5.1 Check |
| 5-12 | Return codes vs exceptions: the three problems | Return codes versus exceptions |
| 12-25 | Program 5.7: class predicts the three outputs before you show them; the three `catch` rules | try, catch and finally, Program 5.7 |
| 25-35 | Exceptions are objects: Figure 5.12 and the naming conventions | Custom exception classes, Figure 5.12 |
| 35-50 | Program 5.8: trace item 9999 on the board with a drawn call stack. Ask "Is 'Main: item 9999 added' printed?" before showing the output | Program 5.8 |
| 50-57 | Example "Predicting output when nobody catches": predict, then show the real output; stress the [verify] note on `finally` | Example |
| 57-60 | Exit ticket | |

### Session 8 (60 min, tutorial): propagation stepper, re-throwing, practice
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: Q5 (purpose of `finally`) | Q5 |
| 5-22 | **Interactive page `exception-propagation.html`** (projected). Item IDs `1001, 9999, 1003`, Register **no catch**, Main catch on, `finally` on. Class predicts the output, then press **Step** and watch the call stack. Then set Register to **catch and handle** and step again: "Which output line is now false?" (item 9999 added). Finally **catch, log and throw;**: predict the order of the log, `finally` and Main lines | Interactive box (5.4) |
| 22-32 | Try box "Log and re-throw" in pairs; confirm on the page | Try box, Answers |
| 32-42 | `throw` vs `throw ex`: Program 5.9 output, rule CA2200 | throw versus throw ex, Program 5.9 |
| 42-55 | Q6 (60 words) and Q10 (outline); neighbours mark with the marking points | Q6, Q10 |
| 55-60 | 5.4 Check Q1 (no `finally`) as a whole-class question | 5.4 Check |

### Session 9 (60 min): Java vs C#, using, exceptions in a layered design
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: "`throw;` or `throw ex;`? Why?" and one `catch`-order question | 5.4 |
| 5-12 | Checked exceptions: Java vs C#, documenting with `<exception cref>` | Checked exceptions |
| 12-20 | `finally` and `using`: the `ReceiptPrinter` example | Releasing resources |
| 20-35 | Mini-lecture: three layers, three guidelines, Figure 5.13 | Where to catch, Figure 5.13 |
| 35-42 | **ConcepTest 4** | |
| 42-52 | Program 5.10: ask who prints each output line and why `Register` has no `catch`; layer table | Program 5.10 |
| 52-57 | Validate instead of throw: `int.TryParse`, `TryGetValue` | Expected problems |
| 57-60 | Exit ticket | |

### Session 10 (60 min): exceptions in UML; designing the errors for a use case
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.4 Check Q3 (who translates `TimeoutException`) | 5.4 Check |
| 5-15 | Exceptions in UML: Figure 5.14, the `break` frame | Exceptions in UML, Figure 5.14 |
| 15-35 | Example "Designing the errors for Make Payment": give the requirement only; groups do steps 1-4, then compare with the notes. Stress why a cash shortfall is a rule in `Sale`, not an exception | Example |
| 35-45 | 5.4 Check Q2 (`catch (Exception) { }` loses money): discuss | 5.4 Check |
| 45-57 | Long-answer planning: outline Q12 as a class on the board using the Q12 marking points | Q12 |
| 57-60 | Exit ticket | |

### Session 11 (60 min): case study and unit review
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: one question per topic (forward, reverse, exception) | Summary |
| 5-35 | **In-class activity** (below): Handle Returns, Q13 | Q13 |
| 35-45 | Show the Q13 marking points and model answer; groups mark their work | Answers, Q13 |
| 45-55 | Q7 or Q9 (5 marks) written alone, 10 minutes | Q7, Q9 |
| 55-60 | Unit summary and key terms; set the assignment | Summary, Key terms |

## ConcepTests

**ConcepTest 1 (Session 2).** The DCD shows `Sale --> "1..*" SalesLineItem : lineItems`. Which C# code follows it?
- A. `private SalesLineItem lineItems;` in `Sale`: ignores multiplicity; "many" needs a collection.
- **B. `private readonly List<SalesLineItem> lineItems = new();` in `Sale` (correct):** collection for many, role name as field name, private.
- C. `private Sale sale;` in `SalesLineItem`: reads the arrow backwards; the arrowhead shows who holds the reference.
- D. `public List<SalesLineItem> LineItems { get; set; }` in `Sale`: thinks a public property is fine; it breaks encapsulation (anyone can replace or empty the list).

**ConcepTest 2 (Session 3).** In Figure 5.5, in which method does the statement `new SalesLineItem(description, quantity)` belong?
- A. `Register.EnterItem`: thinks the first object in the diagram does all the work.
- **B. `Sale.MakeLineItem` (correct):** `Sale` *sends* `create` during its `MakeLineItem` activation, so the statement is in that method.
- C. The `SalesLineItem` constructor: confuses the receiver of a message with the sender; the constructor is what `create` calls, not where `new` is written.
- D. `ProductCatalog.GetProductDescription`: links "creates line items" with "knows products".

**ConcepTest 3 (Session 5).** A tool reverse-engineers `private readonly List<SalesLineItem> lineItems = new();` in `Sale`. What can it show correctly?
- A. Multiplicity `1..*`: thinks the type records the lower bound; an empty list is still a list.
- B. Composition (filled diamond): thinks code says who owns whom.
- **C. An association `Sale --> "*" SalesLineItem` named `lineItems` (correct).**
- D. Why `Sale` holds the lines (Information Expert): reasons and responsibilities are never in code.

**ConcepTest 4 (Session 9).** In Program 5.10 the wallet server times out. Where should the `TimeoutException` be caught and turned into `PaymentUnavailableException`?
- A. In `Register`: thinks the controller handles everything; this couples the domain to the wallet library.
- **B. In `WalletGatewayAdapter` (correct):** it already depends on the library; translating there keeps higher layers coupled only to domain exceptions.
- C. In the UI only: right place to *show* the message, but then the UI depends on a vendor's exception type.
- D. Nowhere, let it crash: confuses "don't catch what you can't fix" with "never catch".

## In-class activity
**Group design task: Handle Returns (Q13), 30 minutes, groups of 3-4.**

1. (8 min) Part (a): draw the DCD for `ReturnsDesk`, `Refund`, `Sale`, `SalesLineItem` (and `SaleLog`), with multiplicities and role names; write `Refund` in C# from it.
2. (8 min) Part (b): write `ReturnsDesk.ProcessReturn` from the interaction, one statement per message, `create` as `new`.
3. (8 min) Part (c): name two exceptions, say which class throws each and which layer catches each, with one reason.
4. (6 min) Two groups present; the class checks "Does every arrow have a field? Does every catch do something useful?"

**Expected output:** `Refund --> "1" Sale : originalSale`, `Refund --> "1..*" SalesLineItem : returnedLines`; `Refund` with a private list and `GetAmount()` adding 13% VAT; `ProcessReturn` = `FindSale`, `new Refund(sale)`, a loop of `AddLine`; `SaleNotFoundException` and `InvalidReturnException` under `PosException`, thrown in the domain (`SaleLog`, `Refund`) and caught in the UI. The NPR 5,000 approval is a rule, best checked, not thrown.

## Exit ticket
Use the two questions for the session you taught.
- **Session 1:** (1) Where does the sale's data live in Program 5.1, and in Program 5.2? (2) Give one change that is local in the OO version but spread out in the structured one.
- **Session 2:** (1) `SalesLineItem`'s box shows only `quantity`. Why does its class still have a `description` field? (2) Write the field for `Store --> "1" ProductCatalog : catalog`.
- **Session 3:** (1) State the rule that turns an interaction diagram into a method body. (2) Why does `GetBalance` need `?? 0m`?
- **Sessions 5-6:** (1) Name two things lost when a class diagram is recovered from code. (2) Static or dynamic analysis to find which `Authorize()` runs for a wallet payment?
- **Sessions 7, 9, 10:** (1) After `EnterItem` throws for item 9999, is "Main: item 9999 added" printed? Why? (2) In which layer is a technical exception translated, and in which is it shown to the cashier?

## Common sticking points
- **Missing reference attributes.** Have students trace each association line in Figure 5.4 with a finger and say "this line is a field in the class at the tail". Then count: every navigable line = one field.
- **All the code in `Register`.** Cover all lifelines but one in Figure 5.5 with paper; students write only the visible object's method. Then move the paper.
- **"Forward engineering = the tool writes the code."** Ask a code generator (or yourself) to produce Figure 5.4's skeletons on screen: the methods are empty. The logic came from Figures 5.5-5.7.
- **Reverse engineering gives back the design.** Put Figures 5.4 and 5.10 side by side; the differences are the lesson. A photo of a building shows the walls, not why the architect put them there.
- **Exceptions as `if` statements that jump.** Act it out: three students are `Main`, `Register` and `ProductCatalog`; the catalog "throws" a paper ball back down the line, and anyone without a matching `catch` must pass it on and stop speaking (but still say their `finally` line).
- **"Catch everything to be safe."** Use the interactive page's **catch and handle** setting: the program lies ("item 9999 added"). A silent wrong bill is worse than an error message.
- **Java habits.** Students look for `throws` in C# method headers. There is none; the list of exceptions goes in XML comments and the design.

## Assignment idea
**Implement and harden one use case (extends Q11 and Q12).** Students take Program 5.4 and add a card payment: (a) add `CardPayment : Payment` to the DCD and write it in C#; (b) write `Register.MakeCardPayment` from a sequence diagram they draw; (c) add a `CardGatewayAdapter` that translates a simulated `TimeoutException` into `PaymentUnavailableException`, caught in the top-level code with a message for the cashier; (d) reverse-engineer their final classes by hand and write 100 words on what the recovered diagram does not show.

| Criterion | Marks |
|---|---|
| DCD and C# class definitions match (fields, multiplicities, inheritance) | 3 |
| Method bodies follow the drawn sequence diagram, message by message | 2 |
| Exception classes, translation in the adapter, catch in the right layer, `throw;` not `throw ex;` | 3 |
| Reverse-engineering note names real losses (lower bound, ownership, reasons) | 2 |
| **Total** | **10** |
