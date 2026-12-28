# Unit 1: Introduction

## Learning objectives
By the end of this unit you will be able to:

1. Define object-oriented analysis (OOA), object-oriented design (OOD) and object-oriented programming (OOP), and name the main output of each. *(Remember)*
2. Explain how OOA, OOD and OOP lead from a business problem to code, using the POS case study. *(Understand)*
3. Compare object-oriented and structured development. *(Analyze)*
4. Explain the ten basic concepts of OOAD with examples. *(Understand)*
5. Identify the objects, classes, abstractions and hierarchies in a short description of a real system. *(Apply)*
6. Predict the output of short C# programs that use encapsulation, polymorphism and interfaces, and extend them with a new class. *(Apply)*
7. Judge whether a small design hides its data well and is sensibly modular. *(Evaluate)*

## Before you start
- Classes, objects, inheritance and virtual functions in C++ or Java (your earlier OOP courses).
- The software development life cycle and what a requirement is (Software Engineering, this semester).
- Tables, keys and entities in a database (DBMS course).

::: check
1. In C++ or Java, what is the difference between a class and an object? Give one example of each from a college library.
2. In Java, what does the keyword `private` do to a field, and why would you use it?
3. What is a software requirement? Write one requirement for a library system.
:::

## The big picture
A supermarket in Kathmandu sells thousands of products. At each checkout a cashier scans goods, the customer pays by cash, card or a mobile wallet, and a printer gives a receipt. Behind this counter sits a large program that must be correct (VAT right to the paisa) and easy to change (prices change every week; new wallet apps appear every year).

You first understand the shop's problem, then plan a solution, then write it. *Object-oriented analysis and design (OOAD)* does the first two steps by thinking about **objects**: sales, products, payments, registers. This unit gives the vocabulary.

### Our case study: the Sagarmatha Mart POS
**Sagarmatha Mart** is an imaginary Nepali supermarket. It wants a **Point-of-Sale (POS) system**: the software on each checkout counter (a *register*). It records sales, adds 13% VAT, takes cash, card or mobile-wallet payments (such as eSewa or Khalti), prints receipts and updates stock. Prices are in Nepali rupees (NPR). For simple numbers we tax every product at 13%; real VAT law exempts some basic goods.

Its most important task is **Process Sale**:

1. A customer comes to the checkout with goods; the cashier starts a new sale.
2. The cashier scans each item (or types its item ID) and the quantity.
3. The system shows the description, price and running total. Steps 2 and 3 repeat for every item.
4. The cashier ends the sale; the system shows the total with VAT.
5. The customer pays; the system records the payment and works out any change.
6. The system prints a receipt and updates the stock records.

The main class names stay the same in every unit: **Store**, **Register**, **Sale**, **SalesLineItem** (one receipt line, such as "Biscuits × 2"), **ProductCatalog**, **ProductDescription** and **Payment**. Later units add *Handle Returns* and *Manage Inventory*.

Figure 1.1 shows how the two topics of this unit fit together.

```mermaid
%% caption: Figure 1.1 — Concept map of Unit 1
mindmap
  root((OOAD))
    1.1 Activities
      OOA: what is the problem
      OOD: how to solve it
      OOP: build it in code
    1.2 Basic concepts
      Object and class
      Abstraction
      Encapsulation
      Modularity
      Hierarchy
      Polymorphism
      Object interaction
      Interface and implementation
```

## 1.1 Introduction to OOAD (OOA, OOD and OOP)
The owner of Sagarmatha Mart says: "I want the register to show the total with VAT." Who should calculate that total? The register? The printer? A function `calculateTotal()` somewhere? Each choice gives a different program, and some make next year's changes painful. OOAD gives you an orderly way to decide.

::: definition
**Object-oriented analysis (OOA)** is studying a problem and its requirements by finding the *objects and concepts* in the problem domain (the real-world area the software serves) and describing them.

**Object-oriented design (OOD)** is planning a software solution as a set of *software objects* with responsibilities, and deciding how those objects work together.

**Object-oriented programming (OOP)** is implementing that design in a programming language, so that the program is a collection of cooperating objects, each an instance of a class.

**OOAD** is the name for OOA and OOD together. The **problem domain** is the part of the real world the software is about: here, a supermarket's checkout.
:::

In plain words: **analysis** asks *what is the problem?*, **design** asks *how will software objects solve it?*, and **programming** *builds* it. Analysis is "doing the right thing"; design is "doing the thing right".

### Object-oriented analysis: understand the problem
In OOA you look at the shop, not the computer. You read the requirements, talk to cashiers and managers, and list the important **concepts** of the domain: for Process Sale, *Sale*, *Product*, *Register*, *Payment* and *Receipt*. You also note facts such as "a sale contains many line items".

The outputs of OOA include **use cases** (written stories of how users use the system, such as Process Sale) and a **domain model** (a picture of the real-world concepts and their links). Strictly, use cases are *requirements*, not objects; the OO part of analysis is the domain model, done alongside them. Nothing in OOA is code: a Sale in the domain model is the real sale at the counter.

### Object-oriented design: plan the solution
In OOD you move to the computer. You decide which **software objects** exist and what each is responsible for *knowing* and *doing*. A good design says: "The `Sale` knows its line items, so the `Sale` calculates its own total." The register simply asks the sale.

The outputs of OOD include **class diagrams** (software classes with attributes and methods) and **interaction diagrams** (which object sends which message to which, in what order). Units 2 and 4 teach these diagrams.

### Object-oriented programming: build it
In OOP you write the classes in a language such as C#, Java or C++. If the design is good, coding is mostly a direct translation. Unit 5 shows this mapping from design to code and back.

```mermaid
%% caption: Figure 1.2 — From problem to code: the three OO activities
flowchart LR
  P[Shop's problem] --> A[OOA]
  A --> D[OOD]
  D --> O[OOP]
  O --> S[Working POS]
  A -.-> A1[Use cases, domain model]
  D -.-> D1[Class and interaction diagrams]
  O -.-> O1[C# classes]
```

Figure 1.2 shows the flow, with the main output of each activity. In real projects these activities are **not** done once in a straight line: a team analyzes, designs and codes a small part, learns from it, and repeats for the next part. Unit 2 calls this iterative way of working the Unified Process.

### Reading the C# in these notes
C# reads almost like Java. A **property** such as `public decimal Price { get; set; }` is a field with built-in getter and setter. `class CashPayment : Payment` means "extends". A method a subclass may replace is `abstract` or `virtual`, and the replacement says `override`. Statements at the top of `Program.cs`, outside any class, are the program's `Main`. Method names use C# PascalCase (`MakeNewSale()`); Larman's book writes them in Java camelCase (`makeNewSale()`). To run a program: `dotnet new console`, paste the code into `Program.cs`, then `dotnet run`. Programs 1.2, 1.3, 1.5 and 1.6 reuse classes from Program 1.1; paste them in where the comment says so.

::: {.example title="From one requirement to code"}
Requirement: *"The register shall show the subtotal, the 13% VAT and the total of the current sale."* The customer buys 4 packets of instant noodles (NPR 25 each) and 1 bottle of cooking oil (NPR 290).

