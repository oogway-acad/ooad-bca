# Unit 2: Unified Modeling Language (UML)

## Session 1: What UML is, and its history (2.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** UML is a standard graphical language for visualizing, {{specifying}}, constructing and {{documenting}} the artifacts of a software system. It is maintained by the {{Object Management Group (OMG)}}.

**2.** Complete the four jobs of UML.

| Job | What it means | Sagarmatha Mart example |
|------------------|-----------------------------|-------------------------------------|
| Visualizing | make the structure visible | class diagram on the whiteboard |
| {{Specifying}} | state decisions exactly | a sale has {{1..*}} line items |
| {{Constructing}} | connect models to code | a tool makes C# skeletons |
| {{Documenting}} | record for later readers | a new programmer reads the diagrams |

**3.** UML is a {{language}}, not a method or process. It is not a {{programming}} language, and it does not tell you what a {{good design}} is.

**4.** Complete the three methods merged into UML.

| Method | Author | Main strength |
|------------|-----------------------|----------------------------------|
| Booch | Grady Booch | {{design and construction}} |
| OMT | {{James Rumbaugh}} | analysis, data-heavy systems |
| OOSE | {{Ivar Jacobson}} | requirements, {{use cases}} |

**5.** In 1994 Rumbaugh joined Booch at {{Rational}}. In November {{1997}} the OMG adopted UML {{1.1}} as a standard. The latest version is UML {{2.5.1}}.

**6.** Exit ticket: is UML a process? Answer in one sentence.

::: answer 2
No. UML is a language (symbols and their meaning); a process such as the UP says what to do, in what order, and who does it.
:::

## Session 2: Building blocks and class notation (2.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The three building blocks of UML are {{things}} (the nouns), {{relationships}} (the verbs) and {{diagrams}} (the sentences).

**2.** The four kinds of thing are structural, {{behavioral}}, {{grouping}} and annotational. The only grouping thing is the {{package}}; the only annotational thing is the {{note}}.

**3.** Visibility signs: `+` {{public}}, `-` {{private}}, `#` {{protected}}, `~` package. A static member is {{underlined}}; an abstract class is in {{italics}}.

**4.** Complete the multiplicities.

| Multiplicity | Meaning | Example |
|--------------|---------------|------------------------------------------------|
| `1` | exactly one | each line item belongs to 1 sale |
| {{`0..1`}} | zero or one | a sale has 0 or 1 payment |
| `*` | {{zero or more}} | a promotion groups any number of products |
| {{`1..*`}} | one or more | a completed sale has at least 1 line item |

**5.** Read Figure 2.4: "One `Sale` {{contains}} one or more `SalesLineItem`s, and {{owns}} them." The open arrowhead from `SalesLineItem` to `ProductDescription` shows {{navigability}}.

**6.** The three extensibility mechanisms: a {{stereotype}} is written «like this»; a {{tagged value}} is written `{version = 2.1}`; a {{constraint}} is a rule such as `{quantity >= 1}`.

**7.** Pairs activity: write one stereotype, one tagged value and one constraint for the POS.

::: answer 2
«interface» on `ITaxCalculator`; `{version = 2.1}` on the Payments package; `{quantity >= 1}` on `SalesLineItem`.
:::

## Session 3: The six relationships, in UML and C# (2.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Complete the six class relationships.

| Relationship | Drawn as | POS example | Usual C# |
|---------------|-------------------------|------------------------------|---------------------|
| Association | solid line | Register — ProductCatalog | a {{field}} |
| Aggregation | {{hollow}} diamond at whole | Promotion — ProductDescription | list made elsewhere |
| Composition | {{filled}} diamond at whole | Sale — SalesLineItem | list it {{creates}} |
| Generalization | hollow triangle at {{parent}} | CashPayment → Payment | `: Payment` |
| {{Realization}} | dashed, hollow triangle | VatCalculator ⇢ ITaxCalculator | `: ITaxCalculator` |
| Dependency | {{dashed}}, open arrow | Sale ⇢ ITaxCalculator | a {{parameter}} |

**2.** Hand-check Program 2.1 (4 noodles @ 25, 2 biscuits @ 45, cash NPR 500).

