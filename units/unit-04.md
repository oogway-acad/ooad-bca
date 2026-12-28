# Unit 4: Object Oriented Design

## Learning objectives
By the end of this unit you will be able to:

1. Explain what object-oriented design adds to analysis, and describe the two kinds of responsibility (knowing and doing). *(Understand)*
2. Apply the GRASP patterns Creator, Information Expert, Low Coupling, Controller and High Cohesion to assign responsibilities in the POS case study, and justify each choice. *(Apply)*
3. Use the GoF patterns Adapter, Factory, Singleton and Observer to solve design problems, and write each one in C#. *(Apply)*
4. Identify attribute, parameter, local and global visibility in a design and in C# code. *(Analyze)*
5. Build CRC cards for a use case and use them to test a design by role-play. *(Create)*
6. Draw UML state diagrams with events, guards and actions, and turn them into code. *(Apply)*
7. Draw and compare sequence and communication diagrams for the same system operation. *(Analyze)*
8. Draw component and deployment diagrams for a small system, and judge which diagram answers a given question. *(Evaluate)*

## Before you start
- The domain model of Sagarmatha Mart: conceptual classes such as Sale, SalesLineItem, ProductDescription and Payment, with their associations and attributes (Unit 3).
- System sequence diagrams (SSDs) and the system operations of Process Sale: `MakeNewSale()`, `EnterItem(itemID, quantity)`, `EndSale()`, `MakePayment(amount)` (Unit 3).
- UML class diagram and sequence diagram notation, and generalization (Unit 2).
- Encapsulation, polymorphism, interfaces and object interaction, with the POS C# programs (Unit 1).

::: check
1. In the Unit 3 domain model, what is the difference between the conceptual class *Sale* and a C# class `Sale`?
2. List the four system operations of the Process Sale system sequence diagram, with their parameters, in the order the cashier causes them.
3. In Program 1.5 (Unit 1), `Sale` depends only on the interface `ITaxCalculator`. What does this make easy to change?
:::

## The big picture
In Unit 3 you analysed Sagarmatha Mart. You know its concepts (sales, line items, products, payments) and the operations the cashier asks of the system (start a sale, enter an item, end the sale, pay). But analysis says nothing about *code*. Which software object receives "enter item"? Who adds up the total? Who talks to the outside tax system? When the owner later switches from one tax product to another, how much code must change?

These are design questions. Two designs may both work today, but next year one absorbs a new mobile wallet in an afternoon while the other needs weeks of edits. **Object-oriented design (OOD)** is the skill of making these decisions well, and this unit gives you its tools: GRASP and GoF **patterns**, visibility, CRC cards, and the UML state, interaction, component and deployment diagrams.

Figure 4.1 maps the unit; topic 4.2 (patterns) is its centre.

```mermaid
%% caption: Figure 4.1 — Concept map of Unit 4
mindmap
  root((OO Design))
    4.1 What design adds
      Responsibilities
      Design model
    4.2 Patterns
      GRASP
        Creator
        Information Expert
        Low Coupling
        Controller
        High Cohesion
      GoF
        Adapter
        Factory
        Singleton
        Observer
    4.3 Visibility
    4.4 CRC cards
    4.5 State diagrams
    4.6 Interaction diagrams
    4.7 Component and deployment
```

## 4.1 Introduction to Object Oriented Design (OOD)
In Unit 3 the domain model had a box called *Sale* with an attribute *dateTime* and an association "Contains" to *SalesLineItem*. Nothing said what a sale *does*. Now the cashier scans a packet of biscuits. Some piece of code must find the price, create a line, and update the total. Which class gets each job? Analysis cannot answer; design must.

::: definition
**Object-oriented design (OOD)** is defining software objects and how they collaborate to fulfil the requirements, by assigning **responsibilities** to classes and designing the messages between them.

A **responsibility** is an obligation of an object: something it must *know* or *do*.

The **design model** is the set of design diagrams (interaction diagrams, design class diagrams and others) that records these decisions.
:::

In plain words: analysis found *what things exist*; design decides *what each software object knows and does, and whom it asks for help*.

### Two kinds of responsibility
Larman splits responsibilities into two kinds.

| Kind | Meaning | POS examples |
|---|---|---|
| **Knowing** | Knowing about private data, related objects, and things it can derive or calculate | A `Sale` knows its date and time; a `Sale` knows its line items; a `SalesLineItem` knows its subtotal |
| **Doing** | Doing something itself, starting actions in other objects, controlling and coordinating other objects | A `Sale` creates a `SalesLineItem`; a `Register` coordinates "enter item"; a `Payment` authorizes itself |

A responsibility is not the same as a method. "Provide the sale total" is one responsibility; it may need methods in `Sale`, `SalesLineItem` and `ProductDescription` working together. This way of thinking, where you design by asking "who is responsible?", is called **responsibility-driven design (RDD)**. The designer thinks of software objects as a community of helpers, each with a small, clear job.

### From analysis to design
Design does not start from nothing. Its inputs are the outputs of analysis (Figure 4.2).

```mermaid
%% caption: Figure 4.2 — Analysis artifacts feed the design model
flowchart LR
  UC[Use cases] --> SSD[System sequence diagrams]
  DM[Domain model] --> DCD[Design class diagram]
  SSD --> ID[Interaction diagrams]
  DM -.names inspire.-> ID
  ID --> DCD
  DCD --> CODE[C# code, Unit 5]
  ID --> CODE
```

- The **system sequence diagrams** list the *system operations* (`MakeNewSale`, `EnterItem`, `EndSale`, `MakePayment`). Each one becomes the starting message of an interaction diagram.
- The **domain model** suggests the names and links of software classes. Larman calls this the *low representational gap*: software classes look like the real concepts, so the code is easy to understand.
- The **interaction diagrams** (topic 4.6) show the messages; from them you read off the methods each class needs and draw the **design class diagram (DCD)**, a class diagram of *software* classes with methods and navigability arrows.

You met this chain in Unit 3: Figure 3.16 was a first design sequence diagram for `EnterItem`, and Figure 3.17 a first design class diagram with `GetTotal()` and `GetSubtotal()`. There the choices (Register receives `EnterItem`, Sale makes the line items) were taken as given; this unit gives the reasons for them and refines that design. As in Unit 3, operation names are written in PascalCase to match C#; Larman's book writes them in camelCase (`makeNewSale`, `enterItem`).

Figure 4.3 shows the difference. The domain-model box at the top has only an attribute name; the design classes below it have types, methods and an arrow showing which class can see which.

```mermaid
%% caption: Figure 4.3 — Domain model concept versus design class
classDiagram
  direction LR
  class Sale_Concept["Sale (domain model)"] {
    dateTime
  }
  class Sale {
    -lineItems: List~SalesLineItem~
    -isComplete: bool
    +MakeLineItem(desc, quantity)
    +BecomeComplete()
    +GetTotal() decimal
  }
  class SalesLineItem {
    -quantity: int
    +GetSubtotal() decimal
  }
  Sale *-- "1..*" SalesLineItem : lineItems
```

In UML the domain concept and the software class are both drawn as boxes, so label them clearly. The software `Sale` has *visibility markers* (`-` private, `+` public), *types* and *methods*, and the filled diamond (composition, as in Figure 3.17) shows that a `Sale` owns its line items and holds references to them.

### Layers: where the design work happens
A POS program has a screen, business logic and connections to outside services. Designers keep these apart in **layers** (Figure 4.4).

```mermaid
%% caption: Figure 4.4 — The three main layers of the POS
flowchart TB
  UI["UI layer: cashier screen, buttons"] --> DOM["Domain layer: Register, Sale, SalesLineItem, Payment"]
  DOM --> TS["Technical services: database, tax system, wallet gateway"]
```

The **UI layer** shows data and reads key presses. The **domain layer** holds the objects of the business (Register, Sale…). The **technical services layer** talks to databases, printers and outside systems. Each layer calls only the layer below it, and the UI holds no business logic: it passes each request to a domain object (the Controller pattern, topic 4.2).

### How a designer works
For each system operation of the use case being built this iteration:

1. Start from the system operation (for example `EnterItem(itemID, quantity)`).
2. Ask: which object receives it? (Controller.)
3. For each thing that must happen (find the product, create a line, update the total), ask: who should be responsible? (Expert, Creator, Low Coupling, High Cohesion.)
4. Draw the messages on an interaction diagram; check that each sender can see its receiver (visibility, topic 4.3).
5. Collect the methods and attributes into the design class diagram.

::: {.example title="Listing the responsibilities of EnterItem"}
System operation: `EnterItem(itemID, quantity)`. The cashier scans item 1003 (biscuits, NPR 45) with quantity 3.

1. **Read the use case step.** "The system records the sale line item and presents the item description, price and running total."
2. **List the knowing responsibilities.** Someone must know the line's subtotal (3 × 45 = NPR 135); someone must know the running total.
3. **List the doing responsibilities.** Someone must receive the request from the screen; someone must find the description of item 1003; someone must create a new `SalesLineItem`; someone must link it to the current sale; someone must present the description, price and total.
4. **Note what is still open.** We have seven jobs and no owners yet. Topic 4.2 gives each one an owner, with a pattern as the reason.
:::

| Criterion | Object-oriented analysis (Unit 3) | Object-oriented design (this unit) |
|---|---|---|
| Question | What is the problem? | How will software objects solve it? |
| Classes | Conceptual classes (real-world ideas) | Software classes |
| Content of a class | Attributes, associations | Attributes with types, methods, visibility |
| Behaviour shown | System as a black box (SSD) | Messages between objects inside the system |
| Main artifacts | Domain model, SSDs, use cases | Interaction diagrams, design class diagrams, state diagrams |
| Typical mistake | Adding software classes such as `SaleDatabase` | Giving every job to one "manager" class |

::: misconception
**"Design means drawing the class diagram."** Students often start with the class diagram because it looks like the result. But the methods in a class diagram come from deciding *who does what*, which happens in interaction diagrams. Larman's advice is to draw interaction diagrams first (or at the same time) and fill the class diagram from them.

**"The domain model becomes the design by adding methods."** The domain model *inspires* the design, but design also adds classes that do not exist in the shop at all, such as `ServicesFactory` and `TaxCalculatorAdapter` (topic 4.2), and may leave some concepts out.
:::

::: keyidea
Object-oriented design is assigning responsibilities (knowing and doing) to software objects and designing the messages between them.
:::

::: check
1. Classify each as a knowing or a doing responsibility: (a) a `Payment` knows its amount; (b) a `Register` coordinates the end of a sale; (c) a `Sale` calculates its total.
2. Explain why the UI layer should not calculate the sale total itself.
3. A student's design has methods in the class diagram that appear in no interaction diagram. What might be wrong?
:::

## 4.2 Designing objects with patterns (GRASP: creator, information expert, low coupling, controller, high cohesion; GoF patterns: adapter, singleton, factory and observer)
Give the seven jobs of `EnterItem` to five students and you may get five different designs. One student puts everything in `Register`; another makes the screen add up prices; a third gives each product a link to the database. All of them "work". How do you choose, and how do you *explain* your choice in a design review or an exam? Experienced designers do not invent each answer afresh; they reuse named solutions that have worked many times. These are **patterns**.

::: definition
A **pattern** is a named pair of a *problem* and a *solution* that has proved useful in many designs, with advice on when to use it and what it costs.

**GRASP** (General Responsibility Assignment Software Patterns) is Larman's set of nine basic patterns for assigning responsibilities to objects.

**GoF patterns** are the 23 design patterns in the book *Design Patterns: Elements of Reusable Object-Oriented Software* by Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides, the "Gang of Four" (1994).
:::

In plain words: a pattern is a well-tested answer to a recurring design question, and its **name** ("make `Register` the Controller") passes a whole design idea to a teammate in a few words.

Each pattern in this unit is written the way Larman writes it: the **Problem** it solves, the **Solution**, a POS **Example**, and **Contraindications** (situations where the pattern should *not* be used, or must be balanced against others).

### The nine GRASP patterns
Your syllabus names five GRASP patterns. Larman lists nine; the other four sit underneath the GoF patterns later in this topic, so you should know their names.

| GRASP pattern | The question it answers | In this unit |
|---|---|---|
| Creator | Who creates an object? | Full |
| Information Expert | Who does a job that needs information? | Full |
| Low Coupling | How do we keep dependencies few? | Full |
| Controller | Who first receives a system operation from the UI? | Full |
| High Cohesion | How do we keep each class focused? | Full |
| Polymorphism | Who handles behaviour that varies by type? | Under Adapter |
| Pure Fabrication | Who does a job no domain class should do? | Under Factory |
| Indirection | How do we avoid direct coupling? | Under Adapter, Observer |
| Protected Variations | How do we protect parts of the system from change elsewhere? | Under Adapter, Observer |

### Creator
**Problem.** Who should be responsible for creating a new instance of some class? Creating objects is one of the most common jobs in an OO program, so a clear rule pays off.

**Solution.** Assign class B the responsibility to create an instance of class A if one or more of these is true (the more, the better):

1. B *contains* or compositely aggregates A;
2. B *records* A;
3. B *closely uses* A;
4. B *has the initializing data* for A (the data needed when A is created).

B is then a **creator** of A. If more than one class qualifies, prefer one that contains or aggregates A (rule 1).

**Example.** Who should create a `SalesLineItem`? In the domain model a Sale *contains* many SalesLineItems (rule 1), so `Sale` creates them. Who should create a `Sale`? In the Unit 3 domain model a Register *Captures* Sales, that is, it records them (rule 2), so `Register` creates the `Sale`. Who creates a `Payment`? A Sale is paid by a Payment and records it, so `Sale` is a good creator (rule 2), as the Low Coupling example below confirms.

```mermaid
%% caption: Figure 4.5 — Creator: Sale creates the SalesLineItem it contains
sequenceDiagram
  participant R as :Register
  participant S as :Sale
  participant L as sl:SalesLineItem
  R->>S: MakeLineItem(desc, quantity)
  S->>L: create(desc, quantity)
  S->>S: add sl to lineItems
```

In Figure 4.5 the `Register` does not create the line item itself; it asks the `Sale` to do it. The `Sale` passes the product description and quantity (the initializing data, rule 4) to the new `SalesLineItem`.

**Contraindications.** When creation is complicated, for example reusing old objects for speed, or choosing one class out of a family of similar classes depending on some outside setting, give creation to a separate helper class called a **Factory** (later in this topic).

### Information Expert
**Problem.** What is a general principle for assigning responsibilities to objects? A design with hundreds of classes needs one simple rule that you can apply again and again.

**Solution.** Assign a responsibility to the **information expert**: the class that has the information needed to fulfil it.

**Example.** Who should know the grand total of a sale? To compute it you need all the line items and their subtotals. The `Sale` knows its line items, so `Sale` is the expert for the total. But each line's subtotal needs the quantity and the price: `SalesLineItem` knows its quantity and its `ProductDescription`, so it is the expert for its subtotal. The price itself is known by `ProductDescription`. The total is therefore built by three experts working together (Figure 4.6).

```mermaid
%% caption: Figure 4.6 — Information Expert: three experts compute the total
sequenceDiagram
  participant R as :Register
  participant S as :Sale
  participant L as :SalesLineItem
  participant D as :ProductDescription
  R->>S: total = GetTotal()
  loop each line item
    S->>L: GetSubtotal()
    L->>D: Price
    D-->>L: price
    L-->>S: price × quantity
  end
```

| Class | Information it holds | Responsibility given by Expert |
|---|---|---|
| `Sale` | Its line items | Know the sale total |
| `SalesLineItem` | Its quantity and product description | Know the line subtotal |
| `ProductDescription` | Its price | Know the product price |

Notice that the information was *spread out*, so the responsibility was spread out too, and the three objects collaborate.

**Contraindications.** Expert can give a class a job that pulls in unrelated concerns. Should `Sale` save itself to the database, since it has the data? No: `Sale` would then contain SQL and database code, be coupled to the database classes, and mix business logic with storage. Keep the major concerns apart and give storage to a separate persistence class, even though `Sale` is the expert on its own data.

### Low Coupling
**Coupling** is a measure of how strongly one element is connected to, knows about, or depends on other elements. In C#, class X is coupled to class Y if X has a field of type Y, calls a method of Y, has a parameter or local variable of type Y, inherits from Y, or implements interface Y.

**Problem.** How do we support low dependency, low impact of change, and more reuse? A class with high coupling is hard to understand alone, breaks when the classes it depends on change, and is hard to reuse in another program.

**Solution.** Assign a responsibility so that coupling remains low. Use this principle to *evaluate* alternative designs.

**Example.** After `EndSale`, the cashier enters the cash tendered: system operation `MakePayment(amount)`. The `Register` receives it. Who creates the `Payment`?

```mermaid
%% caption: Figure 4.7 — Two designs for MakePayment
flowchart TB
  subgraph D1[Design 1: Register creates Payment]
    direction LR
    R1[":Register"] -- "1: create(amount)" --> P1["p:Payment"]
    R1 -- "2: AddPayment(p)" --> S1[":Sale"]
  end
  subgraph D2[Design 2: Sale creates Payment]
    direction LR
    R2[":Register"] -- "1: MakePayment(amount)" --> S2[":Sale"]
    S2 -- "1.1: create(amount)" --> P2[":Payment"]
  end
  D1 ~~~ D2
```