1. **OOA, find the concepts.** The real things named are *register*, *sale*, *product* and the sale's *lines*. A sale contains line items; each refers to one product and a quantity.
2. **OOD, give each job to the object that has the information.** A line item knows its product and quantity, so it works out its own subtotal. A sale knows its line items, so it adds their subtotals and the VAT. So `SalesLineItem` gets `GetSubtotal()`; `Sale` gets `GetSubtotal()`, `GetVat()` and `GetTotal()`.
3. **OOP, translate the design into C#.** The result is Program 1.1. Money uses `decimal`, which stores rupees and paisa exactly; `double` would add tiny rounding errors.
4. **Check by hand.** Subtotal = 4 × 25 + 1 × 290 = NPR 390.00. VAT = 13% of 390 = NPR 50.70. Total = 390 + 50.70 = NPR 440.70. The program agrees.
:::

```csharp
// Program 1.1 — OOP: the design "a Sale knows its line items and works out its total"
var sale = new Sale();
sale.AddLineItem(new ProductDescription(1001, "Instant noodles", 25m), 4);
sale.AddLineItem(new ProductDescription(1004, "Cooking oil 1 L", 290m), 1);

Console.WriteLine($"Subtotal: NPR {sale.GetSubtotal():F2}");
Console.WriteLine($"VAT 13%:  NPR {sale.GetVat():F2}");
Console.WriteLine($"Total:    NPR {sale.GetTotal():F2}");

public class ProductDescription
{
    public int ItemID { get; }
    public string Description { get; }
    public decimal Price { get; set; }

    public ProductDescription(int itemID, string description, decimal price)
    {
        ItemID = itemID;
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

    public decimal GetSubtotal() => Product.Price * Quantity;
}

public class Sale
{
    private const decimal VatRate = 0.13m;
    private readonly List<SalesLineItem> lineItems = new();

    public void AddLineItem(ProductDescription product, int quantity) =>
        lineItems.Add(new SalesLineItem(product, quantity));

    public decimal GetSubtotal() => lineItems.Sum(item => item.GetSubtotal());
    public decimal GetVat() => Math.Round(GetSubtotal() * VatRate, 2);
    public decimal GetTotal() => GetSubtotal() + GetVat();
}
```

Output:

```text
Subtotal: NPR 390.00
VAT 13%:  NPR 50.70
Total:    NPR 440.70
```

The top-level code only *asks* the sale: step 2's design, visible in code.

### Why object-oriented, not structured?
Before OO methods, most teams used **structured analysis and design**, which you may meet in Software Engineering this semester.

::: definition
**Structured (function-oriented) development** decomposes a system into a hierarchy of functions that act on separate, shared data. **Object-oriented development** decomposes a system into objects, each of which holds its own data together with the operations on that data.
:::

```mermaid
%% caption: Figure 1.3 — Two ways to decompose the POS
flowchart TB
  subgraph S[Structured: functions]
    direction TB
    S0[Process sale] --> S1[Read item]
    S0 --> S2[Compute total]
    S0 --> S3[Print receipt]
  end
  subgraph O[Object-oriented: objects]
    direction TB
    O0[Register] --> O1[Sale]
    O1 --> O2[SalesLineItem]
    O2 --> O3[ProductDescription]
  end
  S ~~~ O
```

In Figure 1.3 the structured side asks "what are the *steps*?"; the OO side asks "what are the *things*, and what does each know and do?". Things in a shop change less often than the steps people follow, so an OO structure tends to stay stable when requirements change.

| Criterion | Structured development | Object-oriented development |
|---|---|---|
| Basic unit | Function (procedure) | Object (data + operations) |
| Decomposition | Top-down, by steps | By domain concepts |
| Data | Often global or shared, passed between functions | Hidden inside the object that owns it |
| Effect of a change | A change in a data format can ripple through many functions | Usually stays inside one class |
| Typical diagrams | Data-flow diagram, structure chart | UML use case, class and sequence diagrams |
| Fit | Small, stable, calculation-heavy programs | Large systems whose requirements change |

OO is not always better: a small temperature converter needs no class model. OOAD pays off when a system is large, long-lived and changing, like a POS.

::: {.try title="Add cash payment to the design"}
New requirement: *"For cash, the system shall show the change."* The customer above hands over NPR 500.

1. **OOA (done):** the new concept is a *payment*, with an amount tendered (the money handed over); it pays for one sale.
2. **OOD (your turn):** which object should work out the change, and what does it need from which other object?
3. **OOP (your turn):** write a class `CashPayment` for Program 1.1 that does this, and work out the change by hand.
:::

::: misconception
**"OOAD means drawing UML diagrams."** OOAD books are full of diagrams, so this is tempting. But diagrams only record *thinking*. The real work is deciding which concepts matter and which object is responsible for what. You can do good OOAD on a whiteboard and bad OOAD in perfect UML.

**"First all the analysis, then all the design, then all the coding."** Tidy, but requirements change while you work, so OO projects repeat the three in short cycles (Unit 2).
:::

::: keyidea
OOA finds the objects in the *problem*, OOD invents software objects and gives them responsibilities, and OOP writes those objects in code.
:::

::: check
1. A student codes C# classes for a hostel booking system before talking to the warden. Which activity was skipped, and what can go wrong?
2. Classify each as an output of OOA, OOD or OOP: (a) a written Process Sale story, (b) a C# class `Register`, (c) a diagram showing that `Register` sends `MakeLineItem` to `Sale`.
3. Why is an OO POS usually easier to change than a structured one when a payment method is added?
:::

## 1.2 Basic concepts of OOAD (Object, Class, Abstraction, Encapsulation, Polymorphism, Hierarchy, Modularity, Object Interaction, Interface, Implementation)
A real POS has hundreds of classes by many programmers. Without rules, changing the VAT rate can break receipt printing. These concepts are the rules. Grady Booch calls abstraction, encapsulation, modularity and hierarchy the four **major elements** of the *object model*; three minor ones (typing, concurrency, persistence) are useful but not essential.

### Object
::: definition
An **object** is a thing with **state** (the data it holds at a moment), **behavior** (what it can do, through its operations) and **identity** (what makes it *this* object and not another, even if the data is the same).
:::

Sale number 1043 at counter 2 is an object. Its state is "3 line items, not yet paid"; its behavior is "add a line item", "calculate the total"; its identity keeps it *that* sale even if another sale has the same items. In OOA an object is a real thing in the shop; in OOP it is memory created with `new`. Program 1.2 shows identity.

```csharp
// Program 1.2 — State, behavior and identity of objects
var a = new ProductDescription(1003, "Biscuits", 45m);
var b = new ProductDescription(1003, "Biscuits", 45m);
var c = a;                       // c refers to the SAME object as a

Console.WriteLine(a == b);       // two objects with equal state
Console.WriteLine(a == c);       // one object, two names

c.Price = 50m;                   // change state through c ...
Console.WriteLine(a.Price);      // ... and a sees it: same object
Console.WriteLine(b.Price);      // b is a different object

// paste ProductDescription here from Program 1.1
```