| Step | Working | NPR |
|-----------|-----------------|----------|
| Subtotal | 4 × 25 + 2 × 45 | 190.00 |
| VAT | 13% of 190 | {{24.70}} |
| Total | 190 + 24.70 | {{214.70}} |
| Change | 500 − 214.70 | {{285.30}} |

**3.** `Promotion.Add` receives a product made elsewhere: the parts are {{shared}}. `Sale.MakeLineItem` creates each line itself: the parts are {{owned}}. When unsure, a plain {{association}} is safer than a wrong diamond.

**4.** "A receipt printer prints a sale it is given" is a {{dependency}}; "A store has several registers" (scrapped with the store) is {{composition}}.

**5.** Exit ticket: `Printer.Print(Sale s)` has no fields. Which relationship joins `Printer` to `Sale`, and how is it drawn?

::: answer 2
Dependency: a dashed line with an open arrowhead from `Printer` to `Sale`, because the sale is only a parameter, not a stored reference.
:::

## Session 4: Tutorial: relationships practice (2.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Read the notation. Write the relationship and the C# for each line.

| Line | Relationship | C# or meaning |
|-------------------------------------|-------------------------|-------------------------------------|
| `Customer "1" -- "0..*" LoyaltyCard` | association | a customer holds 0 or more cards |
| `LoyaltyCard "1" *-- "1..*" PointsEntry` | {{composition}} | entries deleted {{with the card}} |
| GoldCard, hollow △ to LoyaltyCard | {{generalization}} | class GoldCard : {{LoyaltyCard}} |
| `LoyaltyCard ..> Sale` | {{dependency}} | `EarnPointsFrom(Sale sale)`, no field |

**2.** Q3: in aggregation the parts are {{shared}} and can exist without the whole (a `Promotion` and its products); in composition the whole {{owns}} its parts and they die with it (a `Sale` and its line items).

**3.** Q4: a stereotype makes a new kind of element from an existing one, written in {{« »}}. Two examples: {{«interface»}}, {{«include»}}.

**4.** Q7: a private `List<SalesLineItem>` that `Sale` creates and never gives out shows {{composition}}, drawn with a {{filled diamond}} at `Sale`, multiplicity `1` to {{`1..*`}}.

**5.** Q1 and Q2: the three amigos are Booch, {{Rumbaugh}} and {{Jacobson}}. The three building blocks are things, {{relationships}} and diagrams.

**6.** Draw your own: one link from your major project, with its one-sentence justification.

::: answer 3
(Example) `Order "1" *-- "1..*" OrderLine`: an order line is part of one order, is created by it and is deleted with it, so composition with a filled diamond at `Order`.
:::

## Session 5: UML diagrams (2.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{diagram}} is one view of the model. {{Structure}} diagrams show what exists; {{behavior}} diagrams show what happens over time.

**2.** `Sale` exists {{once}} in the model but may appear on many diagrams; removing it from one diagram does not {{delete}} it from the model.

**3.** UML 2.5 has {{14}} diagram types: {{7}} structure and 7 behavior. The four {{interaction}} diagrams are sequence, {{communication}}, interaction overview and timing.

**4.** Name the diagram that answers each question.

| The team asks | Diagram |
|----------------------------------------------------------------|----------------------|
| Who uses the system, and for what? | use case |
| Which object asks the catalog for the price? | {{sequence}} |
| Can a sale take more items after `EndSale`? | {{state machine}} of `Sale` |
| Which classes do we need, and how are they linked? | {{class}} |
| App on counter PCs, database on a server: how connected? | {{deployment}} |

**5.** In Figure 2.9 a sale starts in {{EnteringItems}}; `EndSale` moves it to {{AwaitingPayment}}; a payment makes it {{Paid}}. Before payment it can be {{Cancelled}}.

**6.** An activity diagram shows *what* {{steps}}; a sequence diagram shows *who* sends which {{message}} to whom.

**7.** Exit ticket: name two structure and two behavior diagrams. Which diagram shows hardware nodes?

::: answer 2
Structure: e.g. class, object, package, deployment. Behavior: e.g. use case, activity, state machine, sequence. Hardware nodes: the deployment diagram.
:::

## Session 6: Include, extend, generalization, specialization (2.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Complete the table.