In Design 1, the real-world Register does "record" payments, so Creator suggests the `Register`. But then `Register` must know the `Payment` class *and* `Sale` must know it too: two classes coupled to `Payment`. In Design 2, only `Sale` knows `Payment`; `Register` needs only `Sale`, which it already knows. Design 2 has lower coupling, so we prefer it. When Creator allows two choices, Low Coupling (with High Cohesion) helps you evaluate them; here it picks Design 2.

**Contraindications.** Coupling is not bad in itself; objects must collaborate. High coupling to **stable** and widely used elements is rarely a problem: every class may use `List<T>`, `string` and `decimal` from .NET, because those will not change. Worry about coupling to classes that are *unstable* (likely to change), such as an outside tax system or a new wallet API.

### Controller
**Problem.** What first object beyond the UI layer receives and coordinates ("controls") a system operation?

**Solution.** Assign the responsibility to a class that represents one of:

- the overall **system**, a **root object**, a **device** the software runs in, or a major **subsystem**. This is a **facade controller**. For the POS: `Register` (the device) or `POSSystem`;
- the **use case scenario** in which the system operation occurs. This is a **use-case** (or session) **controller**, named after the use case: `ProcessSaleHandler`, `ProcessSaleSession`.

A controller is a *coordinator*: it receives the request and delegates the real work to other objects. It does very little itself.

**Example.** When the cashier presses *Enter Item*, the button's code (UI layer) calls `register.EnterItem(itemID, quantity)`. `Register` then asks `ProductCatalog` for the description and tells `Sale` to make a line item (Figure 4.8).

```mermaid
%% caption: Figure 4.8 — Controller: the UI hands the system operation to Register
sequenceDiagram
  actor Cashier
  participant UI as :CashierScreen
  participant R as :Register
  participant C as :ProductCatalog
  participant S as :Sale
  Cashier->>UI: press Enter Item
  UI->>R: EnterItem(1003, 3)
  R->>C: GetProductDescription(1003)
  C-->>R: desc
  R->>S: MakeLineItem(desc, 3)
```

Why not let the screen talk to `Sale` directly? Business logic would leak into the UI, and a future self-checkout kiosk or mobile app would have to repeat it. With a controller, every UI just calls `Register`.

Choose a facade controller when there are only a few system operations. When there are many, across many use cases, a facade becomes too big: use one use-case controller per use case (`ProcessSaleHandler`, `HandleReturnsHandler`).

**Contraindications (bloated controllers).** A poorly designed controller does too much: one class receives all system events, does the work itself instead of delegating, and holds much of the system's data. Cure it by adding more controllers (use-case controllers) and by delegating the work to experts. Also, the controller is *not* a UI object: a C# form or web page class should not be the controller.

### High Cohesion
**Cohesion** is a measure of how strongly related and focused the responsibilities of an element are. A class with high cohesion does a small amount of closely related work.

**Problem.** How do we keep objects focused, understandable and manageable, and as a side effect support Low Coupling?

**Solution.** Assign a responsibility so that cohesion remains high. Use this to evaluate alternatives.

**Example.** Look again at Figure 4.7. In Design 1, `Register` creates payments. That is one job; but if `Register` also creates sales, payments, returns, cash-drawer reports and receipts, it slowly becomes a class that does everything, with low cohesion. Design 2 delegates payment creation to `Sale`, keeping `Register` a pure coordinator. Design 2 supports *both* High Cohesion and Low Coupling, which is common: the two patterns usually agree.

| Degree | Description | POS example |
|---|---|---|
| Very low | One class does many jobs in very different areas | `Register` that also runs SQL and sends wallet requests |
| Low | One class does one complex job alone | `Sale` that computes VAT for every product rule by itself |
| Moderate | One class has a few light jobs, related to its concept but not to each other | `Store` that knows its employees and its branch address |
| High | Moderate work in one area, helping other classes for the rest | `Sale` that totals its lines and asks a tax adapter for VAT |

**Contraindications.** Lower cohesion is sometimes accepted. Larman gives two cases: (a) grouping all SQL statements in one class so that one database expert can maintain them; (b) **distributed server objects**, where a few large remote objects with many operations are faster than many small ones, because each remote call is slow.

::: misconception
**"Low coupling means no coupling."** Objects must send messages, so some coupling is necessary. The aim is to avoid *unnecessary* coupling, and coupling to *unstable* classes.

**"The controller should do the work, since it receives the request."** This creates a bloated controller. A controller delegates; the experts do the work.

**"Creator means the class that creates an object in the real world."** The rules are about software relationships (contains, records, closely uses, has the data). A real cashier creates a sale, but there is no `Cashier` software class doing it.
:::

### The five GRASP patterns in code
Program 4.1 is the Process Sale design built from the five patterns. Read the comments: each names the pattern that decided where the code lives.

```csharp
// Program 4.1 — Controller, Creator and Information Expert in Process Sale
var register = new Register(new ProductCatalog());   // Controller for Process Sale

register.MakeNewSale();
register.EnterItem(1003, 3);   // biscuits
register.EnterItem(1005, 2);   // toothpaste
register.EnterItem(1004, 1);   // cooking oil
register.EndSale();
register.MakePayment(1000m);

Sale sale = register.CurrentSale;   // the UI reads the results from the Sale
foreach (SalesLineItem item in sale.LineItems)
    Console.WriteLine($"{item.Product.Description,-16}{item.Quantity,3} x {item.Product.Price,6:F2} = {item.Subtotal,7:F2}");
Console.WriteLine($"{"Subtotal",-29}{sale.Subtotal,8:F2}");
Console.WriteLine($"{"VAT 13%",-29}{sale.Vat,8:F2}");
Console.WriteLine($"{"Total",-29}{sale.Total,8:F2}");
Console.WriteLine($"{"Cash",-29}{sale.Tendered,8:F2}");
Console.WriteLine($"{"Change",-29}{sale.Balance,8:F2}");

public class ProductDescription
{
    public int ItemId { get; }
    public string Description { get; }
    public decimal Price { get; }

    public ProductDescription(int itemId, string description, decimal price)
    {
        ItemId = itemId;
        Description = description;
        Price = price;
    }
}

public class SalesLineItem
{
    public ProductDescription Product { get; }
    public int Quantity { get; }

    public SalesLineItem(ProductDescription product, int quantity)
    {
        Product = product;
        Quantity = quantity;
    }

    public decimal Subtotal => Product.Price * Quantity;   // Expert: knows price and quantity
}

public class ProductCatalog
{
    private readonly Dictionary<int, ProductDescription> products = new()
    {
        [1001] = new(1001, "Instant noodles", 25m),
        [1002] = new(1002, "Bathing soap", 60m),
        [1003] = new(1003, "Biscuits", 45m),
        [1004] = new(1004, "Cooking oil 1 L", 290m),
        [1005] = new(1005, "Toothpaste", 150m),
    };

    // Expert: the catalog holds every description
    public ProductDescription GetProductDescription(int itemId) =>
        products.TryGetValue(itemId, out var p) ? p : throw new KeyNotFoundException($"no product {itemId}.");
}

public class Payment
{
    public decimal Amount { get; }
    public Payment(decimal amount) => Amount = amount;
}

public class Sale
{
    private const decimal VatRate = 0.13m;
    private readonly List<SalesLineItem> lineItems = new();
    private Payment? payment;

    public bool IsComplete { get; private set; }
    public IReadOnlyList<SalesLineItem> LineItems => lineItems;

    // Creator: a Sale contains its line items, so it creates them
    public void MakeLineItem(ProductDescription product, int quantity) =>
        lineItems.Add(new SalesLineItem(product, quantity));

    public void BecomeComplete() => IsComplete = true;

    // Creator again: the Sale records its Payment
    public void MakePayment(decimal amount) => payment = new Payment(amount);

    // Information Expert: the Sale knows its line items and its payment
    public decimal Subtotal => lineItems.Sum(item => item.Subtotal);
    public decimal Vat => Math.Round(Subtotal * VatRate, 2);
    public decimal Total => Subtotal + Vat;
    public decimal Tendered => payment?.Amount ?? 0m;
    public decimal Balance => Tendered - Total;
}

public class Register   // Controller: receives every Process Sale system operation
{
    private readonly ProductCatalog catalog;
    private Sale? currentSale;

    public Register(ProductCatalog catalog) => this.catalog = catalog;

    public Sale CurrentSale => currentSale ?? throw new InvalidOperationException("no sale in progress.");

    public void MakeNewSale() => currentSale = new Sale();            // Creator: Register records Sales

    public void EnterItem(int itemId, int quantity)
    {
        ProductDescription product = catalog.GetProductDescription(itemId);   // ask the Expert
        CurrentSale.MakeLineItem(product, quantity);                          // delegate creation
    }

    public void EndSale() => CurrentSale.BecomeComplete();
    public void MakePayment(decimal amount) => CurrentSale.MakePayment(amount);
}
```

Output:

```text
Biscuits          3 x  45.00 =  135.00
Toothpaste        2 x 150.00 =  300.00
Cooking oil 1 L   1 x 290.00 =  290.00
Subtotal                       725.00
VAT 13%                         94.25
Total                          819.25
Cash                          1000.00
Change                         180.75
```

Unit 3's design class diagram (Figure 3.17) wrote `GetTotal()` and `GetSubtotal()`; in C# these become the read-only properties `Total` and `Subtotal`, and diagrams in this unit keep the `Get…()` names.

::: {.example title="Giving the seven jobs of EnterItem an owner"}
We return to the seven jobs found in topic 4.1 and give each to a class, with the pattern as the reason. The sale in Program 4.1 is 3 biscuits, 2 toothpastes and 1 cooking oil, paid with NPR 1000 cash.

1. **Receive `EnterItem` from the screen** → `Register`. *Controller*: it represents the device the software runs in, and the UI must not hold business logic.
2. **Find the description of item 1003** → `ProductCatalog`. *Information Expert*: the catalog holds all descriptions. `Register` already knows the catalog, so no new coupling (*Low Coupling*).
3. **Create a new `SalesLineItem`** → `Sale`. *Creator*: a sale contains its line items.
4. **Link the line item to the current sale** → `Sale`, inside the same method: it adds the new line to its own private list.
5. **Know the line subtotal** → `SalesLineItem`. *Expert*: it knows the quantity and the description. Biscuits: 3 × 45 = NPR 135.00; toothpaste: 2 × 150 = NPR 300.00; oil: 1 × 290 = NPR 290.00.
6. **Know the running total** → `Sale`. *Expert*: it knows its lines. Subtotal = 135 + 300 + 290 = NPR 725.00; VAT = 13% of 725 = NPR 94.25; total = NPR 819.25.
7. **Present description, price and total** → the UI layer, which *reads* them from `Sale` but computes nothing.

Then `MakePayment(1000)`: `Register` delegates to `Sale`, which creates the `Payment` (*Creator*, *Low Coupling*) and, as the expert on both total and payment, knows the balance: change = 1000 − 819.25 = NPR 180.75. Every class has one small, related set of jobs (*High Cohesion*).
:::

::: {.try title="Who knows the number of items?"}
New requirement: *"The receipt shall show the total number of items sold."* For Program 4.1 the answer should count every unit (biscuits count as 3).

1. **Information needed (done):** the quantity of every line item.
2. **Who holds it? (done):** each `SalesLineItem` knows its own quantity; only the `Sale` knows all the line items.
3. **Your turn:** name the class that gets the new responsibility, name the pattern, write the one-line C# property, and work out the value for Program 4.1's sale.
:::

::: {.interactive file="grasp-chooser.html"}
Pick the question "Who creates the Payment in MakePayment?". Before you choose, count how many classes would be coupled to `Payment` if `Register` created it, and how many if `Sale` did. Then choose and read the feedback. Finish all eight questions and aim for at least 7 out of 8 at the first try.
:::

### GoF design patterns
GRASP tells you who should do a job. The **GoF patterns** are larger, more specific solutions for problems that come up again and again, such as "our program must work with several outside systems that each have a different interface". Larman shows that each GoF pattern is built from the GRASP principles: mostly **Polymorphism** (let the type decide the behaviour), **Indirection** (put an object in between), **Pure Fabrication** (invent a class that is not in the domain) and **Protected Variations** (hide what may change behind a stable interface).

::: definition
**Polymorphism (GRASP).** When behaviour varies by type, give the responsibility to the types themselves, using polymorphic operations.

**Indirection.** Give a responsibility to an intermediate object that sits between two others, so they are not directly coupled.

**Pure Fabrication.** Give a cohesive set of responsibilities to an invented class that does not represent a domain concept, to support High Cohesion and Low Coupling.

**Protected Variations.** Identify points where change is likely, and put a stable interface around them.
:::

Your syllabus names four GoF patterns: Adapter, Factory, Singleton and Observer. We take them in the order they build on each other: an adapter needs someone to create it (Factory), the factory needs to be reached from anywhere (Singleton), and Observer stands alone.

### Adapter
Sagarmatha Mart buys an outside **tax calculator** product: a library that knows the VAT rules and is updated by its vendor whenever the law changes. Next year it may switch to a cheaper product. Each product has its own interface: one works in paisa, another returns the price *with* VAT added. The POS must work with any of them, without changing `Sale` each time.

**Problem.** How do we resolve incompatible interfaces, or provide a stable interface to similar components with different interfaces?

**Solution.** Convert the original interface of a component into another interface, through an intermediate **adapter** object.

::: definition
The **Adapter** pattern places an object (the **adapter**) between a client and a component (the **adaptee**). The adapter implements the interface the client expects (the **target**) and translates each call into the adaptee's own interface.
:::

```mermaid
%% caption: Figure 4.9 — Adapter: one target interface, two adapters
classDiagram
  class ITaxCalculatorAdapter {
    <<interface>>
    +Name string
    +GetTax(amount) decimal
  }
  class HimalTaxProAdapter {
    +GetTax(amount) decimal
  }
  class SajiloVatAdapter {
    +GetTax(amount) decimal
  }
  class HimalTaxPro {
    +ComputeVatInPaisa(paisa) long
  }
  class SajiloVat {
    +PriceWithVat(price) double
  }
  ITaxCalculatorAdapter <|.. HimalTaxProAdapter
  ITaxCalculatorAdapter <|.. SajiloVatAdapter
  HimalTaxProAdapter --> HimalTaxPro : adapts
  SajiloVatAdapter --> SajiloVat : adapts
  Sale --> ITaxCalculatorAdapter : uses
```

In Figure 4.9 the dashed arrows with hollow heads mean "implements". `Sale` knows only the interface. `HimalTaxPro` and `SajiloVat` are imaginary products standing for real ones; we cannot change their code, so we write one adapter per product. Larman uses the same naming: the interface ends in `Adapter` so that the pattern is visible in the name.

```csharp
// Program 4.2 — Adapter: two outside tax systems behind one interface
decimal subtotal = 725.00m;
List<ITaxCalculatorAdapter> adapters =
[
    new HimalTaxProAdapter(new HimalTaxPro()),
    new SajiloVatAdapter(new SajiloVat()),
];

foreach (ITaxCalculatorAdapter tax in adapters)   // the POS sees only the interface
    Console.WriteLine($"{tax.Name,-20} tax on NPR {subtotal:F2} = NPR {tax.GetTax(subtotal):F2}");

// ---- the interface our POS wants (the Target) ----
public interface ITaxCalculatorAdapter
{
    string Name { get; }
    decimal GetTax(decimal amount);   // rupees in, rupees out
}

// ---- two imaginary third-party products we cannot change (the Adaptees) ----
public class HimalTaxPro
{
    // works in paisa (whole numbers), rounds half up
    public long ComputeVatInPaisa(long amountInPaisa) => (amountInPaisa * 13 + 50) / 100;
}

public class SajiloVat
{
    // returns the price WITH VAT added, as a double
    public double PriceWithVat(double price) => price * 1.13;
}

// ---- the Adapters: each translates our call into the adaptee's call ----
public class HimalTaxProAdapter : ITaxCalculatorAdapter
{
    private readonly HimalTaxPro service;
    public HimalTaxProAdapter(HimalTaxPro service) => this.service = service;

    public string Name => "HimalTaxPro adapter";
    public decimal GetTax(decimal amount) =>
        service.ComputeVatInPaisa((long)(amount * 100)) / 100m;          // rupees -> paisa -> rupees
}

public class SajiloVatAdapter : ITaxCalculatorAdapter
{
    private readonly SajiloVat service;
    public SajiloVatAdapter(SajiloVat service) => this.service = service;

    public string Name => "SajiloVat adapter";
    public decimal GetTax(decimal amount) =>
        Math.Round((decimal)service.PriceWithVat((double)amount) - amount, 2);   // total minus price = tax
}
```

Output:

```text
HimalTaxPro adapter  tax on NPR 725.00 = NPR 94.25
SajiloVat adapter    tax on NPR 725.00 = NPR 94.25
```

Both adapters give NPR 94.25 for a subtotal of NPR 725.00, as they must: 13% of 725 is 94.25. The *work* each adapter does is different:

- `HimalTaxProAdapter` converts rupees to paisa (725.00 × 100 = 72 500 paisa), calls the product, and converts the answer (9 425 paisa) back to rupees.
- `SajiloVatAdapter` gets the price *with* VAT (725 × 1.13 = 819.25) and subtracts the price. It must round to 2 places: `double` works in binary, and 725 × 1.13 comes out as 819.2499999999999, so without `Math.Round` the tax would be 94.24999999999989. This is why the POS itself uses `decimal` for money.