Output:

```text
False
True
50
45
```

`a == b` is `False`: two different objects with equal state. `a == c` is `True`: two names for one object, so a price change through `c` is seen through `a`.

### Class
::: definition
A **class** is a description of a set of objects that share the same attributes, operations and relationships. Each object of the class is an **instance** of it.
:::

`ProductDescription` is a class; "Biscuits, NPR 45" and "Toothpaste, NPR 150" are two of its instances.

| Criterion | Class | Object |
|---|---|---|
| What it is | A description, a template | One instance of that description |
| When it exists | Written in the source code | Created at run time with `new` |
| How many | One per kind of thing | Any number |
| Has state? | No (only the *kinds* of data) | Yes (actual values) |
| POS example | `Sale` | Sale number 1043 |

### Abstraction
::: definition
**Abstraction** is showing the essential characteristics of a thing, *for a given purpose*, and ignoring the rest.
:::

A tube of toothpaste has a color, a weight, a flavor, a supplier and an expiry date. The checkout needs only its item ID, description and price, so `ProductDescription` keeps only those. The warehouse needs the quantity in stock and the reorder level instead. Each view fits its purpose.

```mermaid
%% caption: Figure 1.4 — One real product, two abstractions
flowchart LR
  R[Real toothpaste tube] --> P[POS: ProductDescription]
  R --> W[Inventory: StockItem]
  P -.-> P1[itemID, description, price]
  W -.-> W1[itemID, quantityOnHand, reorderLevel]
```

Good abstraction is the first skill of OOA: choosing what to leave out.

### Encapsulation
::: definition
**Encapsulation** is keeping an object's data and the operations on that data together, and hiding the inner details so that other objects can use the object only through its public operations. Hiding the details is also called **information hiding**.
:::

Abstraction decides *what* the outside sees; encapsulation *enforces* it by hiding the rest. The benefit is control: the object checks every change to its own data. A sale has two rules: a quantity is at least 1, and nothing is added after the sale is complete. A rule that must always hold for an object is an **invariant**. In Program 1.3 the line-item list is `private`, so the only way in is `AddLineItem`, which checks both rules.

```csharp
// Program 1.3 — Encapsulation: the Sale guards its own line items
var soap = new ProductDescription(1002, "Bathing soap", 60m);
var biscuits = new ProductDescription(1003, "Biscuits", 45m);

var sale = new Sale();
sale.AddLineItem(soap, 3);

try { sale.AddLineItem(biscuits, -2); }
catch (ArgumentOutOfRangeException ex) { Console.WriteLine($"Rejected: {ex.Message}"); }

sale.Complete();
try { sale.AddLineItem(biscuits, 1); }
catch (InvalidOperationException ex) { Console.WriteLine($"Rejected: {ex.Message}"); }

Console.WriteLine($"Line items: {sale.LineItemCount}, subtotal NPR {sale.GetSubtotal():F2}");
// sale.lineItems.Clear();   // compile error CS0122: 'Sale.lineItems' is inaccessible

public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();   // hidden from other classes
    public bool IsComplete { get; private set; }               // others may read, not write

    public void AddLineItem(ProductDescription product, int quantity)
    {
        if (IsComplete)
            throw new InvalidOperationException("the sale is already complete.");
        if (quantity <= 0)
            throw new ArgumentOutOfRangeException(nameof(quantity), "quantity must be at least 1.");
        lineItems.Add(new SalesLineItem(product, quantity));
    }

    public void Complete() => IsComplete = true;
    public int LineItemCount => lineItems.Count;
    public decimal GetSubtotal() => lineItems.Sum(item => item.GetSubtotal());
}

// ProductDescription and SalesLineItem: paste them here from Program 1.1
```

Output:

```text
Rejected: quantity must be at least 1. (Parameter 'quantity')
Rejected: the sale is already complete.
Line items: 1, subtotal NPR 180.00
```

Both wrong calls are refused; only the 3 soaps (3 × 60 = NPR 180.00) are in the sale. Remove the `//` before `sale.lineItems.Clear();` and the program no longer compiles: the compiler itself protects the sale.

::: {.interactive file="pos-sale-objects.html"}
Start a sale, enter items 1001 × 4, 1002 × 3 and 1003 × 2, and end the sale. Predict the total and the change, then press `payment.Authorize()` with NPR 500 cash. Next, press Reset, untick encapsulation, run the same sale again up to `EndSale()`, and set line 1's quantity to −4 with the direct-access button. What happens to the total, and which rules are broken?
:::

### Modularity
::: definition
**Modularity** is dividing a system into separate parts (**modules**) that can be built and changed fairly independently. A good module is **cohesive** (everything in it is about one job) and **loosely coupled** (it depends on few other modules).
:::

In C#, a module is usually a *namespace* or an *assembly* (a `.dll`). Figure 1.5 shows four possible POS modules.

```mermaid
%% caption: Figure 1.5 — Possible modules of the POS
flowchart LR
  S[Sales: Register, Sale, SalesLineItem] --> C[Catalog: ProductCatalog, ProductDescription]
  S --> P[Payments: Payment and kinds]
  S --> I[Inventory: StockItem]
```

The Payments team can add a new wallet without touching Catalog, so a large team can work in parallel.

### Hierarchy
::: definition
**Hierarchy** is a ranking or ordering of abstractions. The two most important kinds are the **"is-a" hierarchy** (generalization, which programmers implement with inheritance) and the **"part-of" hierarchy** (aggregation, where one object is made of others).
:::

*Is-a*: cash, card and wallet payments are each **a** payment; the general class `Payment` holds what they share (an amount). *Part-of*: a sales line item is **part of** a sale.

```mermaid
%% caption: Figure 1.6 — "Is-a" and "part-of" hierarchies in the POS
classDiagram
  Payment <|-- CashPayment
  Payment <|-- CardPayment
  Payment <|-- WalletPayment
  Sale *-- SalesLineItem
  SalesLineItem --> ProductDescription
  class Payment {
    +Amount
    +Authorize()
  }
```

Unit 2 teaches this UML notation. For now, read the hollow triangle as "is a kind of" and the filled diamond as "is made of". The filled diamond is **composition**, a strong kind of aggregation in which each part belongs to one whole. The plain arrow from `SalesLineItem` to `ProductDescription` is not a hierarchy: a line item only refers to a product (an *association*, Unit 2).

### Polymorphism
::: definition
**Polymorphism** (Greek for "many forms") means that the same message, sent to objects of different classes, makes each object respond in its own way. The sender does not need to know the exact class of the receiver.
:::

At the end of a sale the register tells the payment "authorize yourself". Cash works out change; a card asks the external *Payment Authorization Service*; a wallet sends a request to the customer's phone. One message, `Authorize()`, and the right code runs. In Program 1.4 the loop variable has type `Payment`, yet each object runs its own `override`, chosen at run time by the object's real class (*dynamic binding*).