| Criterion | «include» | «extend» |
|------------------------|-----------------------|---------------------------------|
| Always performed? | yes, every time | {{no, only when a condition holds}} |
| Arrow direction | {{base → included}} | {{extending → base}} |
| Base knows the other? | {{yes}} | no |
| Base complete alone? | no | {{yes}} |
| Like in code | a function call | a {{plug-in}} or event handler |

**2.** The arrow starts at the use case that {{knows about}} the other. Process Sale «include» {{Look Up Product}}; {{Apply Loyalty Discount}} «extend» Process Sale at the extension point "before payment".

**3.** A Supervisor {{is a kind of}} Cashier: the hollow triangle is drawn at {{Cashier}}.

**4.** Generalization is {{bottom-up}} (common features move up to a new superclass); specialization is {{top-down}} (a new subclass adds or changes features). Both use the same {{hollow triangle}}.

**5.** Program 2.2 (today = the milk's expiry day). Milk NPR 110 prints NPR {{88.00}}; bread (expires in 3 days) prints NPR {{60.00}}.

**6.** A subclass must pass the {{100%}} rule and the {{is-a}} rule, and differ in a way that matters: extra attributes, extra {{associations}}, or different behavior.

**7.** Exit ticket: should `LargeCashPayment` be a subclass of `Payment`? Why?

::: answer 2
No. It passes the 100% and is-a rules, but has no new attributes or associations and is handled like other cash; at most a rule inside `CashPayment`.
:::

## Session 7: Iterative development and the Unified Process (2.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** An {{iteration}} is a short, fixed-length mini-project that ends in tested, working software. {{Iterative}} means repeat and refine; {{incremental}} means each iteration adds a piece. {{Timeboxing}} fixes the end date: work moves, the date does not.

**2.** The UP is use-case driven, {{architecture-centric}}, iterative and incremental, and {{risk-driven}}.

**3.** Complete the phases and milestones.

| Phase | Main goal | Ends with milestone |
|--------------|----------------------------|------------------------------------|
| Inception | vision and feasibility | {{Lifecycle Objectives}} |
| {{Elaboration}} | core architecture, risks | Lifecycle Architecture |
| Construction | {{build the rest}} | {{Initial Operational Capability}} |
| Transition | deploy to users | {{Product Release}} |

**4.** Phases are about {{time}}; disciplines are about {{kinds of work}}. In elaboration, implementation is "Medium": elaboration produces real, tested {{code}}.

**5.** Plan: 1-week inception, 3-week iterations, 2 + 3 + 1 iterations.

| Milestone | Working | Week |
|----------------------------------|-----------|---------|
| Lifecycle Objectives | 1 week | 1 |
| Lifecycle Architecture | 1 + 2 × 3 | {{7}} |
| Initial Operational Capability | 7 + 3 × 3 | {{16}} |
| Product Release | 16 + 3 | {{19}} |

With 2-week iterations: Lifecycle Architecture in week {{5}}, Product Release in week {{13}}.

**6.** Exit ticket: why does risky work go first?

::: answer 2
So problems are found early and cheaply, while there is still time and money to change the plan (for example the wallet company's API).
:::

## Session 8: Tutorial: case practice (2.4, 2.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Model returns: supervisor approval above NPR 5,000 is a use case {{Approve Large Refund}} that {{«extend»}}s Handle Returns, with the arrow pointing to {{Handle Returns}} and the condition [refund > NPR {{5,000}}].

**2.** `CashRefund` and `LargeRefund` pass the 100% and is-a rules, but they are {{not justified}}: refunds are paid in {{cash}} only, and a large refund has nothing extra.

**3.** Bus ticket case (Q13), part (a): Book Seat and Change Booking {{«include»}} Check Seat Availability. Apply Student Discount {{«extend»}}s Book Seat. Counter Agent is a kind of {{Passenger}}.

**4.** Part (b): a `Trip` owns its `Seat`s: {{composition}}. One passenger makes many bookings: association with multiplicities `1` and {{`*`}}. `CardPayment` and `WalletPayment` are kinds of {{Payment}}.

**5.** Part (c): build {{Book Seat}} first, in {{elaboration}}: it is the core of the business and holds the biggest risk, {{double booking}} of a seat.

**6.** Why is Apply Student Discount an «extend» and not an «include»?

::: answer 3
Most passengers do not use a discount code, so the behavior is optional and happens only under a condition; Book Seat is complete without it and does not know about it.
:::