`Sale` never sees paisa or `double`. If the shop changes product, we write one new adapter class; `Sale` and every other class stay as they are. This is **Protected Variations**: the variation (which tax product) is hidden behind a stable interface. The adapter is also an **Indirection** (it sits between `Sale` and the product) and uses **Polymorphism** (one `GetTax` message, several implementations).

::: {.try title="A third tax product"}
The shop tests a third imaginary product, `TaxSathi`. Its only method is `decimal Vat(decimal price, decimal ratePercent)`, which returns `Math.Round(price * ratePercent / 100, 2)`.

1. **Target (done):** the adapter must implement `ITaxCalculatorAdapter`, so it needs `Name` and `GetTax(decimal amount)`.
2. **Adaptee call (done):** `GetTax(amount)` must call `Vat(amount, 13m)`.
3. **Your turn:** write the classes `TaxSathi` and `TaxSathiAdapter` for Program 4.2, and state what the new line of output would be if the adapter is added to the list, with `Name` "TaxSathi adapter".
:::

### Factory
The adapters must be created somewhere. Who decides *which* adapter class to create, and reads the shop's settings to find out? If `Sale` does it, `Sale` is coupled to every adapter class and to the settings file, which lowers its cohesion. If `Register` does it, the same problem moves to `Register`. No domain class is a natural home for this job.

**Problem.** Who should be responsible for creating objects when there are special considerations, such as complex creation logic, a wish to separate the creation responsibilities for better cohesion, and so on?

**Solution.** Create a Pure Fabrication object called a **Factory** that handles the creation.