```csharp
// Program 1.4 — Hierarchy and polymorphism: one message, three behaviors
List<Payment> payments =
[
    new CashPayment(500m, 418.10m),
    new CardPayment(418.10m, "4111"),
    new WalletPayment(418.10m, "98XXXXXX21"),
];

foreach (Payment p in payments)
    Console.WriteLine(p.Authorize());     // which Authorize() runs? decided at run time

public abstract class Payment
{
    public decimal Amount { get; }
    protected Payment(decimal amount) => Amount = amount;
    public abstract string Authorize();   // every payment can do it, each in its own way
}

public class CashPayment : Payment
{
    private readonly decimal saleTotal;
    public CashPayment(decimal tendered, decimal saleTotal) : base(tendered) => this.saleTotal = saleTotal;
    public override string Authorize() => Amount >= saleTotal
        ? $"Cash: NPR {Amount:F2} received, change NPR {Amount - saleTotal:F2}"
        : $"Cash: NPR {Amount:F2} is less than NPR {saleTotal:F2}, refused";
}

public class CardPayment : Payment
{
    private readonly string lastFour;
    public CardPayment(decimal amount, string lastFour) : base(amount) => this.lastFour = lastFour;
    public override string Authorize() => $"Card: NPR {Amount:F2} sent to bank for card ending {lastFour}";
}

public class WalletPayment : Payment
{
    private readonly string walletId;
    public WalletPayment(decimal amount, string walletId) : base(amount) => this.walletId = walletId;
    public override string Authorize() => $"Wallet: NPR {Amount:F2} payment request sent to {walletId}";
}
```

Output:

```text
Cash: NPR 500.00 received, change NPR 81.90
Card: NPR 418.10 sent to bank for card ending 4111
Wallet: NPR 418.10 payment request sent to 98XXXXXX21
```

Without polymorphism the register needs an `if`/`else` chain on the payment type, edited for every new method. With it, you add a subclass and the register does not change.

::: {.try title="Add a gift voucher"}
For Dashain, a customer pays the whole NPR 418.10 with gift voucher `DASHAIN-500`.

1. A voucher payment *is a* payment, so the class starts `public class GiftVoucherPayment : Payment`.
2. It remembers the code in a private field `voucherCode`; its constructor passes the amount to `base(amount)`.
3. Your turn: write the `Authorize()` method so that it returns `Voucher: NPR 418.10 redeemed from voucher DASHAIN-500`.
4. Your turn: which lines of Program 1.4 outside your new class must change to pay with a voucher? Which must *not* change?
:::

### Interface and implementation
::: definition
The **interface** of a class is its outside view: the operations other objects may call, with their parameters and results. The **implementation** is its inside view: the hidden data and the code that makes those operations work. In C#, the keyword `interface` declares an interface on its own, usually with no implementation (C# 8 and later allow default methods, which we do not use); a class that **implements** it supplies the code.
:::

Booch calls the interface an object's *outside view* and the implementation its *inside view*. Users depend only on the interface, so the implementation can change freely: tax rules may change, and a test version may need no tax at all. In Program 1.5, `Sale` knows only the interface `ITaxCalculator`, and two implementations plug in without any change to `Sale`.

```csharp
// Program 1.5 — Interface versus implementation: Sale depends only on ITaxCalculator
var vatSale = new Sale(new VatCalculator());
var testSale = new Sale(new NoTaxCalculator());

foreach (var sale in new[] { vatSale, testSale })
{
    sale.AddLineItem(new ProductDescription(1005, "Toothpaste", 150m), 2);
    Console.WriteLine($"{sale.TaxName,-8} total NPR {sale.GetTotal():F2}");
}

public interface ITaxCalculator          // the interface: WHAT a tax calculator offers
{
    string Name { get; }
    decimal TaxFor(decimal amount);
}

public class VatCalculator : ITaxCalculator          // one implementation: HOW
{
    public string Name => "VAT 13%";
    public decimal TaxFor(decimal amount) => Math.Round(amount * 0.13m, 2);
}

public class NoTaxCalculator : ITaxCalculator        // another implementation
{
    public string Name => "No tax";
    public decimal TaxFor(decimal amount) => 0m;
}

public class Sale
{
    private readonly ITaxCalculator tax;
    private readonly List<SalesLineItem> lineItems = new();
    public Sale(ITaxCalculator tax) => this.tax = tax;

    public void AddLineItem(ProductDescription product, int quantity) =>
        lineItems.Add(new SalesLineItem(product, quantity));

    public string TaxName => tax.Name;
    public decimal GetSubtotal() => lineItems.Sum(item => item.GetSubtotal());
    public decimal GetTotal() => GetSubtotal() + tax.TaxFor(GetSubtotal());
}

// ProductDescription and SalesLineItem: paste them here from Program 1.1
```

Output:

```text
VAT 13%  total NPR 339.00
No tax   total NPR 300.00
```

Two toothpastes cost 2 × 150 = NPR 300. With `VatCalculator`, tax is 13% of 300 = NPR 39, so the total is NPR 339.00; with `NoTaxCalculator` it stays NPR 300.00.

