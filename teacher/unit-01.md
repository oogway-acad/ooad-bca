# Unit 1: Introduction — Teacher Guide

## At a glance
**Hours:** 4 (three 60-minute theory sessions and one 60-minute tutorial, i.e. one teaching week).

**Learning objectives**
1. Define OOA, OOD and OOP and name the main output of each.
2. Explain how OOA → OOD → OOP leads from the Sagarmatha Mart problem to code.
3. Compare object-oriented and structured development.
4. Explain the ten basic concepts of OOAD with examples.
5. Identify objects, classes, abstractions and hierarchies in a short system description.
6. Predict the output of short C# programs (encapsulation, polymorphism, interfaces) and extend them with a new class.
7. Judge whether a small design hides its data well and is sensibly modular.

**Hardest ideas for this class**
- **Identity vs equal state** (Program 1.2): students expect `a == b` to be `True` "because the data is the same".
- **Abstraction vs encapsulation vs interface**: all three blur into "hiding".
- **Is-a vs part-of** (Figure 1.6): `SalesLineItem` made to inherit from `Sale`.

Students know C++/Java syntax: teach *why* and *when*, not syntax. Say once that Larman writes `makeNewSale()`, we write `MakeNewSale()`.

## Session plan

### Session 1 (60 min): 1.1 OOA, OOD and OOP; structured vs OO
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions (class vs object, `private`, a requirement) | Before you start |
| 5-12 | Story hook: tell the Sagarmatha Mart case and the six Process Sale steps. Ask "Who should calculate the total with VAT?" and take three answers without judging them | The big picture, 1.1 opening |
| 12-25 | Mini-lecture: definitions of OOA, OOD, OOP and problem domain, with the output of each activity | 1.1 definitions, Figure 1.2 |
| 25-35 | Walk through the example "From one requirement to code". Students do the hand check (390.00 + 50.70 = 440.70) before you show Program 1.1's output | 1.1, Program 1.1 |
| 35-42 | **ConcepTest 1** (vote, pair discussion, re-vote) | |
| 42-52 | Mini-lecture: structured vs OO. Draw both halves of Figure 1.3 on the board, then the comparison table | Why object-oriented, Figure 1.3 |
| 52-57 | Pairs start the Try box "Add cash payment to the design", OOD step only: which object works out the change? | Try box (1.1) |
| 57-60 | Exit ticket | |

### Session 2 (60 min): object, class, abstraction, encapsulation
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.1 "Check yourself" Q2 (classify the three outputs) and Q3 | 1.1 Check |
| 5-15 | Mini-lecture: object (state, behavior, identity) and class; the class vs object table | 1.2 Object, Class |
| 15-22 | **ConcepTest 2** (identity). Then show Program 1.2 and its output | Program 1.2 |
| 22-30 | Mini-lecture: abstraction with the toothpaste tube, two views | Abstraction, Figure 1.4 |
| 30-40 | Mini-lecture: encapsulation, invariants, Program 1.3. Ask the class to predict the three output lines before you show them | Encapsulation, Program 1.3 |
| 40-55 | **Interactive page `pos-sale-objects.html`** (projected). Follow the interactive box in Encapsulation: `register.MakeNewSale()`, enter 1001 × 4, 1002 × 3, 1003 × 2, `register.EndSale()`. **Stop before each step** and have the class predict the total (NPR 418.10) and the change from NPR 500 cash (NPR 81.90), then press `payment.Authorize()`. Then press "Reset everything", untick **Encapsulation**, repeat up to `EndSale()`, and use the direct-access button to set line 1's quantity to −4. Ask: "What is the total now? Which two rules are broken?" | Encapsulation, interactive box |
| 55-60 | Exit ticket | |

### Session 3 (60 min): modularity, hierarchy, polymorphism, interface/implementation, object interaction
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: "Abstraction or encapsulation?" for three quick cases (StockItem keeps only reorder level; `lineItems` is private; `IsComplete` has a private setter) | 1.2 Misconceptions |
| 5-12 | Mini-lecture: modularity, cohesion and coupling with Figure 1.5 | Modularity |
| 12-22 | Mini-lecture: hierarchy, is-a vs part-of. Read Figure 1.6 aloud: triangle "is a kind of", filled diamond "is made of", plain arrow "refers to" | Hierarchy, Figure 1.6 |
| 22-28 | **ConcepTest 3** (is-a vs part-of) | |
| 28-38 | Polymorphism: Program 1.4. Ask "Which `Authorize()` runs?" before showing output. Contrast with the `if`/`else` chain | Polymorphism, Program 1.4 |
| 38-45 | Interface vs implementation: Program 1.5 (339.00 vs 300.00). **ConcepTest 4** | Interface and implementation |
| 45-55 | Object interaction: trace Figure 1.7 on the board, then the example "Tracing Process Sale through the objects" with Program 1.6. Students name the message at each step | Object interaction, Figure 1.7, Program 1.6 |
| 55-60 | Exit ticket | |

### Session 4 (60 min, tutorial): practice and exam technique
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.2 "Check yourself" Q2 and Q4 | 1.2 Check |
| 5-15 | Pairs finish both Try boxes: `CashPayment` (change NPR 59.30) and `GiftVoucherPayment`. Two pairs write their answers on the board | Try boxes, Answers |
| 15-25 | Short-answer drill: Q7 (prints True, True, 50, 50) and Q6, each written in 60 words, then swapped and marked by a neighbour | Q6, Q7 |
| 25-50 | **In-class activity** (below): the canteen case, Q14 | Q14 |
| 50-57 | Show the Q14 marking points and model answer; groups mark their own work | Answers, Q14 |
| 57-60 | Set Q12 (Evaluate) or the assignment as homework | Q12 |

