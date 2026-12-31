# Unit 3: Object Oriented Analysis

## Session 1: What a model is (3.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A model is a {{simplification}} of reality, made for a {{purpose}}: it keeps the details that matter and leaves out the rest. Every model has a subject, a purpose and a {{notation}}.

**2.** Complete the types of model by aspect.

| Type | Question it answers | OOA examples |
|------------------|---------------------------------------|-----------------------------|
| Structural (static) | What things exist, how are they related? | {{domain model}}, class diagram |
| {{Behavioral}} (dynamic) | What happens, in what order? | activity, sequence (SSD), state |
| {{Functional}} | What does the system do for users? | use case diagram and text |

**3.** By level of abstraction a model is conceptual (real world), {{design}} (software objects) or {{implementation}} (code). By form it is physical, graphical, textual or mathematical.

**4.** Sagarmatha Mart: match each question to a model.

| Question | Model |
|---------------------------------------------|---------------------------------|
| (a) Which concepts does a sale involve? | domain model |
| (b) How does the whole checkout run, people included? | {{activity diagram with partitions}} |
| (c) What does the cashier tell the system? | {{system sequence diagram}} |

**5.** Models help us to visualize, {{specify}}, construct and {{document}} a system. The principle "no single model is {{sufficient}}" means a team builds several small models.

**6.** Exit ticket: name the model you would draw to show who does what in the checkout process, and say why.

::: answer 3
An activity diagram with partitions: the checkout is a process with several people, and partitions show who does each action.
:::

## Session 2: Finding conceptual classes (3.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A domain model is a visual representation of the {{conceptual classes}} of a domain, with their associations and attributes. It is drawn as a class diagram with no {{operations}}. Larman calls it a visual {{dictionary}}.

**2.** A domain model does not show software artifacts such as a window or `SaleController`, and does not show operations such as `GetTotal()`. Giving responsibilities to objects is {{design}} (Unit 4).

**3.** The three strategies for finding conceptual classes: reuse existing models, use a {{category list}}, and identify {{noun phrases}} in the use case text.

**4.** Complete the decisions for Process Sale.

| Noun phrase | Decision | Reason |
|----------------|------------------------------|---------------------------------|
| POS checkout | class Register | {{synonym}}; choose one name |
| item identifier | {{attribute}} `itemID` | a code, number or text |
| price | attribute of {{ProductDescription}} | a money amount |
| taxes | {{not a class}} | VAT is 13% of the subtotal |
| receipt | left out in iteration 1 | a report of Sale and Payment |

**5.** Two classes the text never names come from the category list: {{Store}} and {{ProductCatalog}}.

**6.** Rule of thumb: if you do not think of X as a {{number or text}} in the real world, X is probably a conceptual class. So a Sale is associated with a Store; it has no attribute `store : Text`.

**7.** Exit ticket: why might noun-phrase identification miss Store, and which strategy catches it?

::: answer 2
The text never uses the word "store"; the sale just happens there. The category list ("place of transaction") prompts us to add Store.
:::

## Session 3: Description classes, associations, multiplicity (3.2, 3.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A description class holds information that describes something else. {{ProductDescription}} describes a kind of product; {{Item}} is one physical tin on the shelf.

**2.** Without a description class, data is {{redundant}} (every tin repeats the price), and when the last tin is sold the price is {{lost}}.

**3.** An association is a relationship between conceptual classes that the business needs to {{remember}}. Its name is a {{verb phrase}}: Register *Captures* Sale. A domain model has no {{arrowheads}}.

**4.** Complete the multiplicities.

| Notation | Meaning | Example (at one moment) |
|----------|----------------|------------------------------------------|
| `1` | exactly one | each SalesLineItem is in one Sale |
| {{`0..1`}} | zero or one | a Sale has zero or one Payment |
| `*` | {{zero or more}} | a ProductDescription describes Items |
| {{`1..*`}} | one or more | a Store houses Registers |

**5.** Multiplicity counts links at a particular {{moment}}. A car has many owners over 20 years but {{one}} owner now. A sale being scanned has no payment yet, so Sale–Payment is {{`0..1`}}.

**6.** Read from Figure 3.7: Register `1` — *Captures* — {{`*`}} Sale; Sale `1` — *Contains* — {{`1..*`}} SalesLineItem.

**7.** Exit ticket: Student–IDCard, one card at a time, several lost over four years. What multiplicity at the ID card end, and why?

::: answer 2
`1`. Multiplicity counts links at one moment; at any moment a student holds exactly one valid ID card.
:::

## Session 4: Tutorial: domain-model workshop (3.2, 3.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Manage Inventory: "stock" and "reorder level" are numbers, so they are {{attributes}}. "Delivery" and "goods received" are synonyms: {{GoodsReceipt}}. A supplier is a company, so **Supplier** is a {{class}}, not `supplierName`.