### Object interaction
::: definition
**Object interaction** is objects working together by sending **messages** to each other. A message is a request from one object to another to run one of its operations (in C#, a method call).
:::

No single big object does Process Sale. Figure 1.7 shows one "enter item" step as a **sequence diagram**: time runs downwards; each arrow is a message.

```mermaid
%% caption: Figure 1.7 — Messages for one "enter item" step
sequenceDiagram
  participant Cashier
  participant R as Register
  participant C as ProductCatalog
  participant S as Sale
  participant L as SalesLineItem
  Cashier->>R: EnterItem(1001, 4)
  R->>C: GetProductDescription(1001)
  C-->>R: Instant noodles, NPR 25
  R->>S: MakeLineItem(desc, 4)
  S->>L: new SalesLineItem(desc, 4)
```

::: {.example title="Tracing Process Sale through the objects"}
Program 1.6 runs Process Sale: 4 noodles, 3 soaps and 2 biscuits, paid with NPR 500 cash.

1. `register.MakeNewSale()`: the register creates a `Sale` and remembers it as the current sale.
2. `register.EnterItem(1001, 4)`: the register does not know prices, so it sends `GetProductDescription(1001)` to the catalog, then `MakeLineItem` to the sale, which creates a `SalesLineItem` (part-of hierarchy). Line subtotal 4 × 25 = NPR 100.00.
3. The same messages repeat for soap (3 × 60 = NPR 180.00) and biscuits (2 × 45 = NPR 90.00).
4. `register.EndSale()`: the register asks the sale for `GetSubtotal()`, `GetVat()` and `GetTotal()`. Subtotal = 100 + 180 + 90 = NPR 370.00; VAT = 13% of 370 = NPR 48.10; total = NPR 418.10. The sale's list stays private (encapsulation).
5. `register.MakePayment(500m)`: change = 500 − 418.10 = NPR 81.90.
:::

```csharp
// Program 1.6 — Object interaction: Process Sale as messages between objects
var catalog = new ProductCatalog();
var register = new Register(catalog);

register.MakeNewSale();
register.EnterItem(1001, 4);   // instant noodles
register.EnterItem(1002, 3);   // bathing soap
register.EnterItem(1003, 2);   // biscuits
register.EndSale();
register.MakePayment(500m);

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

    public ProductDescription GetProductDescription(int itemID) => products[itemID];
}

public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();
    public void MakeLineItem(ProductDescription desc, int quantity) =>
        lineItems.Add(new SalesLineItem(desc, quantity));

    public decimal GetSubtotal() => lineItems.Sum(item => item.GetSubtotal());
    public decimal GetVat() => Math.Round(GetSubtotal() * 0.13m, 2);
    public decimal GetTotal() => GetSubtotal() + GetVat();
}

public class Register
{
    private readonly ProductCatalog catalog;
    private Sale? currentSale;
    public Register(ProductCatalog catalog) => this.catalog = catalog;

    private Sale CurrentSale => currentSale ?? throw new InvalidOperationException("no sale in progress.");

    public void MakeNewSale() => currentSale = new Sale();

    public void EnterItem(int itemID, int quantity)
    {
        ProductDescription desc = catalog.GetProductDescription(itemID);   // ask the catalog
        CurrentSale.MakeLineItem(desc, quantity);                          // tell the sale
        Console.WriteLine($"{desc.Description,-16}{quantity,3} x {desc.Price,6:F2} = {desc.Price * quantity,7:F2}");
    }

    public void EndSale()
    {
        Console.WriteLine($"{"Subtotal",-29}{CurrentSale.GetSubtotal(),8:F2}");
        Console.WriteLine($"{"VAT 13%",-29}{CurrentSale.GetVat(),8:F2}");
        Console.WriteLine($"{"Total",-29}{CurrentSale.GetTotal(),8:F2}");
    }

    public void MakePayment(decimal tendered) =>
        Console.WriteLine($"{"Cash",-29}{tendered,8:F2}\n{"Change",-29}{tendered - CurrentSale.GetTotal(),8:F2}");
}

// ProductDescription and SalesLineItem: paste them here from Program 1.1
```

Output:

```text
Instant noodles   4 x  25.00 =  100.00
Bathing soap      3 x  60.00 =  180.00
Biscuits          2 x  45.00 =   90.00
Subtotal                       370.00
VAT 13%                         48.10
Total                          418.10
Cash                           500.00
Change                          81.90
```

::: misconception
**"Encapsulation means a private field plus a public getter and setter for each."** IDEs generate these in one click, so it is tempting. But a public setter on every field lets anyone change anything: no hiding at all. Encapsulation means offering *meaningful operations* (`AddLineItem`, `Complete`) that keep the object's rules.

**"Abstraction and encapsulation are the same."** Abstraction *chooses* what the outside sees; encapsulation *hides and protects* the rest.
:::

::: keyidea
Objects hide their data behind an interface (encapsulation), keep only what matters (abstraction), fall into kinds and parts (hierarchy), answer the same message in their own ways (polymorphism), and get work done by sending messages to each other (interaction).
:::

::: check
1. A programmer makes `Sale`'s list of line items `public` "to save time". Describe one bug this could allow, and name the concept that is broken.
2. Sagarmatha Mart adds payment by QR code. Using Program 1.4, explain which concept means the `foreach` loop needs no change.
3. Is `ITaxCalculator` in Program 1.5 an abstraction, an interface, or both? Explain in two sentences.
4. In Program 1.4, change the first payment to `new CashPayment(400m, 418.10m)`. What is the first line printed, and whose `Authorize()` produced it?
:::

## Connections
**Unit 2** introduces UML, the notation behind Figures 1.6 and 1.7, and the Unified Process, in which OOA, OOD and OOP repeat. **Unit 3** does OOA on Sagarmatha Mart. **Unit 4** does OOD with patterns. **Unit 5** turns the design into C# and handles errors such as the exceptions in Program 1.3.

Software Engineering this semester teaches requirements and life cycles; OOAD is one way to carry out their analysis and design phases. Your C++ and Java courses taught the *syntax* of classes; this course teaches *when and why* to use them.

## Summary
- OOA describes the domain's concepts (domain model); OOD gives software objects responsibilities (class and interaction diagrams); OOP codes them.
- OO development decomposes a system by concepts, structured development by functions; OO structures change less when requirements change.
- An object has state, behavior and identity; a class describes a set of objects, its instances.
- Abstraction keeps only what matters for a purpose; encapsulation lets only an object's own operations change its data.
- Modularity splits a system into cohesive, loosely coupled parts; hierarchy orders abstractions as "is-a" or "part-of".
- Polymorphism lets one message, such as `Authorize()`, behave differently in different classes, so new kinds need no change to the sender.
- The interface is what an object offers; the implementation is how, and it can change without affecting users.
- Objects get work done by sending messages to each other.

## Key terms
| Term | Meaning |
|---|---|
| Object-oriented analysis (OOA) | Studying a problem by describing the concepts of its domain. |
| Object-oriented design (OOD) | Planning a solution as collaborating software objects with responsibilities. |
| Object-oriented programming (OOP) | Implementing a design as cooperating objects. |
| Problem domain | The real-world area the software serves. |
| Structured development | Decomposing a system into functions that act on shared data. |
| Object | A thing with state, behavior and identity. |
| Class | A description of a set of similar objects, its instances. |
| Abstraction | Showing only the characteristics that matter for a given purpose. |
| Encapsulation | Keeping data and operations together and hiding the inner details. |
| Invariant | A rule that must always be true for an object, such as "quantity ≥ 1". |
| Modularity | Dividing a system into cohesive, loosely coupled modules. |
| Hierarchy | A ranking of abstractions: "is-a" (generalization) or "part-of" (aggregation). |
| Polymorphism | One message, different behavior in different classes. |
| Interface | The outside view of a class: the operations it offers. |
| Implementation | The inside view: hidden data and the code of the operations. |
| Object interaction | Objects working together by sending messages. |
| Message | A request to another object to run one of its operations. |

## Practice questions

### Short answer
**Q1.** Define object-oriented analysis. *[2 marks · Remember]*

**Q2.** List the three properties that every object has. *[2 marks · Remember]*

**Q3.** Differentiate between a class and an object with one example. *[2 marks · Understand]*

**Q4.** What is polymorphism? Give one example from a supermarket system. *[2 marks · Understand]*

**Q5.** Distinguish the interface of a class from its implementation. *[2 marks · Understand]*

**Q6.** A `BankAccount` class has a public field `balance`. Which OO concept does this weaken, and why? *[2 marks · Apply]*

**Q7.** What does this program print? Explain each line. *[2 marks · Apply]*

```csharp
// Question 7 — Program 1.2 with one extra line
var a = new ProductDescription(1003, "Biscuits", 45m);
var b = new ProductDescription(1003, "Biscuits", 45m);
var c = a;
b = a;                           // the extra line
Console.WriteLine(a == b);
Console.WriteLine(a == c);
c.Price = 50m;
Console.WriteLine(a.Price);
Console.WriteLine(b.Price);

// paste ProductDescription here from Program 1.1
```

### Medium answer
**Q8.** Explain OOA, OOD and OOP, showing how the output of each becomes the input of the next. *[5 marks · Understand]*

**Q9.** Compare structured and object-oriented approaches to software development. *[5 marks · Analyze]* *(links Software Engineering)*

**Q10.** What is encapsulation? Explain with a short C# example how it protects an object's data. *[5 marks · Apply]*

**Q11.** Explain hierarchy in OOAD. Distinguish the "is-a" and "part-of" hierarchies with examples from a POS system. *[5 marks · Understand]*

**Q12.** A teammate writes this `Sale` class for the POS. Judge its encapsulation and its cohesion, and propose a better design. *[5 marks · Evaluate]*

```csharp
public class Sale
{
    public List<SalesLineItem> Items = new();
    public decimal Total;
    public void PrintReceipt() { foreach (var item in Items) Console.WriteLine(item.Product.Description); }
    public bool ChargeCard(string cardNumber) => cardNumber.Length == 16;   // talks to the bank
}
```

### Long answer
**Q13.** Explain the basic concepts of OOAD: abstraction, encapsulation, modularity, hierarchy, polymorphism and object interaction. Illustrate each with an example. *[10 marks · Understand]*

**Q14.** *(Case)* A college canteen wants a billing system. The cashier enters a student's items from the menu (momo, chowmein, tea), the system shows the bill, and the student pays by cash or mobile wallet. (a) Identify five classes and say what each is responsible for. (b) Show one "is-a" and one "part-of" hierarchy. (c) Explain where encapsulation and polymorphism would help, with a short C# sketch for the payment classes. (d) Explain OOA, OOD and OOP for this system. *[10 marks · Apply]* *(links Software Engineering)*

## Answers

### Before you start
1. A class is a description or template; an object is one instance of it, with real values. In a college library, `Book` is a class; the copy of "Data Structures" with accession number 2231 is an object.
2. `private` makes a field visible only inside its own class. You use it so that other classes cannot change the data directly and must go through methods that can check the change.
3. A requirement is a statement of something the system must do, or a quality it must have. Example: "The system shall let a librarian issue a book to a member and record the due date."

### 1.1 Introduction to OOAD (OOA, OOD and OOP)
1. The student skipped analysis (OOA), and largely design too. Without understanding the hostel's real concepts and rules (rooms, beds, fees, check-in rules), the classes may model the wrong things, and much code will have to be rewritten once the warden explains the real process.
2. (a) OOA (requirements analysis): a use case describes the problem from the user's view. (b) OOP: it is code. (c) OOD: it shows how software objects collaborate.
3. In an OO POS, each payment method is a class behind a common `Payment` type. A new method is a new class; the code that uses payments does not change. In a structured POS, the payment logic is spread across functions with `if`/`else` on the payment type, and every such function must be found and edited.

**Your turn:** In OOD, the change depends on the money tendered (known by the payment) and the sale total (known by the sale). Give the job to `CashPayment`, which asks the `Sale` for its total. Code to add to Program 1.1:

```csharp
// Add to Program 1.1, below the other classes
public class CashPayment
{
    public decimal AmountTendered { get; }
    public CashPayment(decimal amountTendered) => AmountTendered = amountTendered;
    public decimal ChangeFor(Sale sale) => AmountTendered - sale.GetTotal();   // the payment asks the sale
}
```

By hand: change = 500 − 440.70 = NPR 59.30. Adding `Console.WriteLine($"Change:   NPR {new CashPayment(500m).ChangeFor(sale):F2}");` after the `Total` line at the top of Program 1.1 prints `Change:   NPR 59.30`.

### 1.2 Basic concepts of OOAD (Object, Class, Abstraction, Encapsulation, Polymorphism, Hierarchy, Modularity, Object Interaction, Interface, Implementation)
1. Any code could then call `sale.lineItems.Add(...)` with a quantity of −4, or add items after the sale is complete and paid, so the receipt and the money no longer match. The broken concept is encapsulation (information hiding): `Sale` can no longer keep its invariants.
2. Polymorphism. The loop sends `Authorize()` to each `Payment`; a new `QrPayment : Payment` class supplies its own override, and the correct method is chosen at run time, so the loop is unchanged.
3. Both. It is an interface because it declares *what* a tax calculator offers (`Name`, `TaxFor`) with no code. It is also an abstraction, because it keeps only what `Sale` needs to know about tax and ignores how any rate is calculated.
4. `Cash: NPR 400.00 is less than NPR 418.10, refused`. The object is a `CashPayment`, so its override of `Authorize()` runs (dynamic binding), and 400 < 418.10 selects the refusal.

**Your turn:**

```csharp
// Add to Program 1.4, below the other classes
public class GiftVoucherPayment : Payment
{
    private readonly string voucherCode;
    public GiftVoucherPayment(decimal amount, string voucherCode) : base(amount) => this.voucherCode = voucherCode;
    public override string Authorize() => $"Voucher: NPR {Amount:F2} redeemed from voucher {voucherCode}";
}
```

To use it, only the list at the top of Program 1.4 changes: add `new GiftVoucherPayment(418.10m, "DASHAIN-500"),`. The `foreach` loop and the `Payment` class do **not** change. The new line printed is `Voucher: NPR 418.10 redeemed from voucher DASHAIN-500`.

### Practice questions
**Q1.** Object-oriented analysis is studying a problem and its requirements by finding the objects and concepts of the problem domain and describing them, mainly in a domain model. It describes *what* the problem is, not the software solution.

**Q2.** State (the data it holds), behavior (the operations it can perform) and identity (what makes it distinct from every other object, even one with equal state). Example: sale number 1043 has the state "3 line items, not paid", the behavior "add a line item", and stays a different sale from 1044 even if both hold the same items.

**Q3.** A class is a description of a set of objects with the same attributes and operations; an object is one instance of it with actual values. Example: `Sale` is a class; sale number 1043 at counter 2 is an object.

**Q4.** Polymorphism means the same message makes objects of different classes respond in their own ways. Example: the register sends `Authorize()` to a payment; a cash payment computes change, a card payment contacts the bank, a wallet payment sends a request to the phone.

**Q5.** The interface is the outside view: the operations a class offers, with their parameters and results. The implementation is the inside view: the hidden data and code that perform those operations. Users depend only on the interface, so the implementation can change.

**Q6.** It weakens encapsulation. Any code can set `balance` to any value (even negative) without going through `Deposit` or `Withdraw`, so the class cannot enforce its rules. For example, a careless line `account.balance = -5000;` in some report class would be accepted silently. Making `balance` private, with checking methods, fixes it.

**Q7.** It prints:

```text
True
True
50
50
```

After `b = a`, all three names refer to the *same* object (the second "Biscuits" object is no longer used), so `a == b` and `a == c` are both `True` (identity). Changing the price through `c` changes that one object, so both `a.Price` and `b.Price` are 50.

**Q8.** Marking points:

- Definition of OOA with its outputs (use cases, domain model). (1)
- Definition of OOD with its outputs (class and interaction diagrams). (1)
- Definition of OOP. (1)
- How each output feeds the next: domain concepts inspire design classes; design diagrams are translated into code. (1)
- Example and note that the activities are repeated in iterations. (1)

Model answer: Object-oriented analysis (OOA) studies the problem domain. The analyst reads the requirements and finds the important concepts and their relationships. For a supermarket, these are Sale, Product, Payment and Register. The outputs are use cases, such as Process Sale, and a domain model that shows these real-world concepts. OOA describes *what* the problem is; it contains no code.

Object-oriented design (OOD) takes the domain model and use cases as input. The designer creates software classes, often named after the domain concepts, and gives each one responsibilities. For example, because a sale knows its line items, the `Sale` class is given the job of calculating the total. The outputs are class diagrams and interaction diagrams that show which object sends which message.

Object-oriented programming (OOP) takes the design diagrams as input and writes the classes in a language such as C#. Each design class becomes a C# class, each operation a method, and each message a method call. With a good design, this is mostly translation.

For example, the domain concept *Sale* found in OOA becomes the design class `Sale` with a `GetTotal()` responsibility in OOD, and then `public decimal GetTotal() => GetSubtotal() + GetVat();` in OOP.

So the chain is: requirements → OOA (domain model) → OOD (design classes and interactions) → OOP (code). In practice, the chain repeats in short iterations: a team analyzes, designs and codes one part, learns from it, and then repeats for the next part.

**Q9.** Marking points:

- Structured: decomposition by functions/processes, data separate. (1)
- OO: decomposition by objects that combine data and operations. (1)
- At least three criteria compared (data handling, effect of change, diagrams). (2)
- Judgement of when each fits. (1)

Model answer: Structured development, also called function-oriented development, breaks a system into a hierarchy of functions. Each function performs one step, and data flows between functions or is kept in shared structures. Its typical diagrams are data-flow diagrams and structure charts.

Object-oriented development breaks a system into objects. Each object holds its own data together with the operations on that data, and objects cooperate by sending messages. Its typical diagrams are UML use case, class and sequence diagrams.

| Criterion | Structured | Object-oriented |
|---|---|---|
| Basic unit | Function | Object (data + operations) |
| Decomposition | By steps, top-down | By domain concepts |
| Data | Shared, passed around | Hidden inside its object |
| Effect of change | May ripple through many functions | Usually stays in one class |
| Typical diagrams | Data-flow diagram, structure chart | UML use case, class, sequence |

Data handling is the biggest difference: in a structured POS, the list of sold items may be a shared array that many functions read and change, so one wrong function can corrupt it; in an OO POS the list is private to `Sale`. In a supermarket POS, adding a new payment method in a structured design means editing every function that checks the payment type. In an OO design, you add one new `Payment` subclass. Because concepts such as products and sales change less often than procedures, OO structures are more stable for large, long-lived systems. Structured development is still a good fit for small, stable, calculation-heavy programs. In short, the choice depends on the size of the system, how long it will live and how often its requirements will change; for a supermarket POS, all three point to OO.

**Q10.** Marking points:

- Definition: data and operations bundled, details hidden, access only through public operations. (1)
- Benefit: the object can enforce its own rules (invariants); other code cannot corrupt the data. (1)
- Correct C# example with a private field and a checking method. (2)
- Explanation of what the example prevents. (1)

Model answer: Encapsulation means keeping an object's data and the operations on that data together in one class, and hiding the inner details so that other objects can use the object only through its public operations. Hiding the details is also called information hiding. The main benefit is control: since only the object's own methods can change its data, the object can check every change and keep its rules true at all times.

Example: a supermarket sale must never contain a line item with a quantity of zero or less.

```csharp
public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();   // hidden

    public void AddLineItem(ProductDescription product, int quantity)
    {
        if (quantity <= 0)
            throw new ArgumentOutOfRangeException(nameof(quantity), "quantity must be at least 1.");
        lineItems.Add(new SalesLineItem(product, quantity));
    }
}
```

The list `lineItems` is `private`, so no other class can add to it or clear it; a statement such as `sale.lineItems.Clear()` does not even compile. The only way to add an item is `AddLineItem`, which rejects a bad quantity with an exception. If the list were public, any part of the program could insert a line with quantity −4 and the total would be wrong. Encapsulation also enforces the second rule of a sale in the same way: a `Complete()` method can set a private flag, and `AddLineItem` then refuses new items, so no one can change a receipt after payment. It also makes change safe: the sale could later store its items in a database instead of a list, and no other class would need to change.

**Q11.** Marking points:

- Definition of hierarchy as a ranking or ordering of abstractions. (1)
- "Is-a" (generalization/inheritance) explained with POS example. (2)
- "Part-of" (aggregation) explained with POS example. (2)

Model answer: In OOAD, hierarchy is a ranking or ordering of abstractions. It helps us manage complexity by arranging many classes into a structure that is easier to understand. There are two important kinds.

The **"is-a" hierarchy** is generalization. A general class holds what several special classes have in common, and each special class adds its own details. In a POS system, `Payment` is the general class, with an amount and an `Authorize()` operation. `CashPayment`, `CardPayment` and `WalletPayment` are special kinds: each *is a* payment. In code, this is implemented with inheritance (`class CashPayment : Payment`). Anything true of every payment is written once in `Payment`.

The **"part-of" hierarchy** is aggregation. A whole object is made of part objects. In a POS system, a `Sale` is made of `SalesLineItem` objects: each line item *is part of* a sale. A line item is not a kind of sale; it is a piece of one. In code, this is usually a field holding the parts, such as a `List<SalesLineItem>` inside `Sale`.

The test is simple: if you can say "X is a kind of Y", use generalization; if you can say "X is a part of Y", use aggregation. Confusing the two, for example making `SalesLineItem` inherit from `Sale`, gives a wrong and fragile design. UML draws a strong part-of, where each part belongs to one whole, as *composition* with a filled diamond; a sale and its line items are an example.

**Q12.** Marking points:

- Encapsulation judged weak: public `Items` and `Total` let any code add bad lines or set a wrong total. (1.5)
- Cohesion judged low: the class mixes sale data, receipt printing and bank communication. (1.5)
- A better split with each class's job (for example `Sale`, `ReceiptPrinter`, `CardPayment`). (1.5)
- Benefit of the new design stated. (0.5)

Model answer: **Encapsulation is weak.** `Items` is a public field, so any class can add a line with quantity −4, clear the list, or change it after payment. `Total` is also a public field: it can be set to any value and can disagree with the items, because nothing keeps it up to date. The sale cannot keep a single one of its rules (invariants). A better `Sale` keeps its list private, offers `AddLineItem` with checks (as in Program 1.3), and computes `Total` from the items in a read-only property, so it can never be wrong.

**Cohesion is low, so modularity is poor.** One class does three unrelated jobs: it holds sale data, it prints receipts, and it talks to the bank. A change in the receipt layout or in the bank's rules forces a change to `Sale`, and the Sales module now depends on printing and banking code. A good module is cohesive and loosely coupled.

**Better design.** Keep `Sale` for the sale's data and totals only. Move printing into a `ReceiptPrinter` class that asks the sale for its lines and total. Move bank communication into a `CardPayment` class, a subclass of `Payment`, in a separate Payments module; it knows the card number and the amount. The register sends messages to these three objects. Each class now has one job, each can change without breaking the others, and new payment kinds such as a wallet can be added beside `CardPayment` without touching `Sale`.

**Q13.** Marking points:

- Abstraction: definition and example. (1.5)
- Encapsulation: definition and example. (1.5)
- Modularity: definition with cohesion/coupling and example. (2)
- Hierarchy: both kinds with examples. (2)
- Polymorphism: definition and example. (1.5)
- Object interaction: definition and example. (1.5)

Model answer: Object-oriented analysis and design rests on a small set of concepts. Together they help us control the complexity of large systems. I use a supermarket Point-of-Sale (POS) system as the running example.

**Abstraction** is showing the essential characteristics of a thing for a given purpose and ignoring the rest. A real tube of toothpaste has a color, weight, flavor, supplier and expiry date. The checkout needs only its item ID, description and price, so the POS class `ProductDescription` keeps only these. The inventory module abstracts the same tube differently, as a `StockItem` with a quantity on hand and a reorder level. Choosing what to leave out is the first skill of analysis.

**Encapsulation** is keeping an object's data and operations together and hiding the inner details, so that other objects use it only through its public operations. A `Sale` keeps its list of line items private. The only way to add an item is `AddLineItem`, which refuses a quantity below 1 and refuses new items once the sale is complete. Because no other code can touch the list, the sale's rules always hold, and its inner design can change without affecting others.

**Modularity** is dividing a system into modules that can be built and changed fairly independently. A good module is cohesive, meaning everything in it serves one job, and loosely coupled, meaning it depends on few other modules. The POS can have Sales, Catalog, Payments and Inventory modules. The Payments team can add a new wallet without touching the Catalog. In C#, modules are namespaces or assemblies.

**Hierarchy** is a ranking of abstractions. In the "is-a" hierarchy, `CashPayment`, `CardPayment` and `WalletPayment` are kinds of `Payment`, implemented by inheritance. In the "part-of" hierarchy, `SalesLineItem` objects are parts of a `Sale`. Hierarchy lets us write shared things once and understand a large system level by level.

**Polymorphism** means the same message produces different behavior in objects of different classes. The register sends `Authorize()` to whatever payment the customer chose. A cash payment computes change, a card payment contacts the bank, and a wallet payment sends a request to the customer's phone. The register does not know or care which class it is talking to. A new payment type can be added as a new subclass without changing the register.

**Object interaction** means objects get work done by sending messages to each other, rather than one object doing everything. When the cashier scans an item, the `Register` sends `GetProductDescription(1001)` to the `ProductCatalog`, receives the product, and then sends `MakeLineItem(product, 4)` to the `Sale`, which creates a new `SalesLineItem`. Each object does a small job it is suited for.

These concepts support each other. Abstraction decides what an object shows, encapsulation protects the rest, modularity groups objects into parts, hierarchy relates kinds and parts, and polymorphism and interaction let many small objects cooperate flexibly. Together they make a large system like a supermarket POS easier to understand, test and change.

**Q14.** Marking points:

- (a) Five sensible classes with clear responsibilities (for example `Menu`, `MenuItem`, `Order`, `OrderLine`, `Payment`, `Counter`). (2.5)
- (b) Correct "is-a" (`CashPayment`/`WalletPayment` is a `Payment`) and "part-of" (`OrderLine` part of `Order`). (2)
- (c) Encapsulation of the order's lines and total; polymorphic `Pay`/`Authorize` with a correct C# sketch. (3)
- (d) OOA, OOD and OOP described for this system. (2.5)

Model answer: **(a) Classes.** `MenuItem` knows one dish's name and price (momo NPR 150, tea NPR 25). `Menu` knows all menu items and finds one by its code. `OrderLine` knows one menu item and its quantity and works out its line total. `Order` knows its order lines and works out the bill. `Payment` records how the bill is paid. `Counter` is the cashier's terminal: it starts an order, adds items and takes payment.

**(b) Hierarchies.** "Is-a": `CashPayment` and `WalletPayment` are kinds of `Payment`; they share an amount and each authorizes in its own way. "Part-of": each `OrderLine` is part of an `Order`; an order is made of its lines.

**(c) Encapsulation and polymorphism.** The `Order` keeps its list of lines private and offers only `AddLine(item, quantity)` and a read-only `Total`. Then no other code can add a line with quantity 0 or change the bill after payment, and the order can check these rules itself. Polymorphism helps with payment: the counter sends the same message to whatever payment the student chose, and the right behavior runs.

```csharp
public abstract class Payment
{
    public decimal Amount { get; }
    protected Payment(decimal amount) => Amount = amount;
    public abstract string Authorize();
}

public class CashPayment : Payment
{
    public CashPayment(decimal amount) : base(amount) { }
    public override string Authorize() => $"Cash NPR {Amount:F2} received";
}

public class WalletPayment : Payment
{
    public WalletPayment(decimal amount) : base(amount) { }
    public override string Authorize() => $"Wallet request NPR {Amount:F2} sent";
}
```

The counter calls `payment.Authorize()` without checking the type. If the canteen later accepts card payments, a new `CardPayment` class is added and the counter does not change. Abstraction is at work too: `MenuItem` keeps only a dish's code, name and price, and ignores its recipe and cooking time, which billing does not need. Object interaction ties it together: the counter asks the menu for an item, tells the order to add a line, asks the order for its total, and sends `Authorize()` to the payment.

**(d) OOA, OOD and OOP.** In OOA, the analyst talks to the canteen staff and writes the main use case ("Order food and pay"), then lists the domain concepts: student, menu, menu item, order, order line, payment, counter. The analyst notes relationships such as "an order contains many order lines" and "a payment pays one order". In OOD, the designer turns these concepts into software classes and assigns responsibilities: `OrderLine` computes its line total because it knows price and quantity; `Order` adds the line totals because it knows its lines; `Counter` coordinates the steps. Class and sequence diagrams record these decisions. In OOP, the programmer writes the classes in C#, following the diagrams: private fields, public methods such as `AddLine` and `Authorize`, and inheritance for payments. The team builds the basic order-and-cash flow first, tests it with the cashier, and then adds wallet payment in the next iteration, repeating analysis, design and coding for that part. Modularity also helps here: menu classes, order classes and payment classes can sit in separate modules, so the wallet work in the second iteration touches only the payment module.

## Further reading
- Craig Larman, *Applying UML and Patterns: An Introduction to Object-Oriented Analysis and Design and Iterative Development*, 3rd edition. The introduction to OOA and OOD, and the NextGen POS case study on which Sagarmatha Mart is based.
- Grady Booch, Robert A. Maksimchuk, Michael W. Engle et al., *Object-Oriented Analysis and Design with Applications*, 3rd edition. The object model: abstraction, encapsulation, modularity and hierarchy, and the nature of objects and classes.
- Grady Booch, James Rumbaugh, Ivar Jacobson, *The Unified Modeling Language User Guide*. Short definitions of class, object, interface and the other building blocks, used again in Unit 2.
- Perdita Stevens, Rob Pooley, *Using UML: Software Engineering with Objects and Components*, 2nd edition. A gentle introduction to objects, their state, behavior and identity, and why OO design helps.