::: definition
A **Factory** (Larman's *simple* or *concrete* factory) is an object whose only job is to create other objects, hiding the choice of class and the creation logic from its clients.
:::

For the POS, Larman's factory is called `ServicesFactory`; it creates the adapters for outside services (tax, accounting, inventory). It reads a setting such as `TaxCalculator = SajiloVat` and creates the matching adapter. Changing the tax product then means changing one setting, not recompiling `Sale`.

Benefits: creation logic in one place (High Cohesion), clients that know only the interface (Low Coupling), and object reuse hidden inside.

### Singleton
Now a new question: the `ServicesFactory` itself must be created, and many classes in different layers need it. Should every class receive a factory object as a parameter? That is clumsy. We want *exactly one* factory, reachable from anywhere.

**Problem.** Exactly one instance of a class is allowed: it is a "singleton". Objects need a global and single point of access to it.

**Solution.** Define a static method (in C#, a static property) of the class that returns the single instance.

::: definition
The **Singleton** pattern makes a class responsible for keeping its only instance: the constructor is private, and a static member (`Instance`) gives every caller the same object.
:::

Larman marks a singleton class in a UML diagram with a small `1` in the top right corner of its box. Program 4.3 combines Factory and Singleton exactly as Larman's POS design does.

```csharp
// Program 4.3 — Singleton ServicesFactory that creates the configured adapter (Factory)
ServicesFactory f1 = ServicesFactory.Instance;
ServicesFactory f2 = ServicesFactory.Instance;
Console.WriteLine($"Same factory object:  {ReferenceEquals(f1, f2)}");

ITaxCalculatorAdapter a1 = f1.GetTaxCalculatorAdapter();
ITaxCalculatorAdapter a2 = f2.GetTaxCalculatorAdapter();
Console.WriteLine($"Adapter in use:       {a1.Name}");
Console.WriteLine($"Same adapter object:  {ReferenceEquals(a1, a2)}");
Console.WriteLine($"Tax on NPR 725.00 =   NPR {a1.GetTax(725.00m):F2}");
// var f3 = new ServicesFactory();   // compile error CS0122: the constructor is private

public sealed class ServicesFactory
{
    public static ServicesFactory Instance { get; } = new();   // Singleton: the one instance
    private ServicesFactory() { }                               // no other class can call new

    private ITaxCalculatorAdapter? taxAdapter;

    // Factory: the only place that knows which adapter class to create
    public ITaxCalculatorAdapter GetTaxCalculatorAdapter() =>
        taxAdapter ??= PosSettings.TaxCalculator switch         // create once, then reuse
        {
            "HimalTaxPro" => new HimalTaxProAdapter(new HimalTaxPro()),
            "SajiloVat" => new SajiloVatAdapter(new SajiloVat()),
            var other => throw new InvalidOperationException($"unknown tax calculator '{other}'."),
        };
}

public static class PosSettings   // stands in for a setting read from appsettings.json
{
    public static string TaxCalculator { get; } = "SajiloVat";
}

// paste ITaxCalculatorAdapter, HimalTaxPro, SajiloVat, HimalTaxProAdapter and SajiloVatAdapter here from Program 4.2
```

Output:

```text
Same factory object:  True
Adapter in use:       SajiloVat adapter
Same adapter object:  True
Tax on NPR 725.00 =   NPR 94.25
```

Read the output line by line:

- `Same factory object: True`. Two calls to `ServicesFactory.Instance` return the *same* object. The constructor is `private`, so no other class can make a second one: remove the `//` before `var f3 = new ServicesFactory();` and the compiler stops with error CS0122.
- `Adapter in use: SajiloVat adapter`. The factory read the setting and chose the class. No other class mentions `SajiloVatAdapter`.
- `Same adapter object: True`. The `??=` operator creates the adapter on the first call and returns the stored one afterwards, so the whole POS shares one adapter.

**Contraindications of Singleton.** A singleton is a *global* object, and globals have costs: any class can reach it, so hidden dependencies grow; and unit tests cannot easily replace it with a test version. Use it for things that truly must be one, such as a factory or a connection to the store's one receipt printer, not as a convenient way to avoid passing parameters.

### Factory versus GoF Factory Method
Students often mix up Larman's Factory with the GoF pattern **Factory Method**. They are different patterns.

::: definition
The **Factory Method** pattern (GoF) defines an operation for creating an object in a superclass, but lets each subclass decide which class to instantiate by overriding that operation.
:::

Program 4.4 shows it. `Checkout` has a fixed algorithm, `TakePayment`, which needs a `Payment` but does not know which kind. The abstract method `CreatePayment` is the *factory method*; each subclass overrides it.

```csharp
// Program 4.4 — GoF Factory Method: each subclass decides which Payment to create
List<Checkout> counters = [new CashCheckout(), new WalletCheckout()];

foreach (Checkout counter in counters)
    Console.WriteLine(counter.TakePayment(819.25m));

public abstract class Payment
{
    public decimal Amount { get; }
    protected Payment(decimal amount) => Amount = amount;
    public abstract string Describe();
}

public class CashPayment : Payment
{
    public CashPayment(decimal amount) : base(amount) { }
    public override string Describe() => $"cash payment of NPR {Amount:F2}";
}

public class WalletPayment : Payment
{
    public WalletPayment(decimal amount) : base(amount) { }
    public override string Describe() => $"wallet payment of NPR {Amount:F2} (QR code shown)";
}

public abstract class Checkout
{
    public string TakePayment(decimal amount)          // the fixed steps, written once
    {
        Payment payment = CreatePayment(amount);        // calls the factory method
        return $"{GetType().Name}: {payment.Describe()}";
    }

    protected abstract Payment CreatePayment(decimal amount);   // the factory method
}

public class CashCheckout : Checkout
{
    protected override Payment CreatePayment(decimal amount) => new CashPayment(amount);
}

public class WalletCheckout : Checkout
{
    protected override Payment CreatePayment(decimal amount) => new WalletPayment(amount);
}
```

Output:

```text
CashCheckout: cash payment of NPR 819.25
WalletCheckout: wallet payment of NPR 819.25 (QR code shown)
```

The same call, `TakePayment(819.25m)`, creates a `CashPayment` in one counter and a `WalletPayment` in the other. The choice is made by *inheritance* (which subclass you have), not by a setting.

| Criterion | Factory (Larman's simple/concrete factory) | Factory Method (GoF) |
|---|---|---|
| Where creation lives | In a separate object, e.g. `ServicesFactory` | In an overridable method of the class that needs the object |
| How the class is chosen | Logic inside the factory (a setting, a `switch`, reflection) | By which subclass overrides the method |
| Relationship used | Delegation to another object | Inheritance |
| GRASP basis | Pure Fabrication | Polymorphism |
| POS example | `ServicesFactory.GetTaxCalculatorAdapter()` | `Checkout.CreatePayment()` in `CashCheckout`, `WalletCheckout` |
| In the GoF book? | No: a simplification of GoF Abstract Factory | Yes |

### Observer
The cashier's screen shows the running total. So does the **customer pole display**, the small screen facing the customer. Next month the shop wants a loyalty panel that shows points earned as the total grows. Each display must update when the sale total changes. If `Sale` calls `screen.Show(total)` directly, `Sale` (a domain object) becomes coupled to UI classes, and every new display means editing `Sale`. That breaks the layering of Figure 4.4.

**Problem.** Different kinds of subscriber objects are interested in the state changes or events of a publisher object, and each wants to react in its own way when the publisher generates an event. The publisher wants low coupling to the subscribers.

**Solution.** Define a **subscriber** (or **listener**) interface. Subscribers implement it. The publisher lets subscribers register their interest, and notifies each registered subscriber when the event happens.

::: definition
The **Observer** pattern (also called **Publish-Subscribe**) lets a **subject** (publisher) keep a list of **observers** (subscribers) that implement a common interface, and notify all of them when its state changes, without knowing their concrete classes.
:::

```mermaid
%% caption: Figure 4.10 — Observer: Sale publishes, displays subscribe
classDiagram
  class IPropertyListener {
    <<interface>>
    +OnPropertyEvent(source, name, value)
  }
  class Sale {
    -listeners: List~IPropertyListener~
    +AddPropertyListener(l)
    +RemovePropertyListener(l)
    -PublishPropertyEvent(name, value)
  }
  class CashierScreen {
    +OnPropertyEvent(source, name, value)
  }
  class CustomerPoleDisplay {
    +OnPropertyEvent(source, name, value)
  }
  Sale --> "*" IPropertyListener : notifies
  IPropertyListener <|.. CashierScreen
  IPropertyListener <|.. CustomerPoleDisplay
```

`Sale` depends only on the interface `IPropertyListener`, which lives in the domain layer. The display classes live in the UI layer and implement it. So the domain layer still does not know the UI layer: the *dependency* points from UI to domain, while the *messages* flow from domain to UI. Larman's names are the same: `PropertyListener`, `onPropertyEvent`, and the event name `"sale.total"`.

```mermaid
%% caption: Figure 4.11 — Observer at run time: one change, many notifications
sequenceDiagram
  participant S as :Sale
  participant C as :CashierScreen
  participant P as :CustomerPoleDisplay
  Note over S: MakeLineItem(...) changes the total
  S->>S: PublishPropertyEvent("sale.total", total)
  loop each listener
    S->>C: OnPropertyEvent(sale, "sale.total", total)
    S->>P: OnPropertyEvent(sale, "sale.total", total)
  end
```

```csharp
// Program 4.5 — Observer: displays are told when the sale total changes
var sale = new Sale();
var screen = new CashierScreen();
var pole = new CustomerPoleDisplay();
sale.AddPropertyListener(screen);       // both observers subscribe
sale.AddPropertyListener(pole);

sale.MakeLineItem(new ProductDescription(1003, "Biscuits", 45m), 3);
sale.MakeLineItem(new ProductDescription(1005, "Toothpaste", 150m), 2);
sale.RemovePropertyListener(pole);      // the pole display unsubscribes
sale.MakeLineItem(new ProductDescription(1004, "Cooking oil 1 L", 290m), 1);

public interface IPropertyListener      // the Observer interface
{
    void OnPropertyEvent(object source, string name, decimal value);
}

public class Sale                       // the Subject (publisher)
{
    private readonly List<SalesLineItem> lineItems = new();
    private readonly List<IPropertyListener> listeners = new();

    public void AddPropertyListener(IPropertyListener l) => listeners.Add(l);
    public void RemovePropertyListener(IPropertyListener l) => listeners.Remove(l);

    public decimal Total
    {
        get
        {
            decimal subtotal = lineItems.Sum(item => item.Subtotal);
            return subtotal + Math.Round(subtotal * 0.13m, 2);
        }
    }

    public void MakeLineItem(ProductDescription product, int quantity)
    {
        lineItems.Add(new SalesLineItem(product, quantity));
        PublishPropertyEvent("sale.total", Total);   // the total changed: tell everyone
    }

    private void PublishPropertyEvent(string name, decimal value)
    {
        foreach (IPropertyListener l in listeners)
            l.OnPropertyEvent(this, name, value);    // Sale knows only the interface
    }
}

public class CashierScreen : IPropertyListener          // a concrete Observer
{
    public void OnPropertyEvent(object source, string name, decimal value)
    {
        if (name == "sale.total")
            Console.WriteLine($"[Cashier screen] Total: NPR {value:F2}");
    }
}

public class CustomerPoleDisplay : IPropertyListener    // another concrete Observer
{
    public void OnPropertyEvent(object source, string name, decimal value)
    {
        if (name == "sale.total")
            Console.WriteLine($"[Pole display]   TOTAL {value,10:F2}");
    }
}

// paste ProductDescription and SalesLineItem here from Program 4.1
```

Output:

```text
[Cashier screen] Total: NPR 152.55
[Pole display]   TOTAL     152.55
[Cashier screen] Total: NPR 491.55
[Pole display]   TOTAL     491.55
[Cashier screen] Total: NPR 819.25
```

Trace the output. After 3 biscuits the subtotal is 3 × 45 = NPR 135, plus 13% VAT (NPR 17.55), so both displays show NPR 152.55. After 2 toothpastes the subtotal is 135 + 300 = NPR 435, VAT NPR 56.55, total NPR 491.55. Then the pole display *unsubscribes*, so after the cooking oil only the cashier screen hears the new total, NPR 819.25. `Sale` did not change at all when the pole display came and went; adding the loyalty panel would mean one new class and one `AddPropertyListener` call.

C# builds Observer into the language as `event` (`+=` subscribes, `-=` unsubscribes); we wrote the interface by hand to show the pattern.

::: {.interactive file="observer-sale-total.html"}
Subscribe the cashier screen and the pole display, then add 3 biscuits and 2 toothpastes. Predict what each display shows. Now unsubscribe the pole display and subscribe the loyalty panel (1 point per NPR 100 of total), and add 1 cooking oil. Predict all three displays before you press the button.
:::

**Contraindications of Observer.** A subscriber that is never removed stays in the publisher's list and is kept in memory (a common leak in long-running programs). Subscribers should not depend on the order in which they are notified. And a subscriber that changes the publisher inside `OnPropertyEvent` can cause an endless chain of events.

### The four GoF patterns side by side

| Pattern | Problem in one line | Solution in one line | POS use | GRASP basis |
|---|---|---|---|---|
| Adapter | Outside components have different interfaces | Wrap each in an adapter that implements our interface | `HimalTaxProAdapter`, `SajiloVatAdapter` | Polymorphism, Indirection, Protected Variations |
| Factory | Creation is complex or would lower cohesion | Put creation in a separate fabricated object | `ServicesFactory` creates adapters | Pure Fabrication |
| Singleton | Exactly one instance, reachable from anywhere | Private constructor plus static `Instance` | `ServicesFactory.Instance` | (global visibility, topic 4.3) |
| Observer | Many kinds of objects must react to a change, with low coupling | Subscribers implement a listener interface and register with the publisher | Displays observe `Sale` total | Polymorphism, Indirection, Protected Variations |

::: misconception
**"Use as many patterns as possible; patterns make a design good."** Every pattern adds classes. An adapter for a tax product the shop will never change is extra code with no benefit. Use a pattern when its *problem* is really present.

**"Singleton is just a global variable with a nice name."** It shares the dangers of globals, which is why it should be rare. But it also guarantees exactly one instance and controls how it is created, which a plain global variable does not.

**"Observer means the publisher calls the screen."** The publisher calls an *interface*; it never names `CashierScreen`. If your `Sale` code contains the name of a UI class, it is not Observer.
:::

::: keyidea
GRASP decides who does each job (Expert for knowledge, Creator for creation, Controller for system operations, judged by Low Coupling and High Cohesion); GoF patterns such as Adapter, Factory, Singleton and Observer are proven designs built on the same principles.
:::

::: check
1. In Program 4.1, `Register.MakePayment` only calls `CurrentSale.MakePayment`. Which two GRASP patterns justify this design, and what would be worse if `Register` created the `Payment` itself?
2. The shop wants to accept payment through two wallet companies, each with its own gateway API. Which GoF pattern(s) would you use, and how many new classes would you write?
3. A student makes `Sale` call `cashierScreen.ShowTotal(total)` directly. Name the problem and the pattern that fixes it.
:::

## 4.3 Designing for visibility
In Figure 4.8, `Register` sends `GetProductDescription(1003)` to `ProductCatalog`. That arrow is easy to draw. But in C#, a call `catalog.GetProductDescription(1003)` only compiles if the code in `Register` has a variable named `catalog` that refers to the catalog object. Where does that reference come from? If no one gave it to `Register`, the beautiful diagram cannot be coded. Designing for visibility checks every arrow.

::: definition
**Visibility** is the ability of one object to see, or have a reference to, another object. For object A to send a message to object B, B must be visible to A.
:::

In plain words: you can only talk to someone whose phone number you have. Visibility asks "how did A get B's number, and for how long does A keep it?" (This is a different idea from the `public`/`private` *visibility markers* of UML attributes, which control access to members.)

### The four kinds of visibility
Larman names four ways in which B can be visible to A.

| Kind | How A gets the reference | How long it lasts | POS example | C# form |
|---|---|---|---|---|
| **Attribute visibility** | B is an attribute (field) of A | As long as A and B exist: permanent | `Register` sees `ProductCatalog` | `private readonly ProductCatalog catalog;` |
| **Parameter visibility** | B is a parameter of a method of A | Only while that method runs | `Sale.MakeLineItem(desc, quantity)` sees the `ProductDescription` | `void MakeLineItem(ProductDescription desc, int qty)` |
| **Local visibility** | B is a local variable in a method of A (often the return value of a call) | Only while that method runs | `Register.EnterItem` gets the description from the catalog | `ProductDescription desc = catalog.GetProductDescription(itemID);` |
| **Global visibility** | B is globally reachable | As long as the program runs | Any class can reach `ServicesFactory` | `ServicesFactory.Instance` (Singleton) |

Attribute visibility is the most common in OO designs because objects usually have long-lived relationships. Parameter and local visibility are short-lived, but are often **turned into** attribute visibility: when a constructor stores its parameter in a field, the temporary visibility becomes permanent. Global visibility is the least desirable, for the reasons given under Singleton; the preferred way to get global visibility in OO code is the Singleton pattern, not a public static variable.

```mermaid
%% caption: Figure 4.12 — The four kinds of visibility in EnterItem
sequenceDiagram
  participant R as :Register
  participant C as :ProductCatalog
  participant S as :Sale
  participant L as :SalesLineItem
  participant G as Store.Instance
  Note over R,C: attribute: Register holds a catalog field
  R->>C: desc = GetProductDescription(itemID)
  Note over R: local: desc lives only in EnterItem
  R->>S: MakeLineItem(desc, quantity)
  Note over S: parameter: Sale sees desc only in this call
  S->>L: create(desc, quantity)
  Note over L: parameter becomes attribute: line stores desc
  R->>G: Name
  Note over R,G: global: reached through a Singleton
```

Program 4.6 puts all four into one small design, with a comment at each place.

```csharp
// Program 4.6 — The four kinds of visibility in one small design
var register = new Register(new ProductCatalog());
register.MakeNewSale();
register.EnterItem(1002, 2);   // bathing soap
register.EnterItem(1001, 5);   // instant noodles
Console.WriteLine($"{Store.Instance.Name}: {register.ItemCount} lines, subtotal NPR {register.Subtotal:F2}");

public sealed class Store                    // a Singleton, so it is globally visible
{
    public static Store Instance { get; } = new();
    private Store() { }
    public string Name => "Sagarmatha Mart";
}

public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();   // attribute visibility: Sale -> SalesLineItem

    public void MakeLineItem(ProductDescription desc, int quantity)
    {
        // parameter visibility: Sale -> ProductDescription (desc), only inside this method
        lineItems.Add(new SalesLineItem(desc, quantity));    // the line item stores it: attribute visibility
    }

    public int ItemCount => lineItems.Count;
    public decimal Subtotal => lineItems.Sum(item => item.Subtotal);
}

public class Register
{
    private readonly ProductCatalog catalog;   // attribute visibility: Register -> ProductCatalog
    private Sale? currentSale;                 // attribute visibility: Register -> Sale

    public Register(ProductCatalog catalog) => this.catalog = catalog;   // parameter -> attribute

    private Sale CurrentSale => currentSale ?? throw new InvalidOperationException("no sale in progress.");

    public void MakeNewSale() => currentSale = new Sale();

    public void EnterItem(int itemId, int quantity)
    {
        ProductDescription desc = catalog.GetProductDescription(itemId);   // local visibility: Register -> ProductDescription
        CurrentSale.MakeLineItem(desc, quantity);                         // passed on: parameter visibility for Sale
        Console.WriteLine($"{Store.Instance.Name} | {desc.Description} x {quantity}");   // global visibility: Register -> Store
    }

    public int ItemCount => CurrentSale.ItemCount;
    public decimal Subtotal => CurrentSale.Subtotal;
}

// paste ProductDescription, SalesLineItem and ProductCatalog here from Program 4.1
```

Output:

```text
Sagarmatha Mart | Bathing soap x 2
Sagarmatha Mart | Instant noodles x 5
Sagarmatha Mart: 2 lines, subtotal NPR 245.00
```

The sale is 2 bathing soaps (2 × 60 = NPR 120) and 5 instant noodles (5 × 25 = NPR 125), so the subtotal is NPR 245.00 in 2 lines. Notice the line `public Register(ProductCatalog catalog) => this.catalog = catalog;`: the catalog arrives as a *parameter* of the constructor and is stored as an *attribute*. This is how `Register` got the catalog's "phone number" in the first place; someone (here the top-level code; in a real POS a start-up class) created both objects and connected them.

::: {.example title="Checking visibility for MakePayment in Program 4.1"}
The design says: `Register` sends `MakePayment(amount)` to `Sale`; `Sale` creates a `Payment`; later `Sale` reads `payment.Amount` to compute the balance. Check each message.

1. **`Register` → `Sale`.** `Register` has the field `currentSale`, set in `MakeNewSale`. *Attribute visibility.* ✔
2. **`Sale` → new `Payment`.** `Sale` calls `new Payment(amount)`. Creating an object needs only visibility to its *class*, which every class in the program has. The new object is stored in the field `payment`. From now on: *attribute visibility* from `Sale` to `Payment`. ✔
3. **`Sale` → `Payment` for `Balance`.** `Balance` reads `Tendered`, which reads `payment?.Amount`: the field again. *Attribute visibility.* ✔
4. **What would fail?** Suppose `Register` had created the `Payment` in a local variable and *not* passed it to `Sale`. Then `Sale` would have no reference to it, and `Balance` could not be written. The visibility check finds this design bug before coding.
:::

::: {.try title="Visibility in the Observer program"}
Look at Program 4.5. Name the kind of visibility used in each case.

1. `Sale` sees each listener when it calls `l.OnPropertyEvent(...)` inside `PublishPropertyEvent` (done): the loop variable `l` is a local variable, but it comes from the field `listeners`, so `Sale` has *attribute visibility* to its listeners (through the list); `l` is just a local name for one of them.
2. **Your turn:** what visibility does `Sale` have to a listener inside `AddPropertyListener(IPropertyListener l)`, and what does that method turn it into?
3. **Your turn:** what visibility does `CashierScreen` have to the `Sale` inside `OnPropertyEvent`?
:::

::: misconception
**"Visibility means public or private."** In this topic, visibility means *having a reference* to another object at run time. A public method on an object you have no reference to is still unreachable.

**"Make everything global, then visibility is never a problem."** Global visibility hides dependencies and makes testing hard. Prefer attribute visibility set up through constructors, and keep global access for true singletons.
:::

::: keyidea
Every message in a design needs a reference from sender to receiver: by attribute (long-lived), parameter or local variable (short-lived), or global access (rare, usually a Singleton).
:::

::: check
1. In Program 4.6, which kind of visibility does `SalesLineItem` have to its `ProductDescription`, and how did it get it?
2. Why is attribute visibility the most common kind in object-oriented designs?
3. A designer draws `Sale` sending a message to `ProductCatalog`, but `Sale` has no field, parameter or local variable of that type. Suggest two ways to fix the design.
:::

## 4.4 Class responsibilities and collaborator (CRC) design
The interaction diagrams of topic 4.2 take time to draw, and only one person holds the pen. Is there a faster way for a team of four to try out a design in the first hour, argue about it, and throw away the bad ideas cheaply? Yes: index cards and role-play.

::: definition
A **CRC card** is an index card for one class, divided into three areas: the **Class** name at the top, its **Responsibilities** on the left, and its **Collaborators** (the other classes it works with to carry out those responsibilities) on the right.

**CRC design** is designing by writing one card per candidate class and acting out scenarios with the cards to test and improve the responsibilities.
:::

CRC cards were introduced by Kent Beck and Ward Cunningham in 1989 as a way to teach object-oriented thinking. They fit responsibility-driven design exactly: a card has no room for attributes, types or method signatures, only for *what the class knows and does* and *whom it needs*.

### The layout of a card
A real card is a small index card (about 4 × 6 inches, close to A6 size). Here is the card for `Sale`, drawn as a table:

| **Sale** | |
|---|---|
| *Responsibilities* | *Collaborators* |
| Know its line items | SalesLineItem |
| Create line items | SalesLineItem, ProductDescription |
| Know its total (subtotal, VAT) | SalesLineItem, ITaxCalculatorAdapter |
| Create and record its payment | Payment |
| Know the balance (change) | Payment |
| Tell listeners when the total changes | IPropertyListener |

The small size is deliberate: if responsibilities do not fit on a card, the class is doing too much (low cohesion). Some teams write a superclass and subclasses on the back of the card.

### Running a CRC session
1. **Choose a scenario** from a use case, such as the main success scenario of Process Sale.
2. **Brainstorm candidate classes** from the domain model and write one card for each.
3. **Role-play the scenario.** Each team member holds some cards. When a request arrives, the person holding the responsible card says what it does; if it needs help, they "send a message" by handing the request to the holder of a collaborator card. Many teams *lift* a card while it is active, so everyone sees which object is working.
4. **Fix problems as they appear.** If no card can do a job, add the responsibility to the best card (use GRASP to choose) or create a new card. If a card is overloaded, split it.
5. **Repeat** with other scenarios (an invalid item ID, a cancelled sale, a wallet payment).
6. **Record the result** as interaction diagrams and a design class diagram.

```mermaid
%% caption: Figure 4.13 — A CRC role-play for EnterItem: cards hand the request along
flowchart LR
  U((Cashier)) -- "enter item 1003 × 3" --> R[Register card]
  R -- "find 1003" --> C[ProductCatalog card]
  C -- "ProductDescription" --> R
  R -- "make line item" --> S[Sale card]
  S -- "create" --> L[SalesLineItem card]
```

::: {.example title="A CRC session for Process Sale"}
Four students, Asha, Bikash, Chandani and Dipesh, role-play the main scenario with six cards.

1. **Cards written.** Asha holds Register; Bikash holds ProductCatalog and ProductDescription; Chandani holds Sale; Dipesh holds SalesLineItem and Payment.
2. **"Start a new sale."** Asha (Register) says: "I record sales, so I create a Sale" (Creator). She writes *Create a new Sale* on her card, with Sale as collaborator.
3. **"Enter item 1003 × 3."** Asha says: "I don't know prices." She hands the request to Bikash, who reads the description of biscuits, NPR 45, from his ProductDescription card. Asha passes it to Chandani: "make a line item". Chandani (Sale) writes *Create line items*, and Dipesh writes *Know my subtotal* on SalesLineItem: 3 × 45 = NPR 135.
4. **"What is the total?"** Chandani says she knows the lines, so she asks each line for its subtotal (Expert). Nobody holds a card for tax. The group agrees that VAT rules may change, so they add a card **ITaxCalculatorAdapter** (Adapter, Protected Variations).
5. **"Pay NPR 1000."** Asha first says "I'll create the Payment". Dipesh points out that then both Register and Sale would need Payment as a collaborator. They move the job to Sale (Low Coupling), and Asha's card stays short (High Cohesion).
6. **Result.** Six cards became seven, one responsibility (creating the Payment) moved from Register to Sale, and the group has a design to draw as sequence diagrams.
:::

| Criterion | CRC cards | Interaction diagrams |
|---|---|---|
| Speed | Very fast; cards are cheap to rewrite | Slower to draw and change |
| Detail | Responsibilities and collaborators only | Exact messages, parameters, order |
| Team use | Whole team at once, physical role-play | Usually one person draws |
| Order of messages | Shown only by the role-play, not recorded | Recorded precisely |
| Best moment | Early, exploring a design | After the idea is chosen, before coding |
| Output | A rough design and shared understanding | A design document for coding |

::: {.try title="CRC cards for Handle Returns"}
Sagarmatha Mart adds the use case *Handle Returns*: a customer brings back a damaged item with its receipt, and gets a refund.

1. **Candidate classes (done):** Register, Sale, ProductCatalog, a new **ReturnLineItem** (item returned, quantity, reason), and a new **Refund** (amount paid back).
2. **First responsibility (done):** Register: *receive the return request (Controller)*, collaborators Sale, ProductCatalog.
3. **Your turn:** write the cards for ReturnLineItem and Refund, with at least two responsibilities and their collaborators each, and say which class should create a ReturnLineItem and why.
:::

::: misconception
**"CRC cards are a UML diagram."** They are not part of UML. They are an informal thinking and team tool; the results are recorded in UML afterwards.

**"Each responsibility on a card is one method."** A responsibility can need several methods, and some methods serve several responsibilities. Cards work at the level of responsibilities.
:::

::: keyidea
A CRC card lists one class's responsibilities and collaborators; role-playing scenarios with the cards is a fast, team-friendly way to discover and test a design before drawing it.
:::

::: check
1. During a role-play, one card has eleven responsibilities and nine collaborators. What does this tell you, and what should the team do?
2. Why do CRC cards have no space for attributes and method signatures?
3. Give one advantage of CRC cards over sequence diagrams, and one advantage of sequence diagrams over CRC cards.
:::

## 4.5 UML state diagrams and modeling
A cashier at Sagarmatha Mart presses *Pay* before scanning anything. Another tries to add an item to a sale that the customer has already paid for. A third cancels a sale that is already paid. Each of these must be refused. The rules are about *order*: what may happen *when*. A class diagram cannot show them, and an interaction diagram shows only one scenario. A state diagram shows all of them on one page.

::: definition
A **UML state machine diagram** (state diagram) shows the life of one object (or of a use case): the **states** it can be in, the **events** it reacts to, and the **transitions** that move it from state to state.

A **state** is a condition of an object at a moment in time, between events, such as *AwaitingPayment*.

An **event** is a significant occurrence that can trigger a transition, such as `EndSale` or `MakePayment(amount)`.

A **transition** is a change from one state to another when an event occurs. It may have a **guard**, a condition in square brackets that must be true for the transition to fire, and an **action**, written after a slash, that runs when it fires.
:::

In plain words: the object is like a ticket at a bus counter. It is *Booked*, then *Paid*, then *Used* or *Cancelled*. Some actions are allowed only in some states: you cannot use a ticket that is only booked.

### Notation

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Initial pseudostate | ![Initial pseudostate](notation/st_initial.png){width=1.55in} | Small filled circle | Where the object's life starts |
| State | ![State](notation/st_state.png){width=1.55in} | Rounded rectangle with a name | A condition the object stays in for a while |
| Final state | ![Final state](notation/st_final.png){width=1.55in} | Filled circle inside a ring (bull's-eye) | The object's life (in this machine) is over |
| Transition | ![Transition](notation/st_transition.png){width=1.55in} | Arrow labelled `event [guard] / action` | Move to the target state when the event occurs and the guard is true |
| Self-transition | ![Self-transition](notation/st_self.png){width=1.55in} | Arrow from a state back to itself | The event is handled, but the state stays the same |
| Internal activities | ![Internal activities](notation/st_internal.png){width=1.55in} | `entry /`, `do /`, `exit /` lines inside the state box | Work done on entering, while in, or on leaving the state |
| Composite state | ![Composite state](notation/st_composite.png){width=1.55in} | A state box containing a smaller state machine | Substates that share outgoing transitions |

All three parts of a transition label are optional. `MakePayment(amount) [amount >= total] / record payment` reads: "when `MakePayment` arrives, *if* the amount covers the total, record the payment and move".

### Which objects need a state diagram?
Larman divides objects into two kinds:

- **State-independent** objects respond the same way to an event whatever has happened before. `ProductDescription.Price` always returns the price. No state diagram is needed.
- **State-dependent** objects respond *differently* depending on their history. `Sale.EnterItem` is fine before the sale ends and wrong after it. Draw a state diagram for these.

Good candidates in business systems are few: objects with a clear life cycle (a sale, an order, a card payment), devices (a register, a receipt printer), and **use cases** themselves, because a state machine for Process Sale shows the legal order of the system operations from Unit 3's SSD.

### The Sale state machine
Unit 2 sketched this machine (Figure 2.9) with the same states and events; here it is completed with guards and actions. Rules: a new sale accepts items. When the cashier ends the sale (it must have at least one item), it waits for payment. A payment that covers the total completes it. Before payment, the sale may be cancelled. A paid or cancelled sale accepts nothing more.

```mermaid
%% caption: Figure 4.14 — State machine diagram for Sale
stateDiagram-v2
  [*] --> EnteringItems : MakeNewSale
  EnteringItems --> EnteringItems : EnterItem(itemID, quantity) / add line item
  EnteringItems --> AwaitingPayment : EndSale [items > 0]
  AwaitingPayment --> Paid : MakePayment(amount) [amount >= total] / record payment
  EnteringItems --> Cancelled : Cancel
  AwaitingPayment --> Cancelled : Cancel
  Paid --> [*]
  Cancelled --> [*]
```

In Figure 4.14, `EnterItem` is a self-transition: the sale stays in *EnteringItems* and adds a line. `MakePayment` with too little money has a false guard, so nothing happens and the sale stays in *AwaitingPayment*. Events that have no arrow from the current state (such as `EnterItem` in *AwaitingPayment*) are not allowed. The final state is a bull's-eye: a filled circle inside a ring. Event names match the system operations of the Unit 3 SSD.

The same machine as a **state-transition table** (rows: states; columns: events; "—" means not allowed):

| State \\ Event | EnterItem | EndSale | MakePayment(amount) | Cancel |
|---|---|---|---|---|
| EnteringItems | EnteringItems (add line) | AwaitingPayment if items > 0 | — | Cancelled |
| AwaitingPayment | — | — | Paid if amount ≥ total | Cancelled |
| Paid | — | — | — | — |
| Cancelled | — | — | — | — |

### From state diagram to code
A state diagram maps directly to code: an `enum` for the states, a field for the current state, and in each event method a check that the event is allowed in the current state, a check of the guard, the action, and an assignment of the new state. Program 4.7 does this for Figure 4.14 and fires a series of events, some legal and some not.

```csharp
// Program 4.7 — The Sale state machine in code
var biscuits = new ProductDescription(1003, "Biscuits", 45m);
var sale = new Sale();
Console.WriteLine($"MakeNewSale()      -> {sale.State}");

Fire("EnterItem(1003, 3)", () => sale.EnterItem(biscuits, 3));
Fire("MakePayment(200)", () => sale.MakePayment(200m));    // too early
Fire("EndSale()", () => sale.EndSale());
Fire("EnterItem(1003, 1)", () => sale.EnterItem(biscuits, 1));   // too late
Fire("MakePayment(100)", () => sale.MakePayment(100m));    // guard false
Fire("MakePayment(200)", () => sale.MakePayment(200m));    // guard true
Fire("Cancel()", () => sale.Cancel());                      // Paid is final

void Fire(string ev, Action action)
{
    try { action(); Console.WriteLine($"{ev,-18} -> {sale.State}"); }
    catch (InvalidOperationException ex) { Console.WriteLine($"{ev,-18} -> rejected: {ex.Message}"); }
}

public enum SaleState { EnteringItems, AwaitingPayment, Paid, Cancelled }

public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();
    private Payment? payment;                                                 // set by the action
    public SaleState State { get; private set; } = SaleState.EnteringItems;   // initial state
    public decimal Tendered => payment?.Amount ?? 0m;

    public decimal Total
    {
        get
        {
            decimal subtotal = lineItems.Sum(item => item.Subtotal);
            return subtotal + Math.Round(subtotal * 0.13m, 2);
        }
    }

    public void EnterItem(ProductDescription product, int quantity)
    {
        Require(SaleState.EnteringItems, "EnterItem");
        lineItems.Add(new SalesLineItem(product, quantity));          // self-transition
    }

    public void EndSale()
    {
        Require(SaleState.EnteringItems, "EndSale");
        if (lineItems.Count == 0)                                      // guard [at least one item]
            throw new InvalidOperationException("guard [items > 0] is false.");
        State = SaleState.AwaitingPayment;
    }

    public void MakePayment(decimal amount)
    {
        Require(SaleState.AwaitingPayment, "MakePayment");
        if (amount < Total)                                            // guard [amount >= total]
            throw new InvalidOperationException($"guard [amount >= total] is false ({amount:F2} < {Total:F2}).");
        payment = new Payment(amount);                                 // action: record payment
        State = SaleState.Paid;
    }

    public void Cancel()
    {
        if (State is SaleState.Paid or SaleState.Cancelled)
            throw new InvalidOperationException($"no Cancel transition from {State}.");
        State = SaleState.Cancelled;
    }

    private void Require(SaleState expected, string ev)
    {
        if (State != expected)
            throw new InvalidOperationException($"no {ev} transition from {State}.");
    }
}

// paste ProductDescription, SalesLineItem and Payment here from Program 4.1
```

Output:

```text
MakeNewSale()      -> EnteringItems
EnterItem(1003, 3) -> EnteringItems
MakePayment(200)   -> rejected: no MakePayment transition from EnteringItems.
EndSale()          -> AwaitingPayment
EnterItem(1003, 1) -> rejected: no EnterItem transition from AwaitingPayment.
MakePayment(100)   -> rejected: guard [amount >= total] is false (100.00 < 152.55).
MakePayment(200)   -> Paid
Cancel()           -> rejected: no Cancel transition from Paid.
```

Follow the output against Figure 4.14. The first `MakePayment(200)` arrives in *EnteringItems*, where the diagram has no `MakePayment` arrow, so it is rejected. After `EndSale()` the sale is in *AwaitingPayment*, so a late `EnterItem` is rejected. The total of 3 biscuits is 135 + 17.55 = NPR 152.55, so `MakePayment(100)` has a false guard (100 < 152.55) and the state does not change, while `MakePayment(200)` fires the transition to *Paid*. *Paid* has no outgoing transition except to the final state, so `Cancel()` is rejected. In UML, an event with no matching transition is simply ignored; Program 4.7 reports it with an exception so the cashier sees why nothing happened.

::: {.interactive file="sale-state-machine.html"}
Before you click anything, use Figure 4.14 to predict the final state and the number of rejected events for this sequence: EnterItem(1003, 3), EndSale, MakePayment(100), EnterItem(1001, 1), MakePayment(200), Cancel. Then run it on the page and compare. Next, start a fresh sale and press EndSale with no items: which part of the diagram stops it?
:::

### Composite states
When several states share the same transition, a **composite state** saves arrows. The `Register` is *Closed* until the cashier logs in; while *Open* it is either *Idle* or *ProcessingSale*. A power failure or a supervisor lock can happen in *either* substate, so one transition leaves the whole *Open* box (Figure 4.15).

```mermaid
%% caption: Figure 4.15 — Composite state: the substates of an open Register
stateDiagram-v2
  [*] --> Closed
  Closed --> Open : LogIn(cashierId)
  state Open {
    [*] --> Idle
    Idle --> ProcessingSale : MakeNewSale
    ProcessingSale --> Idle : sale paid or cancelled
  }
  Open --> Locked : SupervisorLock
  Locked --> Open : SupervisorUnlock
  Open --> Closed : LogOut [no sale in progress]
```

Without the composite state, `SupervisorLock` would need two arrows, one from *Idle* and one from *ProcessingSale*. The guard on `LogOut` stops a cashier from leaving in the middle of a sale. (A real lock would return the register to the substate it was in; UML has a *history* pseudostate, drawn as a circled H, for that.)

::: {.example title="Drawing a state diagram for a CardPayment"}
Rules from the card terminal's documentation: a card payment is created when the cashier chooses *Card*. It is sent to the **Payment Authorization Service** (the outside card system) for authorization, which approves or declines it. A declined payment can be retried once with the same card; a second decline ends it. An approved payment can be reversed (voided) the same day if the sale is cancelled.

1. **List the states** (conditions that last): *Created*, *Authorizing*, *Approved*, *Declined*, *Voided*.
2. **List the events**: `Submit`, `Approved`, `Declined`, `Retry`, `Void`, `SaleCompleted`, `Abandon`.
3. **Find the start and the ends.** Start: *Created*. An approved payment is finished when the sale completes (`SaleCompleted`); a voided payment is finished; a declined payment is finished after the second decline, or when the customer gives up (`Abandon`).
4. **Draw the transitions with guards.** The counter `attempts` starts at 0 when the payment is created. *Created* –Submit→ *Authorizing*; *Authorizing* –Approved→ *Approved*; *Authorizing* –Declined→ *Declined*; *Declined* –Retry→ *Authorizing* (allowed only if attempts < 2); *Approved* –Void [same day]→ *Voided*. Every arrow to the final state from a state that waits must also be labelled: *Approved* –SaleCompleted→ end; a second decline (attempts >= 2) → end; *Declined* –Abandon→ end.
5. **Check each rule against the diagram.** A third attempt is impossible: after the second decline `attempts < 2` is false, so the choice ends the payment. Voiding a declined payment is impossible because *Declined* has no `Void` arrow.
:::

```mermaid
%% caption: Figure 4.16 — State machine diagram for CardPayment
stateDiagram-v2
  [*] --> Created : / attempts = 0
  Created --> Authorizing : Submit / attempts = attempts + 1
  Authorizing --> Approved : Approved
  state afterDecline <<choice>>
  Authorizing --> afterDecline : Declined
  afterDecline --> Declined : [attempts < 2]
  afterDecline --> [*] : [attempts >= 2]
  Declined --> Authorizing : Retry / attempts = attempts + 1
  Approved --> Voided : Void [same day]
  Approved --> [*] : SaleCompleted
  Declined --> [*] : Abandon
  Voided --> [*]
```

An arrow with no event is a **completion transition**: it fires as soon as the state is entered (and its guard, if any, is true). So every arrow leaving a state that *waits* for something must name its event. Here *Declined* waits for `Retry` or `Abandon`. The diamond is a **choice** pseudostate: after a decline, the guards on its two outgoing arrows decide at once whether the payment may wait in *Declined* (`[attempts < 2]`) or ends (`[attempts >= 2]`). *Voided* waits for nothing, so its unlabelled arrow is correct.

::: {.try title="State diagram for a return"}
Draw the state diagram for a **ReturnRequest** in Handle Returns. Rules: a request is *Opened* when the cashier scans the receipt. Items are added to it. If the total refund is more than NPR 5,000 it needs a Supervisor's approval; otherwise it is refunded in cash at once. A Supervisor can approve or reject. A refunded or rejected request is finished.

1. **States (done):** *Opened*, *AwaitingApproval*, *Refunded*, *Rejected*.
2. **Events (done):** `AddItem`, `RequestRefund`, `Approve`, `Reject`.
3. **Your turn:** draw the transitions with guards (hint: `RequestRefund` leaves *Opened* by two different arrows), and the initial and final states.
:::

| Criterion | State machine diagram | Activity diagram (Unit 3) |
|---|---|---|
| Focus | One object (or use case) and its states | A process: steps and decisions |
| Nodes mean | Conditions that last (states) | Actions being done |
| Arrows mean | Changes caused by events | Flow from one action to the next |
| Good for | Life cycles, legal order of events | Business workflows, algorithms |
| POS example | Sale: EnteringItems → AwaitingPayment → Paid | Steps of Process Sale across cashier and system |

::: misconception
**"A state is something the object does."** States are *conditions*, usually named with adjectives or "-ing" phrases (*Paid*, *AwaitingPayment*). "Calculate total" is an action, not a state.

**"Every class needs a state diagram."** Only state-dependent classes do. Most classes (ProductDescription, ProductCatalog) behave the same whatever happened before.

**"A guard is an event."** The event triggers the transition; the guard is only checked at that moment. `[amount >= total]` alone does not make anything happen.
:::

::: keyidea
A state diagram shows the states of one state-dependent object, the events it accepts in each state, and the guarded transitions between them; it turns directly into an enum, a state field and checks in each method.
:::

::: check
1. In Figure 4.14, what happens if `EndSale` arrives when the sale has no line items? Which part of the label decides this?
2. Explain the difference between a self-transition and an event with no transition in the current state.
3. Name two objects in a college library system that are state-dependent, and give two states for each.
:::

## 4.6 UML interaction diagrams and modeling
You have already read many interaction diagrams in this unit: Figures 4.5, 4.6, 4.8 and 4.11. In Unit 3 you drew system sequence diagrams, where the whole POS was one black box, and a first design sequence diagram (Figure 3.16). Interaction diagrams are where design decisions are actually made: drawing the message `MakeLineItem` from `Register` to `Sale` *is* the decision that `Sale` creates line items. This topic teaches the notation properly, in its two forms.

::: definition
An **interaction diagram** shows how a set of objects collaborate by sending **messages** to carry out a behaviour, usually one system operation. UML has two common kinds:

- a **sequence diagram** arranges the objects in a row along the top and shows the messages in time order, from top to bottom;
- a **communication diagram** places the objects anywhere on the page, joins those that interact with **links**, and shows the order of messages with **sequence numbers**.
:::

In plain words: a sequence diagram is like a cricket scorecard, read from top to bottom in the order things happened; a communication diagram is like a map of who passes the ball to whom, with numbers saying in which order.

### Sequence diagram notation

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Lifeline box | ![Lifeline box](notation/sq_head.png){width=1.55in} | Rectangle at the top: `sale:Sale` or `:Sale` | One participant: an object (named or unnamed) of a class |
| Lifeline | ![Lifeline](notation/sq_lifeline.png){width=1.55in} | Dashed vertical line below the box | The object's life over time |
| Activation bar (execution specification) | ![Activation bar (execution specification)](notation/sq_activation.png){width=1.55in} | Thin rectangle on the lifeline | The object is busy running an operation |
| Synchronous message | ![Synchronous message](notation/sq_sync.png){width=1.55in} | Solid line, filled arrowhead, labelled `Name(args)` | A call; the sender waits for it to finish |
| Reply (return) | ![Reply (return)](notation/sq_reply.png){width=1.55in} | Dashed line, open arrowhead | Return of control, optionally with a value |
| Asynchronous message | ![Asynchronous message](notation/sq_async.png){width=1.55in} | Solid line, open (stick) arrowhead | The sender does not wait |
| Self message | ![Self message](notation/sq_self.png){width=1.55in} | Arrow from a lifeline back to itself | An object calls one of its own operations |
| Create message | ![Create message](notation/sq_create.png){width=1.55in} | Message to a new box, often labelled `create` | A new object is made at this point |
| Found message | ![Found message](notation/sq_found.png){width=1.55in} | Message from a filled dot (no sender shown) | The first message, from outside the diagram |
| Frame (combined fragment) | ![Frame (combined fragment)](notation/sq_alt.png){width=1.55in} | Box around messages, with an operator in a corner tab | `alt`, `opt`, `loop`, `par`, … (and the `ref` frame for an interaction use); next subsection |

A message can also be written `total = GetTotal()` to show that the return value is stored. A lifeline name `lineItems[i]:SalesLineItem` stands for one element of a collection, as in a loop.

```mermaid
%% caption: Figure 4.17 — Sequence diagram for EnterItem, with alt and loop frames
sequenceDiagram
  actor Cashier
  participant R as :Register
  participant C as :ProductCatalog
  participant S as :Sale
  participant L as sl:SalesLineItem
  participant LI as lineItems[i]:SalesLineItem
  Cashier->>R: EnterItem(itemID, quantity)
  activate R
  R->>C: desc = GetProductDescription(itemID)
  alt item found
    R->>S: MakeLineItem(desc, quantity)
    S->>L: create(desc, quantity)
    R->>S: total = GetTotal()
    loop each line item
      S->>LI: GetSubtotal()
    end
  else not found
    R-->>Cashier: error "unknown item"
  end
  deactivate R
```

Figure 4.17 shows the whole design of `EnterItem` (Program 4.1 plus a running total). The `alt` frame shows the two branches of an if-else; the `loop` frame sends `GetSubtotal()` to each element `lineItems[i]` of the sale's collection; the thin bar on `Register` shows when it is active. In Program 4.1 the not-found branch is an exception (Unit 5).

### Combined fragments (interaction frames)
Figure 4.17 used two frames, `alt` and `loop`. UML calls such a frame a **combined fragment**. Fragments let one sequence diagram show choices, repetition, early exits and parallel work, instead of drawing a separate diagram for every scenario.

::: definition
A **combined fragment** is a rectangle (frame) around part of a sequence diagram, with an **interaction operator** (`alt`, `opt`, `loop`, …) in a pentagon in its top-left corner. The frame is divided by dashed lines into one or more **interaction operands**; each operand may start with a **guard**, a condition in square brackets such as `[item found]`, and runs only if its guard is true.
:::

| Operator | Meaning | Guard syntax | Sagarmatha Mart example |
|---|---|---|---|
| `alt` | Alternatives (if–else): at most one operand runs, the one whose guard is true | `[item found]` … `[else]` on each operand | Item found: make a line item; else: show "unknown item" (Figure 4.17) |
| `opt` | Option (if, no else): the single operand runs or is skipped | `[loyalty card scanned]` | Add loyalty points only if a card is scanned |
| `loop` | Repeat the operand while the guard holds | `loop [for each line item]`; `loop(min, max)`, e.g. `loop(1, 3)` = at least 1, at most 3 times | Ask each line for `GetSubtotal()`; `loop(1, 3)` for up to three PIN tries |
| `break` | If the guard is true, run this operand **instead of the rest of the enclosing fragment**, then leave it | `[payment declined]` | A declined card stops `MakePayment`; the cashier asks for another payment |
| `par` | Operands run in parallel (any interleaving) | Usually none; operands separated by dashed lines | Print the receipt *and* update stock at the same time |
| `critical` | A critical region: its messages run without being interleaved with others | Usually none | Reduce stock of item 1003 when two counters sell the last packet |
| `ref` | Reference: "insert the interaction drawn in another diagram here". Strictly not a combined fragment but an *interaction use*, drawn with the same frame | Name of that diagram: `ref Authorize Card Payment` | Card authorization, drawn once and reused |
| `sd` | Not a fragment but the frame of the whole diagram, naming it | `sd Process Sale – MakePayment` | The outer frame of any figure in this topic |

UML also defines `neg` (invalid traces), `assert`, `strict`, `seq`, `ignore` and `consider`. They are rarely used and you need only know that they exist.

Figure 4.17a shows three operators in one card `MakePayment`. In UML each frame is a box with the operator in its corner; Mermaid draws the same box and writes the guard, in square brackets, next to the operator.

```mermaid
%% caption: Figure 4.17a — Combined fragments opt, break and par in a card MakePayment
sequenceDiagram
  actor Cashier
  participant R as :Register
  participant S as :Sale
  participant P as :CardPayment
  participant PAS as Payment Authorization Service
  participant PR as :ReceiptPrinter
  participant I as :Inventory
  Cashier->>R: MakePayment(amount)
  opt loyalty card scanned
    R->>S: AddLoyaltyPoints(cardNo)
  end
  R->>S: MakePayment(amount)
  S->>P: create(amount)
  P->>PAS: Authorize(amount)
  PAS-->>P: result
  P-->>S: approved?
  S-->>R: approved?
  break payment declined
    R-->>Cashier: "Declined: choose another payment"
  end
  par print receipt
    R->>PR: Print(sale)
  and update stock
    R->>I: UpdateStock(sale)
  end
```

In UML a `break` frame spans every lifeline of the enclosing fragment; Mermaid draws it only where its messages are. Read it from the top: the `opt` operand runs only for loyalty members; if the card is declined, the `break` operand runs and *the rest of the interaction is skipped*, so no receipt is printed; otherwise printing and the stock update run in parallel. Card authorization appears in several use cases (Process Sale, Handle Returns), so it is better drawn once and *referenced* (Figure 4.17b).

```mermaid
%% caption: Figure 4.17b — ref frame, an interaction use (approximation: Mermaid has no ref, so a note spanning the lifelines stands for the ref frame)
sequenceDiagram
  participant S as :Sale
  participant P as :CardPayment
  participant PAS as Payment Authorization Service
  S->>P: create(amount)
  Note over P,PAS: ref — Authorize Card Payment
  S->>P: IsApproved()
  P-->>S: true
```

In real UML the `ref` is a frame labelled `ref` in its corner and `Authorize Card Payment` inside, drawn across the lifelines it involves; a separate diagram with the frame `sd Authorize Card Payment` shows the detail.

::: {.example title="Reading code into fragments"}
Code and fragments match closely, so you can read one from the other (Unit 5 goes the other way).

1. **A branch that sends messages on one side only becomes `opt`.** In Program 4.1's `payment?.Amount ?? 0m`, only the "there is a payment" side sends a message (reading `payment.Amount`); the `0m` fallback sends none. So the diagram shows `opt [payment != null]`.
2. **An `if`–`else` whose branches both do work becomes `alt`.** In Figure 4.17 the not-found branch is *handled* (an error is shown to the cashier), so it is `alt [item found]` / `[else]`. When the same case is an exception that ends the operation, as in Program 4.1's `GetProductDescription`, it is drawn as `break` (Unit 5, Figure 5.14).
3. **A `foreach` becomes `loop`.** Program 4.5's `foreach (IPropertyListener l in listeners)` is `loop [for each listener]` around `OnPropertyEvent`.
4. **A `throw` that ends the operation becomes `break`.** Program 4.7's `if (amount < Total) throw …` is `break [amount < total]`: the rest of `MakePayment` (the action and the new state) is skipped.
5. **Work started on several threads becomes `par`;** a `lock` block becomes `critical`. Our programs have neither.
:::

::: misconception
**"Every `if` needs an `alt`."** Use `opt` when there is no else branch; an `alt` with one operand is an `opt` drawn the long way. And **"`break` ends the whole program"**: it leaves only the *enclosing* fragment (or the diagram, if it is at the top level).
:::

### Communication diagram notation
- Objects are boxes, as in a sequence diagram, but placed freely.
- A **link** is a line between two objects that interact. It is a path along which messages flow, and usually corresponds to visibility (topic 4.3).
- Each message is an arrow beside a link, with a **sequence number**: `1: MakeLineItem(desc, quantity)`.
- The first message (from the UI or an actor) is often left unnumbered. Messages sent *while handling* message 1 are numbered 1.1, 1.2, …; messages inside 1.1 are 1.1.1, and so on. This **decimal numbering** shows nesting.
- A **condition** is written in brackets before the message: `1 [item found]: MakeLineItem(...)`. Two alternative branches are often numbered `1a` and `1b`.
- **Iteration** is shown with an asterisk: `1.1 *[i = 1..n]: GetSubtotal()`.

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Object | ![Object](notation/cm_object.png){width=1.55in} | Link | ![Link](notation/cm_link.png){width=1.55in} |
| Message | ![Message](notation/cm_message.png){width=1.55in} | Nested number | ![Nested number](notation/cm_nested.png){width=1.55in} |
| Condition | ![Condition](notation/cm_cond.png){width=1.55in} | Alternative branches | ![Alternative branches](notation/cm_alt.png){width=1.55in} |
| Iteration | ![Iteration](notation/cm_iter.png){width=1.55in} |   |   |

Mermaid cannot draw communication diagrams, so Figure 4.18 uses a flowchart: each box is an object and each arrow is a link with its numbered message. In real UML the message arrow is drawn *beside* a plain link line.

```mermaid
%% caption: Figure 4.18 — Communication diagram for MakePayment (approximation)
flowchart LR
  UI[":CashierScreen"] -- "MakePayment(amount)" --> R[":Register"]
  R -- "1: MakePayment(amount)" --> S[":Sale"]
  S -- "1.1: create(amount)" --> P[":Payment"]
```

Read it as nested calls: the screen calls `Register.MakePayment`; inside that, `Register` sends message 1 to `Sale`; inside message 1, `Sale` creates the `Payment` (1.1). (The UI reads the balance afterwards, as in Program 4.1.)

::: {.example title="Turning a sequence diagram into a communication diagram"}
Convert Figure 4.6 (`GetTotal()` by Information Expert) into a communication diagram.

1. **Draw one box per lifeline**: `:Sale`, `:SalesLineItem`, `:ProductDescription`. Place them in a row or triangle; position has no meaning.
2. **Draw links** between objects that exchange messages: Sale–SalesLineItem, SalesLineItem–ProductDescription.
3. **Number the messages in time order, using nesting.** The starting message `GetTotal()` arrives at Sale (unnumbered). Inside it, Sale sends `GetSubtotal()` to each line: number it `1`. Because it repeats, write `1 *[each line]: GetSubtotal()`. Inside each `GetSubtotal()`, the line asks for the price: `1.1: Price`.
4. **Check the order.** Reading by numbers (start, 1, 1.1) gives the same order as reading Figure 4.6 from top to bottom. The return values are not drawn; communication diagrams rarely show replies.
:::

```mermaid
%% caption: Figure 4.19 — Communication diagram for GetTotal() (approximation)
flowchart LR
  X(( )) -- "GetTotal()" --> S[":Sale"]
  S -- "1 *[each line]: GetSubtotal()" --> L[":SalesLineItem"]
  L -- "1.1: Price" --> D[":ProductDescription"]
```

| Criterion | Sequence diagram | Communication diagram |
|---|---|---|
| Layout | Objects in a row; time runs down | Objects anywhere; links between them |
| Order of messages | Shown by position; easy to read | Shown only by numbers; harder to follow |
| Nesting of calls | Shown by activation bars | Shown by decimal numbers (1, 1.1, 1.1.1) |
| Links / structure | Not shown | Shown: good for seeing who knows whom |
| Space on the page | Grows to the right with each new object | Compact; new objects can go anywhere |
| Frames (loop, alt, opt) | Rich frame notation | Only conditions and `*` iteration |
| Typical use | Documenting a design, UML tools, most textbooks | Quick whiteboard sketches, showing structure |

Both kinds show the same messages, and many UML tools can convert one into the other. Choose by what the reader needs: time order (sequence) or the structure of links in little space (communication).

::: {.try title="Communication diagram for EnterItem"}
Convert Figure 4.8 (from the moment `Register` receives `EnterItem(1003, 3)`) into a communication diagram.

1. **Boxes (done):** `:Register`, `:ProductCatalog`, `:Sale`, and the new `:SalesLineItem`.
2. **First message (done):** `EnterItem(1003, 3)` arrives at Register, unnumbered.
3. **Your turn:** draw the links and write the three numbered messages that follow, including the creation of the line item. Which message gets a number with two parts, and why?
:::

::: misconception
**"A system sequence diagram and a design sequence diagram are the same."** The SSD of Unit 3 has only the actor and `:System`; it shows *what* events reach the system. A design sequence diagram shows the software objects *inside* and the messages between them, which is *how* the system handles each event.

**"In a communication diagram, the layout shows the order."** Only the numbers show order. Objects can be placed anywhere.

**"Every return must be drawn."** Draw a reply only when it helps the reader; a return value can be written on the message itself (`desc = GetProductDescription(itemID)`).
:::

::: keyidea
Sequence and communication diagrams show the same messages between objects: the sequence diagram makes time order clear, the communication diagram makes links clear and uses decimal numbers for order and nesting.
:::

::: check
1. In a communication diagram, message 2.1.3 is sent. Which message is it nested inside, and what number has the message sent just before it inside the same call?
2. Which frame operator would you use in a sequence diagram to show "if the customer has a loyalty card, add points"? Which for "for each line item"?
3. You need to show a design to a group around a whiteboard, and space is tight. Which interaction diagram would you choose, and why?
4. In Figure 4.17a the card is declined. Which messages after the `break` fragment are sent, and why?
5. Which operator would you use for "the cashier may try the PIN at most three times", and how is it written?
:::

## 4.7 UML deployment and component diagrams
Sagarmatha Mart opens its third branch. The IT manager asks two practical questions. "Which parts of the software can we replace separately, say, the tax module, without rebuilding everything?" and "What runs on which machine: what is on the counter PCs, what is on the store server, and what talks to the outside Payment Authorization Service over the internet?" Class and interaction diagrams cannot answer these. They show the *logical* design; these questions are about *physical* pieces and machines.

::: definition
A **component** is a modular, replaceable part of a system that hides its contents and offers its behaviour through **interfaces**: it has **provided interfaces** (services it offers) and **required interfaces** (services it needs from others). A **component diagram** shows components and how their interfaces connect.

A **node** is a computational resource on which software runs: a **device** (physical hardware, such as a counter PC) or an **execution environment** (software that hosts other software, such as an operating system, the .NET runtime, a web server or a database server). An **artifact** is a physical file, such as a `.dll`, `.exe`, script or configuration file. A **deployment diagram** shows nodes, the artifacts deployed on them, and the **communication paths** between nodes.
:::

### Component diagrams
In UML 2 a component is a rectangle with the keyword «component» (or a small component icon, a box with two tabs, in its corner). A **provided interface** is drawn as a **lollipop** (a line ending in a circle) and a **required interface** as a **socket** (a line ending in a half-circle). When one component's socket holds another's lollipop, they are joined by an **assembly connector**. A component may also have **ports**, small squares on its edge through which its interfaces pass.

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Component | ![Component](notation/cmp_component.png){width=1.55in} | Provided interface | ![Provided interface](notation/cmp_provided.png){width=1.55in} |
| Required interface | ![Required interface](notation/cmp_required.png){width=1.55in} | Assembly connector | ![Assembly connector](notation/cmp_assembly.png){width=1.55in} |
| Port | ![Port](notation/cmp_port.png){width=1.55in} |   |   |

```mermaid
%% caption: Figure 4.20 — Component diagram of the POS (approximation)
flowchart LR
  UI["«component» CashierUI"] -- "requires IProcessSale" --> SALES["«component» Sales"]
  SALES -- "requires ITaxCalculatorAdapter" --> TAX["«component» TaxAdapters"]
  SALES -- "requires IProductCatalog" --> CAT["«component» Catalog"]
  SALES -- "requires IPaymentGateway" --> PAY["«component» Payments"]
  CAT -- "requires IProductStore" --> DATA["«component» Persistence"]
```

Mermaid has no lollipops or sockets, so Figure 4.20 draws each assembly as an arrow labelled with the interface name. In real UML, `Sales` would show a socket labelled `ITaxCalculatorAdapter` that fits into a lollipop of the same name on `TaxAdapters`. The design value is clear: `TaxAdapters` can be replaced by any component that provides `ITaxCalculatorAdapter`. This is the Adapter and Protected Variations idea of topic 4.2 at the level of whole components. In C#, a component is usually built as one **assembly** (a `.dll` project), and its provided interfaces are public C# interfaces.

### Deployment diagrams
In a deployment diagram a node is a 3-D box. A device is marked «device»; an execution environment, drawn inside the device that hosts it, is marked «executionEnvironment» (or a more specific keyword such as «database server»). Artifacts are rectangles with the keyword «artifact» placed inside the node they are deployed to. A **communication path** between nodes is a line, often labelled with its protocol, such as «HTTPS» or «TCP/IP».

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Node | ![Node](notation/dep_node.png){width=1.55in} | Device | ![Device](notation/dep_device.png){width=1.55in} |
| Execution environment | ![Execution environment](notation/dep_execenv.png){width=1.55in} | Artifact | ![Artifact](notation/dep_artifact.png){width=1.55in} |
| Communication path | ![Communication path](notation/dep_path.png){width=1.55in} |   |   |

```mermaid
%% caption: Figure 4.21 — Deployment diagram for one Sagarmatha Mart branch (approximation)
flowchart LR
  subgraph PC["«device» Counter PC (one per register)"]
    direction TB
    subgraph NET1["«executionEnvironment» .NET runtime"]
      A1["«artifact» SagarmathaPos.exe"]
      A2["«artifact» Sales.dll, TaxAdapters.dll"]
    end
  end
  PR["«device» Receipt printer"]
  CT["«device» Card terminal"]
  subgraph SRV["«device» Store server"]
    direction TB
    subgraph DB["«executionEnvironment» Database server"]
      A3["«artifact» store database"]
    end
    subgraph WEB["«executionEnvironment» Web server"]
      A4["«artifact» InventoryService.dll"]
    end
  end
  GW["«device» Payment Authorization Service"]
  PC -- "«USB»" --> PR
  PC -- "«USB»" --> CT
  PC -- "«TCP/IP» LAN" --> SRV
  PC -- "«HTTPS» internet" --> GW
```

In real UML each node is a 3-D box, and nested execution environments are boxes inside the device. Figure 4.21 answers the IT manager's second question: the `.exe` and `.dll` files run on every counter PC; the database and inventory service are on the store server; card and wallet payments go over HTTPS to the Payment Authorization Service; the receipt printer and card terminal are separate devices joined to each counter PC by «USB» paths. A *multiplicity* such as `5` on the counter PC node, or the note "one per register", shows how many there are.

::: {.example title="Drawing the deployment diagram for a new branch"}
The new branch has 5 checkout counters, one back-office server and an internet connection. Card payments go through a card terminal attached to each counter PC by USB; card and wallet payments are authorized by the outside Payment Authorization Service.

1. **List the devices**: counter PC (×5), card terminal (×5), receipt printer (×5), store server, Payment Authorization Service server (outside the shop).
2. **List the execution environments**: .NET runtime on each counter PC; a database server and a web server on the store server.
3. **Place the artifacts**: `SagarmathaPos.exe` and its `.dll` files in the .NET runtime of each counter PC; the database on the database server; `InventoryService.dll` on the web server.
4. **Draw the communication paths with protocols**: counter PC to store server «TCP/IP» over the shop's LAN; counter PC to card terminal «USB»; counter PC to the Payment Authorization Service «HTTPS».
5. **Check against questions**: "If the store server fails, can counters still take wallet payments?" The diagram shows a direct path from counter PC to the Payment Authorization Service, so yes, though sales cannot be saved to the store database until the server is back.
:::

| Criterion | Component diagram | Deployment diagram |
|---|---|---|
| Shows | Software parts and their interfaces | Hardware and runtime nodes, and where artifacts run |
| Main elements | Components, provided/required interfaces, ports, assembly connectors | Nodes (devices, execution environments), artifacts, communication paths |
| Question answered | What can be replaced or reused separately? | What runs where, and how do machines talk? |
| Typical reader | Designers, developers | System administrators, architects |
| POS example | `Sales` requires `ITaxCalculatorAdapter`, provided by `TaxAdapters` | `SagarmathaPos.exe` runs on each counter PC; database on store server |

::: misconception
**"A component is just a class."** A component is a larger, replaceable unit, often containing many classes, and it is reached only through its interfaces. `TaxAdapters` contains several classes.

**"Deployment diagrams show the software design."** They show *where* things run, not how the objects inside collaborate. The logical design lives in class and interaction diagrams.

**"Artifact and component are the same."** A component is a logical unit of design; an artifact is a physical file. The file `TaxAdapters.dll` (artifact) *manifests* the component `TaxAdapters`.
:::

::: keyidea
Component diagrams show replaceable software parts joined by provided and required interfaces; deployment diagrams show the nodes (devices and execution environments), the artifacts deployed on them and the communication paths between them.
:::

::: check
1. Which diagram would you draw to show that the receipt printer is attached to each counter PC by USB? Which to show that the tax module can be swapped?
2. Explain the difference between a provided interface and a required interface, with an example from Figure 4.20.
3. Is the .NET runtime a device, an execution environment or an artifact? Explain.
:::

## Connections
This unit turned **Unit 3**'s analysis into a design: domain-model names became software classes, SSD system operations became interaction diagrams, and GRASP decided who does what. **Unit 2**'s UML notation was used to record the decisions, and **Unit 1**'s encapsulation, interfaces and polymorphism sit under Expert, Adapter and Observer.

**Unit 5** maps these design class and interaction diagrams to C# and back, and handles errors such as Program 4.7's rejected events. In industry the same patterns are everywhere: ASP.NET Core's service container is a factory, C# `event`s are Observer, and every payment or tax integration is an adapter.

## Summary
- OOD assigns *knowing* and *doing* responsibilities to software objects and designs their messages; the design class diagram is filled from the interaction diagrams.
- **Creator**: B creates A if B contains, records, closely uses, or has the initializing data for A; use a Factory when creation is complex.
- **Information Expert**: give a job to the class that has the information for it; information spread over several classes means collaborating experts.
- **Low Coupling** and **High Cohesion** are used to evaluate alternatives; they usually agree, as in letting `Sale`, not `Register`, create the `Payment`.
- **Controller**: the first object beyond the UI to receive a system operation is a facade controller (`Register`) or a use-case controller (`ProcessSaleHandler`); it delegates and must not become bloated.
- **Adapter** wraps outside components behind one interface; a **Factory** creates the right adapter; **Singleton** gives one shared instance; **Observer** lets subscribers react to a publisher's changes. GoF Factory Method instead uses subclass overriding.
- An object can see another by attribute, parameter, local or global visibility; every message in a design needs one.
- CRC cards and role-play quickly discover and test responsibilities.
- State diagrams show the states, events, guards and transitions of state-dependent objects such as `Sale`, and map to an enum and checks in code.
- Sequence diagrams show message order by position, with combined fragments (`alt`, `opt`, `loop`, `break`, `par`, `critical`, `ref`) for choices, repetition and reuse; communication diagrams show links and decimal numbers. Component diagrams show replaceable parts and interfaces; deployment diagrams show nodes, artifacts and communication paths.

## Key terms
| Term | Meaning |
|---|---|
| Object-oriented design (OOD) | Defining software objects and their collaborations by assigning responsibilities. |
| Responsibility | An obligation of an object to know or to do something. |
| Design model | The set of design diagrams that records the design decisions. |
| Pattern | A named problem–solution pair that has proved useful in many designs. |
| GRASP | Larman's nine patterns for assigning responsibilities. |
| GoF patterns | The 23 design patterns of Gamma, Helm, Johnson and Vlissides. |
| Polymorphism (GRASP) | Giving type-dependent behaviour to the types themselves through polymorphic operations. |
| Indirection | Putting an intermediate object between two others to avoid direct coupling. |
| Pure Fabrication | An invented class, not from the domain, given a cohesive set of jobs. |
| Protected Variations | Hiding a likely point of change behind a stable interface. |
| Adapter | An object that converts a component's interface into the interface a client expects. |
| Factory | An object whose only job is to create other objects, hiding which class is created. |
| Singleton | A class with exactly one instance, reached through a static member. |
| Factory Method | A GoF pattern in which subclasses override a creation method to choose the class created. |
| Observer | A pattern in which subscribers register with a publisher and are notified of its changes. |
| Visibility | The ability of one object to see (have a reference to) another. |
| CRC card | An index card listing a class, its responsibilities and its collaborators. |
| UML state machine diagram | A diagram of an object's states, events and transitions. |
| State | A condition of an object between events. |
| Event | A significant occurrence that can trigger a transition. |
| Transition | A change from one state to another when an event occurs. |
| Guard | A condition in square brackets that must be true for a transition to fire. |
| Interaction diagram | A diagram of objects collaborating by messages: a sequence or communication diagram. |
| Sequence diagram | An interaction diagram with lifelines in a row and messages in time order downwards. |
| Communication diagram | An interaction diagram with objects joined by links and messages ordered by numbers. |
| Component | A modular, replaceable part of a system reached through provided and required interfaces. |
| Node | A computational resource: a device or an execution environment. |
| Artifact | A physical file such as a `.dll`, `.exe` or script, deployed on a node. |
| Deployment diagram | A diagram of nodes, the artifacts on them and the communication paths between them. |

## Practice questions

### Short answer
**Q1.** What is GRASP? Name the five GRASP patterns in your syllabus. *[2 marks · Remember]*

**Q2.** Distinguish knowing and doing responsibilities, with one example of each from a POS system. *[2 marks · Understand]*

**Q3.** List the four kinds of visibility, with one line of C# for each. *[2 marks · Remember]*

**Q4.** What are the three parts of a CRC card? *[2 marks · Remember]*

**Q5.** In the transition label `MakePayment(amount) [amount >= total] / record payment`, name the event, the guard and the action. *[2 marks · Apply]*

**Q6.** In Program 4.5, suppose the line `sale.RemovePropertyListener(pole);` is moved to just *before* the first `MakeLineItem`. How many lines does the program print, and what is its last line? *[2 marks · Apply]*

### Medium answer
**Q7.** Explain the Creator pattern: its problem, solution and contraindications, with an example from the POS. *[5 marks · Understand]*

**Q8.** What is a controller in GRASP? Compare a facade controller and a use-case controller, and explain what a bloated controller is. *[5 marks · Understand]*

**Q9.** Explain the Adapter pattern with a class diagram and a short C# example in which a POS works with a payment gateway that has its own interface. *[5 marks · Apply]*

**Q10.** A student's design for Sagarmatha Mart has this class. Judge its coupling and cohesion, name the patterns it breaks, and propose a better assignment of its responsibilities. *[5 marks · Evaluate]* *(links Unit 1)*

```csharp
public class Register
{
    public List<SalesLineItem> Lines = new();             // the sale's lines kept here
    public decimal Total() => Lines.Sum(l => l.Product.Price * l.Quantity) * 1.13m;
    public void SaveToDatabase() { /* SQL INSERT statements */ }
    public void ShowOnPoleDisplay(decimal t) { /* writes to the display */ }
}
```

**Q11.** Draw a sequence diagram for `EndSale()` in which `Register` asks `Sale` to become complete, then `Sale` asks each line item for its subtotal. Use a `break` fragment for a sale with no items and an `opt` fragment that applies a member discount if the customer is a loyalty member. Explain each fragment. *[5 marks · Apply]*

### Long answer
**Q12.** Explain Information Expert, Low Coupling and High Cohesion with POS examples. Use the `MakePayment` operation to show how Low Coupling and High Cohesion help choose between two designs, and draw the chosen design as a sequence diagram and as a communication diagram. *[10 marks · Analyze]*

**Q13.** *(Case)* A college library system lets a librarian issue a book to a member, receive it back, and charge a fine of NPR 5 per day if it is late. Members are told by SMS and e-mail when a reserved book becomes available. (a) Using GRASP, decide which classes should create a Loan and calculate the fine, and justify each choice. (b) Draw a state diagram for a BookCopy. (c) Show how Observer would send the SMS and e-mail notices, with a class diagram. (d) Explain how an Adapter, a Factory and a Singleton would let the library change its SMS company without changing the domain classes. *[10 marks · Create]* *(links Unit 3)*

**Q14.** Draw a component diagram and a deployment diagram for Sagarmatha Mart's POS with counter PCs, a store server and the Payment Authorization Service. Explain each element you use, and say which questions each diagram answers. *[10 marks · Apply]*

## Answers

### Before you start
1. The conceptual class *Sale* in the domain model is a real-world idea: a sale at the counter, with attributes such as date and time, and no methods. The C# class `Sale` is a software class with typed fields and methods. The domain model inspires the software class, but they are different things.
2. `MakeNewSale`, then `EnterItem(itemID, quantity)` (repeated for each item), then `EndSale`, then `MakePayment(amount)`.
3. The tax calculation. Any class that implements `ITaxCalculator` (13% VAT, no tax, a new rule) can be passed to `Sale` without changing `Sale`.

### 4.1 Introduction to Object Oriented Design (OOD)
1. (a) Knowing. (b) Doing (controlling and coordinating). (c) Knowing: a total that the object can derive or calculate is a knowing responsibility, even though calculating it needs code.
2. The total is business logic. If the UI calculates it, the logic is mixed with screen code, cannot be reused by another UI (a kiosk, a mobile app), and must be repeated and kept consistent in each. The UI should ask a domain object (`Sale`), which is the expert.
3. The methods were probably invented without deciding which object calls them and why. Methods should come from messages in interaction diagrams; a method that no message uses may be unnecessary, or the interaction diagram for it is missing.

### 4.2 Designing objects with patterns (GRASP: creator, information expert, low coupling, controller, high cohesion; GoF patterns: adapter, singleton, factory and observer)
1. Creator (the `Sale` records the `Payment`) and Low Coupling (only `Sale` is coupled to `Payment`). High Cohesion also supports it. If `Register` created the `Payment`, both `Register` and `Sale` would depend on `Payment` (higher coupling), and `Register` would gather more jobs, moving towards a bloated controller.
2. Adapter: define one interface the POS wants (for example `IPaymentGatewayAdapter` with `Pay(amount, phone)`) and write one adapter per wallet company, two classes. A Factory (in a Singleton such as `ServicesFactory`) can create the right adapter from a setting, so domain classes never name a wallet company.
3. The domain object `Sale` is coupled to a UI class, which breaks the layers: every new display means editing `Sale`, and `Sale` cannot be reused without that screen. Observer fixes it: `Sale` notifies listeners through an interface, and the screen subscribes.

**Your turn (Who knows the number of items?):** `Sale` gets the responsibility, by Information Expert: it is the only class that knows all the line items, and each line knows its quantity, so `Sale` asks its lines. The property is `public int ItemCount => lineItems.Sum(item => item.Quantity);`. For Program 4.1: 3 + 2 + 1 = 6 items.

**Your turn (A third tax product):**

```csharp
// Add to Program 4.2, below the other classes
public class TaxSathi                               // the new adaptee (imaginary product)
{
    public decimal Vat(decimal price, decimal ratePercent) => Math.Round(price * ratePercent / 100, 2);
}

public class TaxSathiAdapter : ITaxCalculatorAdapter
{
    private readonly TaxSathi service;
    public TaxSathiAdapter(TaxSathi service) => this.service = service;

    public string Name => "TaxSathi adapter";
    public decimal GetTax(decimal amount) => service.Vat(amount, 13m);   // supply the rate the product needs
}
```

Adding `new TaxSathiAdapter(new TaxSathi()),` to the list prints `TaxSathi adapter     tax on NPR 725.00 = NPR 94.25`, since 725 × 13 / 100 = 94.25. Nothing else in the program changes.

### 4.3 Designing for visibility
1. Attribute visibility: the `SalesLineItem` constructor receives the description as a parameter (parameter visibility) and stores it in its `Product` property, which turns it into attribute visibility.
2. Objects in a business system have long-lived relationships (a register keeps its catalog, a sale keeps its lines), and they must send messages to each other many times. Storing the reference in a field is the natural way to keep it.
3. (a) Give `Sale` attribute visibility: pass the catalog to the `Sale` constructor and store it in a field. (b) Give it parameter visibility: pass the catalog, or better the needed `ProductDescription`, as a parameter of the method. Option (b) with the description is what Program 4.1 does, and keeps `Sale` uncoupled from the catalog. (Global visibility through a singleton would also work but is the least desirable.)

**Your turn:** Inside `AddPropertyListener(IPropertyListener l)`, `Sale` has *parameter visibility* to the listener; the method adds it to the field `listeners`, turning it into *attribute visibility*. Inside `OnPropertyEvent(object source, ...)`, `CashierScreen` has *parameter visibility* to the `Sale` through `source`; it lasts only during that call.

### 4.4 Class responsibilities and collaborator (CRC) design
1. The class has low cohesion and high coupling: it is doing too much and knows too many others (a "god class"). The team should split it into several classes, move responsibilities to the experts that hold the information, and check that the new cards fit on one card each.
2. CRC cards work at the level of responsibilities: what a class knows and does. Leaving out attributes and signatures keeps the session fast and stops the team from arguing about details before the responsibilities are right.
3. CRC cards: very fast and cheap to change, and the whole team can role-play together. Sequence diagrams: they record the exact order of messages, their parameters and nesting, which cards do not.

**Your turn:**

| **ReturnLineItem** | |
|---|---|
| *Responsibilities* | *Collaborators* |
| Know the returned product and quantity | ProductDescription |
| Know the reason for return | |
| Know its refund amount (price × quantity) | ProductDescription |

| **Refund** | |
|---|---|
| *Responsibilities* | *Collaborators* |
| Know the amount paid back | |
| Know which sale it refers to | Sale |
| Pay the refund in cash (the shop's rule) | |

A `ReturnLineItem` should be created by a `Return` (or `ReturnRequest`) object that contains the returned lines, by Creator (rule 1: contains). If the design has no such class, the `Sale` being returned is the next choice, since it records the original line items and has the initializing data.

### 4.5 UML state diagrams and modeling
1. The guard `[items > 0]` is false, so the transition does not fire and the sale stays in *EnteringItems*. (Program 4.7 reports this as "guard [items > 0] is false.")
2. A self-transition is a real transition: the event is accepted, its action runs (for example "add line item") and the object returns to the same state. An event with no transition from the current state is not accepted at all: nothing runs, and in UML the event is ignored.
3. Example: **BookCopy**: *Available*, *OnLoan*, *OnHold* (reserved for a member), *Lost*. **Member**: *Active*, *Suspended* (unpaid fines). **Loan**: *Open*, *Overdue*, *Closed*.

**Your turn:**

```mermaid
%% caption: Answer figure — State machine diagram for ReturnRequest
stateDiagram-v2
  [*] --> Opened : ScanReceipt
  Opened --> Opened : AddItem
  Opened --> Refunded : RequestRefund [refund <= 5000] / pay cash refund
  Opened --> AwaitingApproval : RequestRefund [refund > 5000]
  AwaitingApproval --> Refunded : Approve / pay cash refund
  AwaitingApproval --> Rejected : Reject
  Refunded --> [*]
  Rejected --> [*]
```

The two arrows for `RequestRefund` have guards that cannot both be true, so exactly one fires.

### 4.6 UML interaction diagrams and modeling
1. Inside message 2.1. The message just before it in the same call is 2.1.2.
2. `opt` for "if the customer has a loyalty card" (one optional branch); `loop` for "for each line item".
3. A communication diagram: objects can be placed anywhere, so it fits in a small space, and the links show the structure at a glance. (A sequence diagram grows wider with each new object.)
4. None. The `break` operand runs instead of the rest of the enclosing fragment, which here is the whole interaction, so the `par` fragment (printing and the stock update) is skipped. Only the "Declined" reply reaches the cashier.
5. `loop(1, 3) [PIN wrong]` around the `EnterPin` message: at least one try, at most three, repeated while the PIN is wrong.

**Your turn:** Links: Register–ProductCatalog, Register–Sale, Sale–SalesLineItem. Messages: `1: desc = GetProductDescription(1003)` to ProductCatalog; `2: MakeLineItem(desc, 3)` to Sale; `2.1: create(desc, 3)` from Sale to the new SalesLineItem. Message 2.1 has a two-part number because it is sent *while Sale is handling message 2*; the decimal number shows that nesting.

### 4.7 UML deployment and component diagrams
1. The USB printer: a deployment diagram (two device nodes joined by a «USB» communication path). The swappable tax module: a component diagram (a component providing `ITaxCalculatorAdapter`).
2. A provided interface is a service a component offers to others (a lollipop); a required interface is a service it needs from others (a socket). In Figure 4.20, `TaxAdapters` provides `ITaxCalculatorAdapter`, and `Sales` requires it.
3. An execution environment: it is software (not hardware, so not a device) that hosts and runs other software, the `.exe` and `.dll` artifacts. It is not itself an artifact of our system; it runs inside the counter PC device.

### Practice questions
**Q1.** GRASP (General Responsibility Assignment Software Patterns) is Larman's set of patterns for deciding which class gets which responsibility. The five in the syllabus are Creator, Information Expert, Low Coupling, Controller and High Cohesion.

**Q2.** A knowing responsibility is about information the object holds or can derive (a `Sale` knows its total). A doing responsibility is an action it performs or coordinates (a `Sale` creates a `SalesLineItem`; a `Register` coordinates `EnterItem`).

**Q3.** Attribute: `private readonly ProductCatalog catalog;`. Parameter: `void MakeLineItem(ProductDescription desc, int qty)`. Local: `ProductDescription desc = catalog.GetProductDescription(itemID);`. Global: `ServicesFactory.Instance`.

**Q4.** The class name (top), its responsibilities (left) and its collaborators, the classes it works with (right).

**Q5.** Event: `MakePayment(amount)`. Guard: `[amount >= total]`. Action: `record payment`.

**Q6.** The pole display is no longer subscribed when any total changes, so only the cashier screen prints, once per item: 3 lines. The last line is `[Cashier screen] Total: NPR 819.25`.

**Q7.** Marking points:

- Problem: who should create a new instance of a class. (1)
- Solution: B creates A if B contains/aggregates, records, closely uses, or has the initializing data for A; more rules true is better; prefer containment. (2)
- POS example: `Sale` creates `SalesLineItem` (contains); `Register` creates `Sale` (records). (1)
- Contraindication: complex creation (recycling instances, choosing among a family of classes by a setting) goes to a Factory. (1)

Model answer: The Creator pattern answers a very common design question: who should be responsible for creating a new instance of some class A? Its solution is to give the job to a class B if one or more of these is true: B contains or compositely aggregates A; B records A; B closely uses A; or B has the initializing data that A needs when it is created. The more of these are true, the better B is as a creator, and containment is usually preferred.

In the Sagarmatha Mart POS, a `Sale` contains its `SalesLineItem`s, so `Sale` creates them: `Register` calls `sale.MakeLineItem(desc, quantity)`, and `Sale` runs `new SalesLineItem(desc, quantity)`. The `Register` records sales, so it creates each new `Sale` in `MakeNewSale`. The `Sale` also records its `Payment`, so it creates it. Creator keeps coupling low, because the creator is already connected to the created object.

Contraindications: when creation is complex, for example reusing recycled instances for performance, or choosing one class from a family of similar classes based on an outside setting, the creation should be given to a separate Factory object, such as `ServicesFactory` creating tax adapters.

**Q8.** Marking points:

- Definition: the first object beyond the UI layer that receives and coordinates a system operation. (1)
- Facade controller: represents the whole system, device or subsystem (`Register`, `POSSystem`); suitable when there are few system operations. (1)
- Use-case controller: one per use case (`ProcessSaleHandler`); suitable when there are many operations. (1)
- Controller delegates; the UI must not contain business logic. (1)
- Bloated controller: one controller handling too many events, doing the work itself, holding much data; cure by more controllers and delegation. (1)

Model answer: In GRASP, the Controller pattern answers the question: what first object beyond the UI layer receives and coordinates a system operation such as `EnterItem`? The answer is an object that represents either the whole system or device (a facade controller) or the use case scenario (a use-case controller). The controller receives the request from the UI and delegates the real work to other objects; it does little itself. This keeps business logic out of the UI, so a new UI (a kiosk or a mobile app) can reuse the same domain layer.

A facade controller represents the overall system, a root object, the device the software runs in, or a major subsystem. In the POS, `Register` is a facade controller: the cashier screen calls `register.EnterItem(itemID, quantity)`. It is a good choice when there are only a few system operations. A use-case controller is a separate class for each use case, named after it, such as `ProcessSaleHandler` and `HandleReturnsHandler`. It is better when there are many system operations across many use cases, because one facade would become too large.

A bloated controller is a controller with low cohesion: a single class receives all system events, performs the work itself instead of delegating, and holds much of the system's data. It is hard to understand and change. The cure is to add more controllers (for example, use-case controllers) and to delegate the work to information experts.

**Q9.** Marking points:

- Problem: incompatible interfaces of similar outside components. (1)
- Solution: an adapter implements the target interface and translates calls to the adaptee. (1)
- Class diagram with target interface, adapters and adaptees. (1)
- Correct C# example. (1)
- Benefit: the domain is protected from changes; a new gateway needs only a new adapter. (1)

Model answer: The Adapter pattern solves the problem of incompatible interfaces: the POS must work with several outside components that do the same job, but each has its own interface. The solution is to define the interface the POS wants (the target) and to write, for each outside component (adaptee), an adapter class that implements the target and translates each call into the adaptee's own call.

Class diagram:

```mermaid
%% caption: Answer figure — Q9 Adapter for a payment gateway
classDiagram
  class IPaymentGatewayAdapter {
    <<interface>>
    +Pay(amount, phone) bool
  }
  class QuickPayAdapter {
    +Pay(amount, phone) bool
  }
  class QuickPayApi {
    +SendRequest(mobile, paisa) int
  }
  IPaymentGatewayAdapter <|.. QuickPayAdapter
  QuickPayAdapter --> QuickPayApi : adapts
  Sale --> IPaymentGatewayAdapter : uses
```

The interface `IPaymentGatewayAdapter` is the target; `QuickPayAdapter` implements it (dashed arrow with hollow head) and holds a reference to the adaptee `QuickPayApi`; `Sale` (or a `WalletPayment`) depends on the interface only.

```csharp
public interface IPaymentGatewayAdapter            // what the POS wants
{
    bool Pay(decimal amount, string phone);
}

public class QuickPayApi                           // imaginary gateway; we cannot change it
{
    public int SendRequest(string mobile, long paisa) => paisa > 0 ? 200 : 400;   // 200 means OK
}

public class QuickPayAdapter : IPaymentGatewayAdapter
{
    private readonly QuickPayApi api = new();
    public bool Pay(decimal amount, string phone) =>
        api.SendRequest(phone, (long)(amount * 100)) == 200;     // rupees to paisa, code to bool
}
```

The adapter converts rupees to paisa and a status code to `true`/`false`. If the shop adds a second gateway, it writes a second adapter; `Sale` and the rest of the domain layer do not change. This applies Polymorphism, Indirection and Protected Variations.

**Q10.** Marking points:

- Low cohesion: the class mixes sale data, total calculation, database storage and display. (1)
- High coupling: to persistence and to UI devices; public `Lines` breaks encapsulation. (1)
- Patterns broken: Information Expert (total and lines belong to `Sale`/`SalesLineItem`), Controller (it does the work instead of delegating), High Cohesion, Low Coupling; Observer for the display. (2)
- Better design proposed. (1)

Model answer: The class has very low cohesion. It holds the sale's lines, calculates the total, writes to the database and drives the pole display: four unrelated areas. It also has high coupling to unstable things (the database and the display hardware) and its public field `Lines` breaks encapsulation (Unit 1): any code can add a line with a negative quantity. Information Expert is broken because the lines and the total belong to `Sale` and `SalesLineItem`, which have the information; Controller is broken because a controller should delegate, not do the work; the VAT rate is hard-coded inside an unrelated class.

A better design: `Register` stays a controller with `EnterItem`, `EndSale` and `MakePayment`, delegating to `Sale`. `Sale` keeps a private list of `SalesLineItem`s, creates them (Creator), and calculates the total by asking each line for its subtotal (Expert), using a tax adapter for VAT. Saving goes to a separate persistence class (a Pure Fabrication) in the technical services layer. The pole display becomes an observer of `Sale` through `IPropertyListener`. Each class is then cohesive, and the coupling to the database and display is removed from the domain.

**Q11.** Marking points:

- Lifelines `:Register`, `:Sale`, `lineItems[i]:SalesLineItem`, with `EndSale()` arriving at Register. (1)
- `break [no line items]` placed before the rest, with the error reaching the cashier. (1)
- `loop [for each line item]` around `GetSubtotal()`. (1)
- `opt [loyalty member]` around the discount message, before `GetTotal()`. (1)
- Explanation of what each fragment means. (1)

Model answer:

```mermaid
%% caption: Answer figure — Q11 EndSale with break, loop and opt
sequenceDiagram
  actor Cashier
  participant R as :Register
  participant S as :Sale
  participant LI as lineItems[i]:SalesLineItem
  Cashier->>R: EndSale()
  R->>S: BecomeComplete()
  break no line items
    S-->>R: error "sale is empty"
    R-->>Cashier: error "sale is empty"
  end
  opt loyalty member
    R->>S: ApplyMemberDiscount()
  end
  R->>S: total = GetTotal()
  loop for each line item
    S->>LI: GetSubtotal()
  end
```

The `break` fragment comes first, right after `BecomeComplete()`, and its guard `[no line items]` is checked at that point. If it is true, the error goes back to Register and on to the cashier, and `break` leaves the whole `EndSale` interaction: neither the discount nor `GetTotal()` runs. This is the guard `[items > 0]` of Figure 4.14, seen from the other side, and it is exactly what Program 4.7's `EndSale` does when it throws "guard [items > 0] is false."

The `opt` fragment has a single operand with the guard `[loyalty member]`. The discount message is sent only when the guard is true; otherwise it is skipped. It is `opt`, not `alt`, because there is no else branch: a non-member needs no message at all. The discount comes *before* `GetTotal()` so that the total Register shows already includes it.

The `loop` fragment's guard `[for each line item]` is written at the top of its operand. Inside it, Sale sends `GetSubtotal()` to each element `lineItems[i]` of its collection, because each line is the Information Expert for its own subtotal. Sale then adds the subtotals to give the total.

**Q12.** Marking points:

- Information Expert explained with the total example (Sale, SalesLineItem, ProductDescription). (2)
- Low Coupling explained, with the stable-elements contraindication. (2)
- High Cohesion explained, with a contraindication. (2)
- `MakePayment`: Design 1 (Register creates Payment) vs Design 2 (Sale creates Payment) compared, Design 2 chosen. (2)
- Correct sequence and communication diagrams of the chosen design. (2)

Model answer: Information Expert says: give a responsibility to the class that has the information needed to fulfil it. To know the sale total, one needs all line items, so `Sale` is the expert for the total. Each line's subtotal needs the quantity and the price; `SalesLineItem` knows the quantity and its `ProductDescription`, so it computes its subtotal, asking the description for the price. The information is spread, so three experts collaborate. A contraindication: `Sale` should not save itself to a database even though it has the data, because that would mix storage with business logic.

Low Coupling says: assign responsibilities so that coupling (dependency between classes) stays low. Low coupling makes classes easier to understand alone, less affected by changes elsewhere and easier to reuse. Coupling to stable, widely used elements such as `List<T>` and `decimal` is not a problem; coupling to unstable classes is.

High Cohesion says: assign responsibilities so that each class has a focused, related set of jobs. A class with low cohesion is hard to understand and maintain. Lower cohesion is sometimes accepted, for example in distributed server objects, where a few coarse objects reduce slow remote calls.

For `MakePayment(amount)`, `Register` receives the operation. Design 1: `Register` creates the `Payment` (it "records" payments in the real world) and passes it to `Sale`. Then both `Register` and `Sale` are coupled to `Payment`, and `Register` takes on more work. Design 2: `Register` sends `MakePayment(amount)` to `Sale`, and `Sale` creates the `Payment`. Only `Sale` is coupled to `Payment`, and `Register` stays a lean coordinator. Design 2 has lower coupling and higher cohesion, so it is chosen.

Sequence diagram of the chosen design:

```mermaid
%% caption: Answer figure — Q12 sequence diagram for MakePayment (Design 2)
sequenceDiagram
  actor Cashier
  participant R as :Register
  participant S as :Sale
  participant P as p:Payment
  Cashier->>R: MakePayment(amount)
  R->>S: MakePayment(amount)
  S->>P: create(amount)
```

Communication diagram of the same design (in real UML the numbered messages are written beside plain link lines):

```mermaid
%% caption: Answer figure — Q12 communication diagram for MakePayment (approximation)
flowchart LR
  C((Cashier)) -- "MakePayment(amount)" --> R[":Register"]
  R -- "1: MakePayment(amount)" --> S[":Sale"]
  S -- "1.1: create(amount)" --> P["p:Payment"]
```

**Q13.** Marking points:

- (a) `Library` (or `Member`) creates `Loan` by Creator (records/contains); `Loan` calculates the fine by Expert (knows due date and return date); reason given. (3)
- (b) Correct state diagram for BookCopy with initial state, states, events, at least one guard. (2)
- (c) Observer class diagram: listener interface, `SmsNotifier` and `EmailNotifier` implementing it, publisher holding a list. (2)
- (d) Adapter per SMS company behind `ISmsGatewayAdapter`; Factory creates the configured adapter; Singleton gives one factory; domain unchanged. (3)

Model answer: (a) A loan is recorded by the library and belongs to a member. By Creator (B records A), the `Library` creates each `Loan` in `IssueBook(member, copy)`; `Member` is also acceptable because a member "has" loans. The fine needs the due date, the return date and the rate; the `Loan` knows the dates, so by Information Expert `Loan` calculates `Fine()`: days late × NPR 5. This keeps `Library` from becoming a bloated class.

(b) BookCopy:

```mermaid
%% caption: Answer figure — Q13(b) state machine diagram for BookCopy
stateDiagram-v2
  [*] --> Available
  Available --> OnLoan : Issue
  OnLoan --> Available : Return [no reservation]
  OnLoan --> OnHold : Return [reserved] / notify member
  Available --> OnHold : Reserve
  OnHold --> OnLoan : Issue [to reserving member]
  OnLoan --> Lost : ReportLost
  Lost --> [*]
```

In words: initial state → *Available*. *Available* –Issue→ *OnLoan*. *OnLoan* –Return [no reservation]→ *Available*. *OnLoan* –Return [reserved] / notify member→ *OnHold*. *Available* –Reserve→ *OnHold*. *OnHold* –Issue [to reserving member]→ *OnLoan*. *OnLoan* –ReportLost→ *Lost* → final state.

(c) Observer:

```mermaid
%% caption: Answer figure — Q13(c) Observer for availability notices
classDiagram
  class IAvailabilityListener {
    <<interface>>
    +OnBookAvailable(copy, member)
  }
  class BookCopy {
    -listeners: List~IAvailabilityListener~
    +AddListener(l)
    +RemoveListener(l)
  }
  class SmsNotifier {
    +OnBookAvailable(copy, member)
  }
  class EmailNotifier {
    +OnBookAvailable(copy, member)
  }
  BookCopy --> "*" IAvailabilityListener : notifies
  IAvailabilityListener <|.. SmsNotifier
  IAvailabilityListener <|.. EmailNotifier
```

An interface `IAvailabilityListener` with `OnBookAvailable(copy, member)`. Classes `SmsNotifier` and `EmailNotifier` implement it. `BookCopy` (the publisher) holds a list of listeners, with `AddListener` and `RemoveListener`, and calls `OnBookAvailable` on each when it enters *OnHold*. `BookCopy` knows only the interface, so a new notice type (a mobile app push) is one new class.

(d) `SmsNotifier` must call an SMS company. Define `ISmsGatewayAdapter` with `Send(phone, text)`, and write one adapter for each company, translating to that company's API (Adapter). A `ServicesFactory` reads a setting and creates the right adapter (Factory), so no domain class names a company. The factory is a Singleton, `ServicesFactory.Instance`, so every class reaches the same one. Changing the SMS company means a new adapter class and a changed setting; `Loan`, `BookCopy` and `Member` do not change.

**Q14.** Marking points:

- Component diagram: at least four components with provided/required interfaces, explained (lollipop, socket, assembly). (3)
- Deployment diagram: devices, execution environments, artifacts, communication paths with protocols. (3)
- Explanation of each element. (2)
- Questions answered by each diagram (replaceability vs where things run). (2)

Model answer: Draw Figure 4.20 with real UML symbols (component boxes with the «component» keyword, lollipops for provided and sockets for required interfaces) and Figure 4.21 with 3-D node boxes, the counter PC marked "5", and a «device» Receipt printer joined to each counter PC by a «USB» path, as below; then explain the elements.

```mermaid
%% caption: Answer figure — Q14 deployment diagram (approximation)
flowchart LR
  subgraph PC["«device» Counter PC ×5"]
    direction TB
    subgraph NET["«executionEnvironment» .NET runtime"]
      A1["«artifact» SagarmathaPos.exe, Sales.dll, TaxAdapters.dll"]
    end
  end
  PR["«device» Receipt printer ×5"]
  subgraph SRV["«device» Store server"]
    direction TB
    DB["«executionEnvironment» Database server: store database"]
    WEB["«executionEnvironment» Web server: InventoryService.dll"]
  end
  PAS["«device» Payment Authorization Service"]
  PC -- "«USB»" --> PR
  PC -- "«TCP/IP» LAN" --> SRV
  PC -- "«HTTPS»" --> PAS
```

Explanation. Component diagram: components `CashierUI`, `Sales`, `Catalog`, `TaxAdapters`, `Payments`, `Persistence`. `Sales` provides `IProcessSale` (a lollipop) used by `CashierUI` (a socket). `Sales` requires `ITaxCalculatorAdapter` (provided by `TaxAdapters`), `IProductCatalog` (provided by `Catalog`) and `IPaymentGateway` (provided by `Payments`); `Catalog` requires `IProductStore` from `Persistence`. Each socket–lollipop pair is an assembly connector. A component is a replaceable unit, reached only through its interfaces; in C#, usually one `.dll` assembly.

Deployment diagram: device nodes `Counter PC` (multiplicity 5), `Store server` and `Payment Authorization Service`, drawn as 3-D boxes. Inside each counter PC, an execution environment `.NET runtime` holds the artifacts `SagarmathaPos.exe`, `Sales.dll` and `TaxAdapters.dll`. Inside the store server, a `Database server` execution environment holds the store database, and a `Web server` holds `InventoryService.dll`. Communication paths: Counter PC – Store server «TCP/IP» over the LAN; Counter PC – Payment Authorization Service «HTTPS» over the internet; and a receipt printer device attached «USB» to each PC.

A device is physical hardware; an execution environment is software that hosts other software; an artifact is a physical file; a communication path is a connection between nodes, labelled with its protocol.

The component diagram answers design questions: which parts can be replaced or reused separately, and what each part offers and needs (for example, the tax module can be swapped for any component providing `ITaxCalculatorAdapter`). The deployment diagram answers physical questions: what runs on which machine, how many machines there are, and how they communicate (for example, wallet payments still work if the store server is down, because the counter PC talks directly to the Payment Authorization Service).

## Further reading
- Craig Larman, *Applying UML and Patterns: An Introduction to Object-Oriented Analysis and Design and Iterative Development*, 3rd edition. The main source for this unit: object design and responsibility-driven design, the GRASP patterns with the NextGen POS examples, designing for visibility, the GoF patterns Adapter, Factory, Singleton and Observer applied to the POS, and UML interaction, state machine, component and deployment diagrams.
- Grady Booch, Robert A. Maksimchuk, Michael W. Engle et al., *Object-Oriented Analysis and Design with Applications*, 3rd edition. The design process, coupling and cohesion as measures of design quality, and state machine, interaction, component and deployment diagrams.
- Grady Booch, James Rumbaugh, Ivar Jacobson, *The Unified Modeling Language User Guide*. Precise notation for state machines, interaction diagrams (sequence and communication), components, nodes and artifacts.
- Perdita Stevens, Rob Pooley, *Using UML: Software Engineering with Objects and Components*, 2nd edition. CRC cards and how to run a CRC session, and gentle chapters on state and interaction diagrams.