## ConcepTests

**ConcepTest 1 (Session 1).** A diagram shows that `Register` sends `MakeLineItem(desc, 4)` to `Sale`. It is an output of:
- A. OOA: misconception that any picture of POS objects is analysis; analysis describes real-world concepts, not messages between software objects.
- **B. OOD (correct):** it decides how software objects collaborate.
- C. OOP: misconception that a method name with brackets means code.
- D. Requirements: confuses "what the system must do" with "how objects do it".

**ConcepTest 2 (Session 2).** Uses `ProductDescription` from Program 1.1:
```csharp
var d = new ProductDescription(1003, "Biscuits", 45m);
var e = d;
e = new ProductDescription(1003, "Biscuits", 45m);
e.Price = 50m;
Console.WriteLine(d.Price);
```
What is printed?
- A. 50: thinks `e` still refers to `d`'s object; misses that line 3 makes `e` refer to a new object.
- **B. 45 (correct):** after line 3, `d` and `e` are different objects (identity), so changing `e` leaves `d` unchanged.
- C. Compile error: thinks a variable cannot be assigned twice.
- D. False: mixes up printing a price with comparing objects (`d == e`).

**ConcepTest 3 (Session 3).** Which statement describes a "part-of" hierarchy in the POS?
- A. `CashPayment` and `Payment`: confuses kind-of with part-of.
- **B. `SalesLineItem` and `Sale` (correct):** a sale is made of its line items (composition, filled diamond).
- C. `SalesLineItem` and `ProductDescription`: the plain arrow is an association; a line item only *refers to* a product.
- D. `Register` and `Store`'s address: chooses an attribute, not a hierarchy of abstractions.

**ConcepTest 4 (Session 3).** In Program 1.5 the government changes VAT to 15%. Which code must change?
- A. `Sale.GetTotal()`: thinks the user of the interface holds the rule.
- B. `ITaxCalculator`: confuses the interface (what) with the implementation (how).
- **C. Only `VatCalculator` (correct):** the implementation changes; `Sale` depends only on the interface.
- D. Every class in the program: the structured-thinking "ripple" that OO is designed to avoid.

## In-class activity
**Group design task: the college canteen (Q14), 25 minutes, groups of 3-4.**

1. (5 min) Each student alone underlines the nouns in the Q14 description and writes candidate classes.
2. (10 min) The group agrees on five classes, one line of responsibility each ("knows ... / does ..."), and draws one is-a and one part-of hierarchy with the Figure 1.6 symbols.
3. (5 min) The group writes the `Payment` / `CashPayment` / `WalletPayment` C# sketch and says, in one sentence, where encapsulation protects the order.
4. (5 min) Two groups present. The rest of the class checks: "Is every part-of really part-of, or just a reference?"

**Expected output:** classes like `MenuItem`, `Menu`, `OrderLine`, `Order`, `Payment`, `Counter`; `CashPayment`/`WalletPayment` is-a `Payment`; `OrderLine` part-of `Order`; a private list of lines in `Order` with `AddLine`; an abstract `Authorize()` overridden in each payment class.

## Exit ticket
Use the two questions for the session you taught.
- **Session 1:** (1) Name the main output of OOA and of OOD. (2) Give one reason an OO POS is easier to change than a structured one.
- **Session 2:** (1) Two objects have identical data. Are they the same object? What property decides? (2) Name the two rules (invariants) that `Sale` guards in Program 1.3.
- **Session 3:** (1) Sagarmatha Mart adds a QR payment. Which line(s) of Program 1.4 change? (2) Write one is-a and one part-of pair from the POS.

## Common sticking points
- **"OOAD = drawing UML."** Ask them to do the Session 1 example on paper with no diagrams at all. They can still decide that `Sale` computes the total. The decision is the OOAD; the diagram only records it.
- **Encapsulation = getters and setters.** Show a `Sale` with a public `List<SalesLineItem> Items { get; set; }`. Ask "Can I set quantity −4 now?" Yes, so nothing is protected. Then point to the encapsulation toggle on the interactive page as the same idea in action.
- **`==` and identity.** C# `==` on classes compares references by default, like Java. Use the analogy of two identical Wai Wai packets on a shelf: the same contents, but two packets. Writing your name on one does not mark the other.
- **Inheritance used for "belongs to".** Use the sentence test from the Q11 answer: "X is a kind of Y" → generalization; "X is a part of Y" → aggregation/composition. "A line item is a kind of sale" sounds wrong, so it is not inheritance.
- **Abstraction vs interface.** Abstraction is a *thinking* step (what matters for this purpose); a C# `interface` is one *language tool* that records such a choice. That is why "Check yourself" 1.2 Q3 answers "both".
- **Lost in long programs.** Programs 1.2, 1.3, 1.5 and 1.6 reuse Program 1.1's classes; keep it visible on a side board.

## Assignment idea
**Redesign a bad class (extends Q12).** Give students the teammate's `Sale` from Q12. They (a) list each problem and name the concept it breaks (encapsulation, cohesion/modularity); (b) write the improved `Sale`, `ReceiptPrinter` and a `CardPayment : Payment` in C#; (c) write 150 words on what now changes, and what does not, when Sagarmatha Mart adds Khalti wallet payment.

| Criterion | Marks |
|---|---|
| Problems found and correctly named by concept | 3 |
| `Sale` keeps its list private, checks quantity, computes total (no public total field) | 3 |
| Printing and bank logic moved to cohesive classes; payment uses polymorphism | 2 |
| Explanation of the Khalti change is correct and uses unit terms | 2 |
| **Total** | **10** |
