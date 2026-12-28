# Unit 3: Object Oriented Analysis — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 3.1 What a model is | 60 min | Easy | "a model is just a diagram" | Q8: types and importance of models |
| 3.2a Finding conceptual classes | 75 min | Medium | every noun becomes a class | Q9: noun phrases for a library |
| 3.2b Description classes | 25 min | Medium | price kept in every `Item` | Cinema film and its shows |
| 3.3a Associations and multiplicity | 80 min | Hard | multiplicity over the whole lifetime | Futsal booking domain model |
| 3.3b Attributes, generalization, composition | 60 min | Hard | foreign keys and methods in the model | Q10: Payment generalization |
| 3.4 Activity diagrams | 85 min | Medium | fork vs decision; loops into an action | Q14: college admission |
| 3.5 System sequence diagrams | 95 min | Hard | objects inside the black box | Q11: ATM Withdraw Cash SSD |
| 3.6a Realization: sequence diagrams and use cases | 60 min | Hard | why the first message is the same | Q12: trace one system event |
| 3.6b Realization: class diagram and use cases | 60 min | Medium | "DCD = domain model plus methods" | Q15: realization in full |

**Needs from before:** Unit 1 (abstraction, OOA vs OOD); Unit 2 (use cases, class notation, multiplicity, generalization, UP phases); keys and ER diagrams from DBMS. **Sets up:** Unit 4 (GRASP turns system operations into designs; the Controller pattern justifies `Register`), Unit 5 (DCD to C#).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.1 What a model is

*60 min · Session 1 · Easy*

::: keyidea
A model is a purposeful simplification of reality. You build several small models, each showing one aspect, because **no single model is sufficient**.
:::

**Open with.** A family in Bhaktapur builds a four-story house: floor plan, front view, wiring plan, plumbing plan, all before any cement. A map of Kathmandu leaves out house colors but finds Asan Tole. A model is abstraction written down.

**Board example.** Figure 3.2, three independent groupings: by aspect (structural, behavioral, functional), by level (conceptual, design, implementation), by form (physical, graphical, textual, mathematical). Then "Choosing models for Sagarmatha Mart": students name the model for each question before you reveal it (concepts → domain model; process with people → activity diagram; events crossing the boundary → SSD).

**Ask the class.**

1. "A diagram showing that a sale contains line items: structural, behavioral or functional?" → **structural**. "Behavioral" means they read "contains" as an action.
2. "The list 'Process Sale, Handle Returns, Manage Inventory'?" → **functional (use case model)**.
3. "A pharmacy owner wants one big diagram with everything. Refuse?" → **Yes: no single model is sufficient**, and a model showing everything is as hard as the real system.

::: misconception
"A good model shows everything." The opposite: a good model leaves out everything that does not help answer its question. And a use case written as text is a model too; purpose and simplification make a model, not boxes.
:::

**Check before moving on.** "Which model would you draw to show who does what in the checkout process, and why?" (activity diagram with partitions: a process with several people)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** Practice Q8. *Rubric: definition (1), types by aspect with examples (1.5), by level or form (1), importance (1.5).*
- **Stretch:** Explain why a domain model is "structural, conceptual and graphical" at once, one sentence per word.

**Use.** Notes 3.1, Figure 3.2, model types table, principles of modeling table · Exam: Q1, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2a Finding conceptual classes

*75 min · Sessions 2 and 4 · Medium*

::: keyidea
A domain model is a **visual dictionary** of real-world concepts: class boxes with no operations and no software classes. Find concepts with existing models, the category list and noun phrases, together.
:::

**Open with.** A new cashier must learn "sale", "item", "line item" on day one. The team must learn exactly the same words, or the software uses them wrongly. Low representational gap: `Sale` in the shop becomes `Sale` in the code (Figure 3.3).

**Board example.** The Process Sale main success scenario with noun phrases in bold; decide class, attribute, synonym or out of scope. Price → attribute; POS checkout → Register (synonym); receipt → left out in iteration 1. The category list adds Store and ProductCatalog, which the text never names (Figure 3.5, ten classes).

**Ask the class.**

1. ConcepTest 1: "Which becomes an attribute: Store, price, payment, POS checkout?" → **price**. "Store" thinks a store is just a name; "payment" thinks it is only an amount.
2. "Why do noun phrases miss Store?" → **it is never named in the text; the category list (place of transaction) catches it**.
3. "Symbol, intension, extension of Sale?" → **the word "Sale"; its definition; all real sales, such as sale 1043**.

::: misconception
"Every noun is a class." Ask Larman's test aloud: "Do you think of it as a number or text in the real world?" Price, yes: attribute. Store, no: it has staff and registers, so a class, never `store : Text`.
:::

**In-class activity (20 min, projected interactive).** Cover the decision table. Read Process Sale aloud. For *item identifier*, *price* and *receipt* the class votes (class, attribute, out of scope) before you mark and press **Check**. Ask "What reason does the page give?"

**Check before moving on.** "A student adds `ReceiptPrinterDriver` with `PrintReceipt()`. Two errors?" (software class; an operation)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** Practice Q9. *Rubric: three strategies (1.5), noun-phrase weakness (1), candidate list (1), classification incl. description class (1.5).*
- **Stretch:** Try box "Conceptual classes for Handle Returns", steps 3–4.

**Use.** Notes 3.2, Figures 3.3 and 3.5, category list, noun-phrase table · Interactive: Noun-phrase finder: conceptual classes · Exam: Q2, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2b Description classes

*25 min · Session 3 · Medium*

::: keyidea
A **description class** holds information about a *kind* of thing (`ProductDescription`), separate from each physical thing (`Item`), so the information survives when no instances exist.
:::

**Open with.** "The last tin of cooking oil is sold. Tomorrow the delivery arrives and the cashier scans 1004. What does the system know about it?" If the price lived only in each `Item`: nothing.

**Board example.** Figure 3.4. Top: every item carries description, price, itemID: redundant, and a price change touches hundreds of objects. Bottom: one `ProductDescription` *Describes* many `Item`s; the empty shelf keeps the description. Larman's three reasons: information needed even when no instances exist; deleting instances would lose it; less redundancy.

**Ask the class.**

1. "Cinema shows 'Kabaddi' many times a week. Which is the description class?" → **the film** (description), with many shows. Choosing "show" means they picked the instance.
2. "Price change for oil: how many objects change with a description class?" → **one**. "Hundreds" means they still store price per item.
3. "Bus company: which class describes 'Pokhara–Kathmandu, 7 hours, NPR 1200'?" → **`RouteDescription`**; each day's run is a `BusTrip`.

::: misconception
"A description class is just a duplicate of Item." They answer different questions: `Item` is one tin on the shelf; `ProductDescription` is "what this kind of product is and costs". Ask: "Must this survive when the shelf is empty?"
:::

**Check before moving on.** "Name a description class in a college." (`CourseDescription`, with many `CourseOffering`s)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** Pairs: the cinema film and its shows. Name the description class and what goes wrong without it. *Rubric: right class (1), redundancy (1), information lost (1).*
- **Stretch:** Find a description class in your own major project and justify it with Larman's three reasons.

**Use.** Notes 3.2 Description classes, Figure 3.4 · Exam: Q3, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.3a Associations and multiplicity

*80 min · Sessions 3–4 · Hard*

::: keyidea
Add only **need-to-know** associations: links the business must remember. Name them as verb phrases. Multiplicity counts instances **at a particular moment**, under a stated business rule. No arrowheads in a domain model.
:::

**Open with.** A motorbike has many owners over 15 years but one blue book owner today. Which number goes on the diagram?

**Board example.** Figure 3.7. Each pair reads two associations aloud with multiplicities and the reason from the table: Register *Captures* Sale `1`–`*`; Sale *Contains* SalesLineItem `1`–`1..*`; Sale *Paid-by* Payment `1`–`0..1` (a sale in progress is not paid; Larman draws 1–1). If split payments are allowed, it becomes `1..*`.

**Ask the class.**

1. "Draw Sale–Payment. Why `0..1`?" → **at the moment of scanning, no payment exists yet**. "`1`" means whole-lifetime thinking.
2. "Student–IDCard: one card at a time, several over four years?" → **`1`**: at any moment exactly one valid card; lost cards are no longer linked.
3. "The cashier once looked at the catalog. Association?" → **No: nothing to remember**.

::: misconception
"Multiplicity is how many over all time." Ask for the business rule behind every number. The domain model records this shop's rules, not universal truths.
:::

**In-class activity (35 min, groups of 3-4).** Futsal booking: underline noun phrases, sort them (8); find one class the text does not name (5); draw the domain model with named associations and moment multiplicities, no operations or foreign keys (15); one sentence for the hardest multiplicity (7). Look for a `Rate` description class; flag `courtID` on Booking and `CancelBooking()`.

**Check before moving on.** "Register *Captures* Sale: multiplicities?" (`1` register, `*` sales)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Finish the futsal domain model with a business rule for each multiplicity. *Rubric: classes incl. description class (2), named associations (1), justified multiplicities (2), no operations or keys (1).*
- **Stretch:** Practice Q13 parts (a) and (b).

**Use.** Notes 3.3 Finding associations, Association notation, Multiplicity, Figure 3.7 and its table · Exam: Q4, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.3b Attributes, generalization, composition

*60 min · Session 5 · Hard*

::: keyidea
Attributes are simple data values, **never foreign keys**: the association line *is* the link. Generalize only when the **100% and Is-a rules** hold and a motivation applies. Use composition only when the part's life depends on the whole; **if in doubt, leave it out**.
:::

**Open with.** "In the ER diagram the key *is* the link. In the domain model the line *is* the link. Do not draw it twice." Show Figure 3.6: `currentRegisterNumber` wrong; *Works-on* right.

**Board example.** Figure 3.8: abstract Payment with `amount`; CashPayment adds `amountTendered`; CardPayment *Paid-with* Card; WalletPayment *Paid-from* WalletAccount; *Paid-by* drawn once and inherited. Sale–SalesLineItem is composition; Store–Register is plain (registers move when a branch closes).

**Ask the class.**

1. ConcepTest 2: "`Sale` has `registerNumber : Integer`." → **Wrong: remove it; *Captures* already records the link**. "Correct" is the DBMS habit; "replace with `GetRegister()`" thinks domain models have methods.
2. "Should Customer split into `CashCustomer` and `CardCustomer`?" → **No: no extra attributes, associations or different handling**.
3. "Is Payment abstract?" → **Yes: every payment is cash, card or wallet**.

::: misconception
Methods in the domain model. Ask "Who would do this in the real shop?" A real payment does not authorize itself; deciding which object does the work is Unit 4. Show the domain model / DCD / ER table: operations "never", foreign keys "never".
:::

**Check before moving on.** "`SalesLineItem` has `quantity`, `itemID`, `saleNumber`. Which two break a guideline?" (`itemID`, `saleNumber`: use *Records-sale-of* and *Contains*)

**Assign.**

- **Easy:** Practice Q7.
- **Core:** Practice Q10. *Rubric: generalization defined (1), 100% rule (1), Is-a rule (1), applied to Payment with motivations and abstract superclass (2).*
- **Stretch:** Try box "Refine the Handle Returns concepts", steps 3–5.

**Use.** Notes 3.3 Finding attributes, generalization, composition, Figures 3.6 and 3.8, comparison table · Exam: Q7, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4 Activity diagrams

*85 min · Sessions 6 and 8 · Medium*

::: keyidea
An activity diagram shows the flow of actions in a process: **decisions** for alternatives, **forks and joins** for parallel work, **partitions** for who is responsible.
:::

**Open with.** Every night the inventory system lists low stock; manager, supplier and accounts all act; some steps run at once. "How do we show who waits for whom?"

**Board example.** Notation table and tokens. Then build Figure 3.10 (Reorder Stock) live with the seven steps; students call out each next step: four partitions; time event 10 pm; `[none low]`/`[some low]`; `[rejected]` loops back *through a merge*; fork after Deliver goods to Update stock and Pay invoice; join; object node "Purchase order".

**Ask the class.**

1. ConcepTest 3: "Print receipt *and* update stock, both before the customer leaves?" → **fork, then join**. "Fork then merge" thinks a merge waits; only a join waits.
2. "Guards `[amount > 1000]` and `[amount < 1000]`?" → **incomplete: 1000 itself has no path**; use `[amount >= 1000]` and `[amount < 1000]` (or `[else]`).
3. "Online order between customer, warehouse, rider: activity or sequence?" → **activity with partitions** (a business process, who does what).

::: misconception
"A loop can point straight back into an action." Two flows into one action form an implicit join: it waits forever. Act out fork vs decision: for a decision one student walks one way; for a fork two walk at once, and the join waits for both.
:::

**In-class activity (25 min, groups).** Try box "Activity diagram for Handle Returns": merge before the loop, complete guards at NPR 5,000, fork for return slip and stock. Compare with the answer key figure.

**Check before moving on.** "Why must a loop re-enter through a merge node?" (else an implicit join waits for both flows)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q14. *Rubric: partitions (1.5), nodes and verb-phrase actions (1.5), two decisions with complete guards (2), fork and join (2), notation explained (3).*
- **Stretch:** Redraw Figure 3.9 replacing fork/join with decision/merge and explain how the meaning changes.

**Use.** Notes 3.4, Figures 3.9 and 3.10, notation table · Exam: Q5, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.5 System sequence diagrams

*95 min · Sessions 7–8 · Hard*

::: keyidea
An SSD treats the system as **one black box** and lists, for **one scenario**, the system events actors send, in order. Each system event is a **system operation** the design must provide. Name events by **intent**, not device.
:::

**Open with.** Shade a box on the board, label it `:System`. "You cannot see in. You only see what goes in and what comes out."

**Board example.** Build Figure 3.11 from the step table; for each step the class says "event, reply or nothing" first. Four events: `MakeNewSale`, `EnterItem` (in a `loop [more items]`), `EndSale`, `MakePayment`. Then Figure 3.12 (Payment Authorization Service as a second black box) and the instance SSD, Figure 3.13: total 418.10, change 81.90, as in Program 1.6.

**Ask the class.**

1. ConcepTest 4: "The cashier scans a barcode. Which message?" → **`EnterItem(itemID, quantity)`**. `ScanBarcode()` names the device; `ProductCatalog.GetProductDescription` puts objects inside the box.
2. "Why is 'Cashier tells Customer the total' not in the SSD?" → **talk between people; nothing reaches the system**.
3. "Why show the Payment Authorization Service but not `ProductCatalog`?" → **the bank is outside; the catalog is inside the box**.

::: misconception
"The SSD shows `:Sale` and `:ProductCatalog`." That is design. Also, one SSD per scenario: cash and card are two scenarios.
:::

**In-class activity (17 min, projected interactive).** Part A: class votes on each step, then **Check**. Part B: pairs predict the four replies for `1003 x 2, 1005 x 1` with NPR 500 before **Run all** (total 271.20, change 228.80). Then NPR 250: refused, less than 271.20.

**Check before moving on.** "Library: 'The librarian scans the member's card and each book's barcode.' System events?" (`EnterMember(memberID)`, then in a loop `EnterBook(copyID)`; scanning is only the device)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Practice Q11. *Rubric: notation (1), events in order with parameters (1.5), external bank with returns (1), naming by intent (1.5).*
- **Stretch:** Try box "SSD for Handle Returns", steps 3–5.

**Use.** Notes 3.5, Figures 3.11–3.13, step table · Interactive: System sequence diagram builder · Exam: Q6, Q11, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.6a Realization: sequence diagrams and use cases

*60 min · Session 9 · Hard*

::: keyidea
A use-case realization shows **which objects, sending which messages**, carry out a use case. Use case → scenarios → SSD → one design sequence diagram **per system event**, each starting with that same message.
:::

**Open with.** The owner asks: "Where in the software is Process Sale?" "Somewhere in the code" is not an answer. A realization is.

**Board example.** Figure 3.14 (collaboration, dashed ellipse, realization arrow) and the chain in Figure 3.15. Then Figure 3.11 beside Figure 3.16: "Which message is the same? What is new?" `EnterItem` now arrives at `:Register`; everything after it is the inside of the box. Walk through "Realizing the EnterItem system operation" steps 1–4: every word of the contract comes from Figure 3.7.

**Ask the class.**

1. "A design diagram starts with `ApplyDiscount(code)` but no SSD has it. What does that tell you?" → **it does not trace to the use case**: add the step to the use case and SSD, or drop it. "Fine" means they miss traceability.
2. "`EnterItem` to `:System` vs to `:Register`?" → **same event; first the black box, then the software object that receives it**.
3. "How many design sequence diagrams for the Process Sale cash scenario?" → **four, one per system operation**.

::: misconception
"Realization means writing the code." It is a design model (sequence and class diagrams); code comes in Unit 5. Say now that Unit 4's GRASP Controller will justify `Register`.
:::

**Check before moving on.** "List the four system operations of Process Sale." (`MakeNewSale`, `EnterItem`, `EndSale`, `MakePayment`)

**Assign.**

- **Easy:** Draw Figure 3.16 from memory and mark which message came from the SSD.
- **Core:** Practice Q12. *Rubric: realization defined (1), scenarios and SSDs (1), one sequence diagram per event (1.5), traced example (1), traceability (0.5).*
- **Stretch:** Try box "Realize EndSale", step 3.

**Use.** Notes 3.6, Figures 3.14–3.16, scenario table · Exam: Q12, Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.6b Realization: class diagram and use cases

*60 min · Session 10 · Medium*

::: keyidea
The DCD collects what the realization needs: **classes** from participants, **methods** from messages received, **attributes** from the domain model, **navigability** from who sends to whom. Every element traces back to a use case.
:::

**Open with.** Point at Figure 3.17 next to Figure 3.7: "Customer is missing, and there are arrows. Why?"

**Board example.** From Figure 3.16: `MakeLineItem` sent to `:Sale` → method `Sale.MakeLineItem`; Register sends to ProductCatalog → arrow Register → ProductCatalog; `price` from the domain model. Then the domain model vs DCD table and the traceability matrix (Return, Refund only under Handle Returns).

**Ask the class.**

1. "Why does `Sale` have `MakeLineItem` but not `GetProductDescription`?" → **`Sale` receives `MakeLineItem`; `GetProductDescription` is sent to the catalog**. Wrong answers show they give methods to the sender.
2. "Why is Customer in the domain model but not the DCD?" → **no system operation needs it yet**.
3. "Where do the DCD's attributes mostly come from?" → **the domain model**, translated to software types.

::: misconception
"The DCD is the domain model with methods added." It has only the classes the realized use cases need, may add software-only classes, and has navigability arrows.
:::

**Check before moving on.** "A class has no tick in the traceability matrix. What does that mean?" (it is not needed)

**Assign.**

- **Easy:** Try box "Realize EndSale", steps 4–5 (return value 418.10).
- **Core:** Practice Q15. *Rubric: definition with collaboration (1.5), the chain (2), sequence diagrams and use cases (2), class diagram and use cases (2.5), domain model vs DCD (2).*
- **Stretch:** Practice Q13 part (c): SSD with the external wallet system.

**Use.** Notes 3.6 Relationship between class diagram and use cases, Figure 3.17, comparison table, traceability matrix · Exam: Q13, Q15.