**2.** Complete the categories.

| Class | Category |
|-------------------|------------------------------|
| PurchaseOrder | {{business transaction}} |
| OrderLine | {{transaction line item}} |
| Supplier | role of an organization |
| StockRecord | {{records of work}} |

**3.** Futsal booking. My noun phrases, sorted:

| Class | Attribute | Synonym or out of scope |
|----------------------|----------------------|----------------------|
| | | |
| | | |
| | | |
| | | |

**4.** The hourly rate is shared by every court and must exist with no booking, so it needs a {{description class}} (for example `Rate`).

**5.** Our hardest multiplicity, with its business rule:

::: answer 2
For example: Booking `1` — *Paid-by* — `0..1` Payment, because a new booking has no advance payment yet.
:::

**6.** Errors to look for: a foreign key such as {{`courtID`}} on Booking, and an operation such as {{`CancelBooking()`}}.

## Session 5: Attributes, generalization, composition (3.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Add an attribute when the use case needs a value {{remembered}}. A derived attribute has a slash: {{`/total`}} `: Money`.

**2.** Attribute guidelines: attributes are {{simple data types}}; relate classes with {{associations}}, never foreign keys; use a data type such as `Money` for values with parts, rules or units.

**3.** In the ER diagram the key is the link. In the domain model the {{line}} is the link. So `currentRegisterNumber` on Cashier becomes the association {{*Works-on*}}.

**4.** 100% rule: all of the superclass's {{attributes}} and associations apply to the subclass. Is-a rule: every subclass member is a {{superclass}} member.

**5.** Complete the four motivations for a subclass.

| The subclass… | Sagarmatha Mart |
|---------------------------------|----------------------------------------|
| has additional {{attributes}} | cash: `amountTendered` |
| has additional {{associations}} | card *Paid-with* Card |
| is {{handled differently}} | a card needs bank authorization |
| is an animate thing that behaves differently | an animal, a robot |

**6.** Payment is {{abstract}}: every payment is cash, card or wallet. Sale–SalesLineItem is {{composition}} (filled diamond). For aggregation: if in doubt, {{leave it out}}.

**7.** Exit ticket: `Payment` has `amount : Money`, `saleID : Integer` and `Authorize()`. Name the two errors and fix them.

::: answer 2
`saleID` is a foreign key: use the association Sale *Paid-by* Payment. `Authorize()` is an operation: a domain model has none. Keep `amount : Money`.
:::

## Session 6: Activity diagrams (3.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** An activity diagram shows the sequential and {{parallel}} activities in a process: what is done, in what order, and by {{whom}}.

**2.** Complete the notation.

| Element | Drawn as | Meaning |
|--------------|-------------------------------|-----------------------------------|
| Decision | diamond with guards | {{one}} outgoing flow is taken |
| Merge | diamond, several in, one out | joins alternatives; does not {{wait}} |
| {{Fork}} | thick bar, one in, several out | flows run in parallel |
| Join | thick bar, several in, one out | waits for {{all}} flows |
| {{Partition}} | named column (swimlane) | who does these actions |

**3.** Token rule: a fork {{copies}} the token for each outgoing flow; a join waits for a token on every incoming flow.

**4.** In Figure 3.9, after "Record payment" the cashier bags the goods while the system prints the receipt and updates the inventory. These use a {{fork}} and a {{join}}.

**5.** A loop must re-enter through a {{merge}} node. Two flows entering one action form an implicit {{join}}, which waits forever.

**6.** Guards `[amount > 1000]` and `[amount < 1000]` are not {{complete}}: at exactly 1000 neither is true. Fix: `[amount >= 1000]` and `[amount < 1000]`, or `[else]`.

**7.** Exit ticket: activity diagram or sequence diagram for an online order moving between customer, warehouse and rider? Why?

::: answer 2
An activity diagram with partitions: a process across several parties, with hand-overs and possibly parallel work.
:::

## Session 7: System sequence diagrams (3.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** An SSD shows, for {{one scenario}} of a use case, the events actors send to the system, in order. The system is a {{black box}}: one lifeline.

**2.** Complete the step table for Process Sale.

| Use case step | System event? | SSD message |
|------------------------------------|--------------------|------------------------------|
| 2. Cashier starts a new sale | Yes | `MakeNewSale()` |
| 3. Cashier enters item identifier | Yes, with data | {{`EnterItem(itemID, quantity)`}} |
| 5. System presents total with taxes | Yes, plus reply | {{`EndSale()`}} |
| 6. Cashier tells customer the total | {{No}} | — |
| 7. Customer pays | Yes | {{`MakePayment(amount)`}} |

**3.** Name system events by {{intent}}, not device: `EnterItem`, not `ScanBarcode()`.

**4.** An external system such as the {{Payment Authorization Service}} gets its own lifeline.

**5.** Instance SSD (Figure 3.13).

| Event | Reply (NPR) |
|------------------|----------------------------|
| `EnterItem(1001, 4)` | noodles 25.00, total 100.00 |
| `EnterItem(1002, 3)` | soap 60.00, total {{280.00}} |
| `EnterItem(1003, 2)` | biscuits 45.00, total {{370.00}} |
| `EndSale()` | total with taxes {{418.10}} |
| `MakePayment(500)` | change due {{81.90}} |

**6.** Exit ticket: "The librarian scans the member's card and then scans each book's barcode." Write the system events.

::: answer 2
`EnterMember(memberID)`, then in a loop `EnterBook(copyID)`.
:::

## Session 8: Tutorial: activity diagram and SSD practice (3.4, 3.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Handle Returns activity diagram: the partitions are Customer, Cashier, {{Supervisor}} and POS System.

**2.** The returned-item loop re-enters through a {{merge}} node before "Enter returned item".

**3.** The NPR 5,000 decision has the complete guards {{[total above NPR 5,000]}} and {{[NPR 5,000 or less]}}. The Supervisor's decision has `[approved]` and {{`[refused]`}}.

**4.** After "Record refund", printing the slip and adding items to stock both happen, so use a {{fork}} and a {{join}}.

**5.** Complete the Handle Returns SSD.

| Event | Reply |
|--------------------------------------|------------------------------|
| `MakeNewReturn(saleID)` | original sale lines |
| `EnterReturnItem(itemID, quantity)` (loop) | description, refund so far |
| {{`EndReturn()`}} | total refund with VAT |
| `ApproveRefund(supervisorID)`, in an {{`opt`}} frame | — |
| {{`MakeRefund(amount)`}} | return slip |

**6.** Exit ticket: why is `ScanReceiptBarcode()` a poor name for the first system event?

::: answer 2
It names the input device, not the intent; if the number is typed, the name is wrong. Use `MakeNewReturn(saleID)`.
:::

## Session 9: Use-case realization and sequence diagrams (3.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A use-case realization describes how a use case is carried out in the design model by {{collaborating objects}}. It is made of {{sequence}} diagrams and class diagrams.

**2.** In UML a realization is a {{collaboration}} (dashed ellipse), linked to the use case by a realization arrow.

**3.** The chain: use case text → {{SSD}} → system operations → one design {{sequence diagram}} per system operation → design class diagram.

**4.** Compare Figure 3.11 and Figure 3.16. The first message, {{`EnterItem(itemID, quantity)`}}, is the same; it now arrives at {{`:Register`}} instead of `:System`. Everything after it is the inside of the black box.

**5.** Realizing EnterItem.

| Step | Result |
|---------------------|---------------------------------------------------|
| SSD | `EnterItem(itemID, quantity)` |
| Contract | a {{SalesLineItem}} was created, linked to the current Sale |
| Design: Register asks | `ProductCatalog`: {{`GetProductDescription(itemID)`}} |
| Design: Register tells | `Sale`: {{`MakeLineItem(desc, quantity)`}} |

**6.** A use case step with no diagram means the design is {{incomplete}}; a diagram with no step is work nobody asked for.

**7.** Exit ticket: a design diagram starts with `ApplyDiscount(code)`, but no SSD has it. What does this tell you?

::: answer 2
It cannot be traced to any use case step. Ask the owner: add it to the use case and SSD if needed, otherwise remove it.
:::

## Session 10: Class diagram and use cases; unit review (3.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Complete where the DCD comes from.

| DCD part | Comes from |
|----------------|------------------------------------------|
| Classes | {{participants}} of the sequence diagrams |
| Methods | messages a class {{receives}} |
| Attributes | mostly the {{domain model}} |
| Navigability | who sends {{messages}} to whom |

**2.** Domain model vs DCD.

| | Domain model | DCD |
|----------------|------------------------------|------------------------------|
| Operations | none | {{methods}} |
| Lines | named associations, no arrows | navigable, with {{role names}} |
| Which classes | all concepts the business needs | only those the realized {{use cases}} need |

**3.** Customer, Cashier and Item are shown in the domain model but {{absent}} from the DCD. The DCD is not "the domain model plus {{methods}}".

**4.** Realize EndSale: {{`Register`}} receives `EndSale` and messages `Sale`. For the Unit 1 sale the return carries NPR {{418.10}}.

**5.** Exit ticket (unit check): what is a system event, and why does the SSD show `:System` and not `:Sale`?

::: answer 3
An external input event an actor sends to the system. The SSD treats the system as a black box; `:Sale` is an object inside it, which is design.
:::
