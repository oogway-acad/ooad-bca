# Unit 5: Object Oriented Implementation

## Learning objectives
By the end of this unit you will be able to:

1. Compare structured (procedural) and object-oriented implementation of the same program, and explain why the OO version is easier to change. *(Analyze)*
2. Write C# class definitions from a design class diagram, mapping attributes, associations, multiplicity, visibility and operations. *(Apply)*
3. Write method bodies from interaction diagrams such as `EnterItem` and `MakePayment`, and choose a sensible order in which to implement and test classes. *(Apply)*
4. Explain forward, reverse and round-trip engineering, and list what a reverse-engineered diagram cannot recover from code. *(Understand)*
5. Draw a class diagram and a sequence diagram from given C# code. *(Apply)*
6. Use `try`, `catch`, `finally`, custom exception classes and `throw` correctly in C#, and predict the output of code that throws. *(Apply)*
7. Decide in which layer of a design an exception should be caught, translated or allowed to pass, and show exceptions in UML. *(Evaluate)*

## Before you start
- Design class diagrams (DCDs), visibility and the GRASP patterns Creator, Information Expert and Controller (Unit 4).
- Sequence and communication diagrams, and the messages `MakeNewSale`, `EnterItem`, `EndSale` and `MakePayment` of Process Sale (Units 3 and 4).
- Structured programming in C: functions, arrays, global variables and return codes (your C course).
- Classes, interfaces and inheritance in C# (Unit 1, Programs 1.1 to 1.6).

::: check
1. In Unit 4, which class did the GRASP Creator pattern make responsible for creating a `SalesLineItem`, and why?
2. What does the multiplicity `1..*` on an association end mean? Give an example from the POS domain model.
3. In a sequence diagram, what does a solid arrow with a filled head mean, and what does a dashed arrow mean?
:::

## The big picture
For four units you have studied Sagarmatha Mart's POS on paper: use cases, a domain model, design class diagrams and interaction diagrams. None of it sells a single packet of noodles until it becomes running code. This unit is about that last step, and about walking it backwards.

Three questions drive the unit. *What is different about writing code in an object-oriented way?* (5.1) *How do the diagrams become classes and methods without guesswork?* (5.2) *When you are handed code with no diagrams, how do you get a design back?* (5.3) And because a real checkout meets unknown barcodes, typing mistakes and wallet servers that do not answer: *how should objects report and handle errors?* (5.4). We keep the same case study and the same class names: **Store**, **Register**, **Sale**, **SalesLineItem**, **ProductCatalog**, **ProductDescription** and **Payment**.

```mermaid
%% caption: Figure 5.1 — Concept map of Unit 5
mindmap
  root((OO implementation))
    5.1 Introduction
      Structured: functions + shared data
      OO: objects own their data
    5.2 Forward engineering
      Class diagram to class definitions
      Interaction diagram to methods
      Order: least coupled first
      Test-first
    5.3 Reverse engineering
      Code to class diagram
      Code to sequence diagram
      What is lost
    5.4 Exceptions
      try, catch, finally
      Custom exception classes
      throw versus throw ex
      Where to catch in layers
      Exceptions in UML
```

## 5.1 Introduction (object oriented implementation; structured vs object oriented based implementation)
Two students are each given the same job: "write the billing program for Sagarmatha Mart's counter". Both programs print the same receipt. Six months later the shop opens a second counter, adds wallet payments and asks for a member discount. One student changes a few classes in an afternoon; the other rewrites half the program. Both used the same language. The difference is *how* they implemented the design.

::: definition
**Implementation** is the activity of turning a design into source code, building it into executable software and testing the parts. **Object-oriented implementation** is implementation in which the program is built as classes whose objects keep their own data and cooperate by sending messages, following an object-oriented design. **Structured (procedural) implementation** builds the program as a hierarchy of functions (procedures) that act on data kept separately from them, often in shared or global variables.
:::

In plain words: structured code is organized around *what to do next*; OO code is organized around *who knows what and who does what*.

### Where implementation fits
In the Unified Process (Unit 2), implementation is one of the disciplines, and most of it happens in the *construction* phase. The design model of Unit 4 is its input; source code, compiled components and tests are its output. In an iterative project you do not wait for the whole design: in each iteration you design a few use case scenarios, implement them, test them and learn. The code also feeds back into the design: while coding you discover that a method needs an extra parameter or that a class does too much, and you update the model. Writing code is therefore not "just typing"; it is the place where design ideas are proved or disproved.

### How an OO language carries the design
An object-oriented language has a feature for almost every idea in an OO design, so the design does not disappear when it becomes code. A structured language such as C has functions, structures and files, but no direct way to say "only `Sale` may change its lines" or "every payment can authorize itself".

| Design idea (Units 1 and 4) | C# feature that implements it |
|---|---|
| Class with responsibilities | `class` with methods |
| Encapsulation, information hiding | `private` fields, properties with private setters |
| Association, visibility to another object | A reference field (attribute visibility) or a parameter |
| Generalization ("is-a") | Inheritance `class CashPayment : Payment`, `abstract`, `virtual`/`override` |
| Interface, realization | `interface IPaymentGateway`, `class WalletGatewayAdapter : IPaymentGateway` |
| Polymorphism | Dynamic binding of `virtual` and interface methods |
| Package or component | Namespace and assembly (a `.dll`) |
| Error conditions in the design | Exception classes, `throw`, `try`/`catch` |

Because each design idea has a matching language feature, the mapping in topic 5.2 can be done almost mechanically.

### The same POS, written two ways
Program 5.1 is written the way you would write it in C. It is C# so that you can run it, but it uses only functions, arrays and variables shared by all functions; there are no classes of our own. The product catalog is three *parallel arrays* (arrays whose element `i` together describe one product), and the current sale is two more arrays plus a counter. If a product is not found, `FindProduct` returns the *error code* `-1`.

```csharp
// Program 5.1 — Structured POS: shared data, and functions that work on it
int[] itemIds = { 1001, 1002, 1003, 1004, 1005 };     // the "catalog" as parallel arrays
string[] names = { "Instant noodles", "Bathing soap", "Biscuits", "Cooking oil 1 L", "Toothpaste" };
decimal[] prices = { 25m, 60m, 45m, 290m, 150m };

int[] lineProduct = new int[50];   // the ONE current sale: which product ...
int[] lineQty = new int[50];       // ... and how many, line by line
int lineCount = 0;

EnterItem(1001, 4);
EnterItem(1002, 3);
EnterItem(1003, 2);
EnterItem(7777, 1);
decimal total = ComputeTotal();
PrintReceipt(total, 500m);

int FindProduct(int itemId)          // returns an index, or -1 for "not found"
{
    for (int i = 0; i < itemIds.Length; i++)
        if (itemIds[i] == itemId) return i;
    return -1;
}

void EnterItem(int itemId, int qty)
{
    int p = FindProduct(itemId);
    if (p == -1) { Console.WriteLine($"Error: unknown item {itemId}"); return; }
    lineProduct[lineCount] = p;
    lineQty[lineCount] = qty;
    lineCount++;
}

decimal ComputeTotal()
{
    decimal subtotal = 0;
    for (int i = 0; i < lineCount; i++)
        subtotal += prices[lineProduct[i]] * lineQty[i];
    return subtotal + Math.Round(subtotal * 0.13m, 2);
}

void PrintReceipt(decimal total, decimal cash)
{
    for (int i = 0; i < lineCount; i++)
        Console.WriteLine($"{names[lineProduct[i]],-16}{lineQty[i],3} x {prices[lineProduct[i]],6:F2}");
    Console.WriteLine($"Total with VAT  NPR {total:F2}");
    Console.WriteLine($"Change          NPR {cash - total:F2}");
}
```

Output:

```text
Error: unknown item 7777
Instant noodles   4 x  25.00
Bathing soap      3 x  60.00
Biscuits          2 x  45.00
Total with VAT  NPR 418.10
Change          NPR 81.90
```

The receipt is right: 4 × 25 + 3 × 60 + 2 × 45 = NPR 370.00, plus 13% VAT of NPR 48.10, gives NPR 418.10, and the change from NPR 500 is NPR 81.90. (C# allows these functions to use the variables declared above them, which is how C uses global variables.) Program 5.2 implements the same sale in the object-oriented way, using classes from the design of Unit 4.

```csharp
// Program 5.2 — Object-oriented POS: each object keeps its own data
var catalog = new ProductCatalog();
var counter1 = new Register(1, catalog);
var counter2 = new Register(2, catalog);

counter1.MakeNewSale();
counter2.MakeNewSale();               // two sales at the same time: no shared arrays
counter1.EnterItem(1001, 4);
counter2.EnterItem(1004, 1);
counter1.EnterItem(1002, 3);
counter1.EnterItem(1003, 2);
counter1.EndSale();
counter2.EndSale();

public record ProductDescription(int ItemId, string Description, decimal Price);

public class SalesLineItem(ProductDescription description, int quantity)
{
    public decimal Subtotal => description.Price * quantity;
}

public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();
    public void MakeLineItem(ProductDescription d, int quantity) => lineItems.Add(new SalesLineItem(d, quantity));
    public decimal Subtotal => lineItems.Sum(line => line.Subtotal);
    public decimal Total => Subtotal + Math.Round(Subtotal * 0.13m, 2);
}

public class ProductCatalog
{
    private readonly Dictionary<int, ProductDescription> descriptions = new()
    {
        [1001] = new(1001, "Instant noodles", 25m), [1002] = new(1002, "Bathing soap", 60m),
        [1003] = new(1003, "Biscuits", 45m), [1004] = new(1004, "Cooking oil 1 L", 290m),
        [1005] = new(1005, "Toothpaste", 150m),
    };
    public ProductDescription GetProductDescription(int itemId) => descriptions[itemId];
}

public class Register(int number, ProductCatalog catalog)
{
    private Sale currentSale = new();
    public void MakeNewSale() => currentSale = new Sale();
    public void EnterItem(int itemId, int quantity) =>
        currentSale.MakeLineItem(catalog.GetProductDescription(itemId), quantity);
    public void EndSale() => Console.WriteLine($"Register {number}: total with VAT NPR {currentSale.Total:F2}");
}
```

Output:

```text
Register 1: total with VAT NPR 418.10
Register 2: total with VAT NPR 327.70
```

Two new pieces of C# syntax appear. `record ProductDescription(...)` is a short way to write a class whose values are set once in the constructor and then only read. `class Register(int number, ProductCatalog catalog)` declares a *primary constructor*: its parameters are available in the whole class body. Both save writing constructors by hand; a record also compares two objects *by value* (two records with equal values are equal), unlike a normal class. Finally, a member written with `=>`, such as `public decimal Total => ...` or `public void EndSale() => ...`, is an **expression-bodied member**: a method or read-only property whose whole body is the single expression after `=>`. It is not a lambda, although the arrow looks the same.

Register 1 sells the same goods as Program 5.1 and gets the same total. But Program 5.2 also runs **two** sales at the same time, interleaved, on two registers. Register 2 sells one bottle of cooking oil: 290 + 13% VAT (NPR 37.70) = NPR 327.70. Program 5.1 cannot do this without a rewrite, because its sale *is* the global arrays; there is room for only one.

```mermaid
%% caption: Figure 5.2 — Structure of Program 5.1 (left) and Program 5.2 (right)
flowchart TB
  subgraph S[Structured: Program 5.1]
    direction TB
    D[(Shared arrays: catalog, one sale)]
    F1[EnterItem] --> D
    F2[ComputeTotal] --> D
    F3[PrintReceipt] --> D
    F1 --> F0[FindProduct] --> D
  end
  subgraph O[Object-oriented: Program 5.2]
    direction TB
    R1[Register 1] --> SA[Sale A]
    R2[Register 2] --> SB[Sale B]
    R1 --> C[ProductCatalog]
    R2 --> C
    SA --> L[SalesLineItems]
  end
  S ~~~ O
```

In the structured half of Figure 5.2 every function reaches into the same data store. In the OO half each sale owns its own line items; the two registers share only the catalog, and only through its method `GetProductDescription`.

### Comparing the two implementations

| Criterion | Structured implementation (Program 5.1) | Object-oriented implementation (Program 5.2) |
|---|---|---|
| Unit of code | Function | Class (data + methods) |
| Where data lives | Shared/global arrays, visible to every function | Private fields inside the object that owns them |
| How work is done | A main routine calls functions in order | Objects send messages to each other |
| Two sales at once | Needs a second set of arrays or a rewrite | Create another `Sale` object |
| Error reporting | Special return values such as `-1`, often ignored | Exceptions that cannot be silently ignored (5.4) |
| Effect of changing the sale's data layout | Every function that reads the arrays changes | Only `Sale` and `SalesLineItem` change |
| New payment kind | Add `if`/`else` branches in each payment function | Add a subclass (polymorphism, Unit 1) |
| Link to the design | Weak: the design's classes disappear into arrays | Strong: each design class is a code class |
| Good fit | Small, stable, calculation-heavy programs, embedded code | Large, long-lived systems whose requirements change |

The last-but-one row is the most important for this course. In OO implementation, the classes in the code have the same names and responsibilities as the classes in the design. A reader can open `Sale` and find exactly what the class diagram promised. This *traceability* (being able to follow a requirement through design to code and back) is what makes forward and reverse engineering possible.

::: {.example title="Counting the cost of one change"}
The owner asks: *"Members get 5% off biscuits."* Which code must change in each program?

1. **Find who needs to know.** The discount depends on the product (biscuits) and on the sale (is the customer a member?).
2. **Structured (Program 5.1).** `ComputeTotal` must check the product of every line. `PrintReceipt` must print the discount line. A new global `isMember` is needed, and every place that starts a new sale must reset it. That is three places, plus anything else that reads the arrays, and nothing stops a fourth function from forgetting the discount.
3. **OO (Program 5.2).** `Sale` gets a field `isMember`, and `SalesLineItem.Subtotal` (or a small discount-policy object, Unit 4's patterns) applies the rule. `Register` and `ProductCatalog` do not change. The change stays inside the classes that hold the information, as GRASP Information Expert predicts.
4. **Conclusion.** The structured change is spread across functions that share data; the OO change is local. This, and not the syntax, is the reason OO implementation is preferred for systems like a POS.
:::

::: misconception
**"Using a language with classes makes the program object-oriented."** It is tempting because C#, Java and C++ all have the `class` keyword. But a C# program with one huge `static class` full of functions and public arrays is structured code in OO clothing. What makes an implementation object-oriented is that data is hidden inside objects and work is shared out among them by responsibility.

**"Structured code is wrong."** Program 5.1 works, and for a ten-line script it is the simpler choice. The argument for OO is about change and size, not about correctness.
:::

::: keyidea
Structured implementation organizes code around steps acting on shared data; object-oriented implementation organizes it around objects that own their data, so changes stay local and the code mirrors the design.
:::

::: check
1. Program 5.1 must now support two counters at once. List the changes you would make, and explain why Program 5.2 needs none.
2. `FindProduct` returns `-1` for an unknown item. What goes wrong if a programmer forgets to check for `-1` before writing `prices[p]`?
3. Give one kind of program for which you would still choose a structured implementation, and justify your choice.
:::

## 5.2 Mapping design to code (Forward Engineering): class diagram to object oriented code, interaction diagram to object oriented code
In Unit 4 you made dozens of design decisions: `Register` is the controller, `Sale` creates line items, the catalog finds descriptions. If the programmer now ignores the diagrams and "just codes", those decisions are lost and the design work was wasted. How do you carry every decision into the code, systematically?

::: definition
**Forward engineering** is producing source code from a design model: class definitions from design class diagrams, and method bodies from interaction diagrams. When a tool does part of this automatically it is called **code generation**.
:::

In plain words: forward engineering is translating the diagrams into code, line by line, so that the code does what the design says. Craig Larman describes two inputs for this translation:

- the **design class diagrams** (DCDs) give the *class definitions*: class names, attributes, reference attributes and method signatures;
- the **interaction diagrams** (sequence or communication diagrams) give the *method bodies*: the messages a method sends, in order.

```mermaid
%% caption: Figure 5.3 — Forward and reverse engineering between design and code
flowchart LR
  DCD[Design class diagram] -->|class definitions| CODE[C# source code]
  SD[Interaction diagrams] -->|method bodies| CODE
  CODE -->|reverse engineering| R[Recovered diagrams]
  R -.->|compare, update| DCD
```

Figure 5.3 shows both directions. This topic covers the solid arrows from left to right; topic 5.3 covers the way back.

### The design class diagram we start from
Figure 5.4 is the DCD for the first iteration of Process Sale, as designed in Unit 4. It shows software classes, not domain concepts: there are visibility marks (`-` private, `+` public), types, method signatures and navigable associations (an arrowhead shows which class holds a reference to which).

```mermaid
%% caption: Figure 5.4 — Design class diagram for Process Sale (iteration 1)
classDiagram
  direction LR
  class Store
  class Register {
    +MakeNewSale()
    +EnterItem(itemID : ItemID, quantity : Integer)
    +EndSale()
    +MakePayment(amount : Money)
  }
  class ProductCatalog {
    +GetProductDescription(itemID : ItemID) ProductDescription
  }
  class ProductDescription {
    +itemID : ItemID
    +description : Text
    +price : Money
  }
  class Sale {
    -isComplete : Boolean
    -dateTime : DateTime
    +MakeLineItem(desc, quantity)
    +BecomeComplete()
    +GetTotal() Money
    +MakePayment(amount : Money)
    +GetBalance() Money
  }
  class SalesLineItem {
    -quantity : Integer
    +GetSubtotal() Money
  }
  class Payment {
    +amount : Money
  }
  Store --> "1" Register : register
  Store --> "1" ProductCatalog : catalog
  Register --> "1" ProductCatalog : catalog
  Register --> "0..1" Sale : currentSale
  ProductCatalog --> "1..*" ProductDescription : descriptions
  Sale *-- "1..*" SalesLineItem : lineItems
  SalesLineItem --> "1" ProductDescription : description
  Sale --> "0..1" Payment : payment
```

Unit 3's Figure 3.17 drew `ProductDescription`'s attributes as private (`-price`), with `int`/`string` types. Here they are public and read-only, because other classes (the line item, the screen) must read them; C# writes a public read-only attribute as a get-only property. The types are written in design vocabulary (`Integer`, `Text`, `Money`) and mapped to C# below.

### Class diagram to class definitions
Each part of a class box has a fixed translation. Table 5.1 lists the rules for C#.

| In the DCD | In C# | Example from Figure 5.4 |
|---|---|---|
| Class box | `public class` with the same name | `public class SalesLineItem` |
| Attribute `-quantity : Integer` | Private field of the mapped type | `private readonly int quantity;` |
| Public attribute `+price : Money` | Public read-only property (C# style) | `public decimal Price { get; }` |
| Visibility `+`, `-`, `#`, `~` | `public`, `private`, `protected`, `internal` | `-isComplete` becomes `private bool isComplete` |
| Navigable association, target multiplicity `1` | **Reference attribute**: a field of the target's type, set in the constructor | `private readonly ProductDescription description;` |
| Target multiplicity `0..1` | Nullable reference field | `private Payment? payment;` |
| Target multiplicity `*` or `1..*` | Collection field, usually `List<T>` | `private readonly List<SalesLineItem> lineItems = new();` |
| Qualified association (lookup by a key) | `Dictionary<TKey, T>` | `Dictionary<int, ProductDescription> descriptions` |
| Role name at the target end | Name of the reference attribute | `lineItems`, `currentSale` |
| Operation `GetSubtotal() : Money` | Public method with the same parameters and return type | `public decimal GetSubtotal()` |
| `create(desc, quantity)` message | Constructor | `public SalesLineItem(ProductDescription description, int quantity)` |
| Generalization (hollow triangle) | `class CashPayment : Payment` | Unit 1, Program 1.4 |
| Realization of an interface | `class VatCalculator : ITaxCalculator` | Unit 1, Program 1.5 |

Table 5.1 — Mapping DCD elements to C#

Two of these rules deserve a closer look.

::: definition
A **reference attribute** is an attribute that refers to another complex object, not to a simple value such as a number or text. In a DCD it is usually not written inside the class box; it is *implied* by a navigable association, and the role name at the far end becomes its name.
:::

`SalesLineItem` has only one attribute in its box (`quantity`), but its C# class has two fields. The second, `description`, comes from the arrow to `ProductDescription`. Students often miss reference attributes because they look only inside the box.

The second rule is about **types**. UML diagrams use language-independent types; you choose a C# type for each. Money must be exact, so `Money` becomes `decimal` (Unit 1 explained why `double` gives rounding errors). `ItemID` becomes `int` in our simple version, `Integer` becomes `int`, `Boolean` becomes `bool`, and `Text` becomes `string`. Names carry over unchanged, because this course writes operations in C# style (PascalCase) in the diagrams too: `GetSubtotal()` in the DCD is `GetSubtotal()` in the code. Larman's book writes them in Java style, in camelCase (`makeNewSale`, `getSubtotal`), so expect that spelling when you read it. Attributes start with a small letter in the diagram; a private one stays a lower-case field, and a public one such as `price` becomes the property `Price`.

::: {.example title="Writing SalesLineItem from its class box"}
1. **Class name.** The box is named `SalesLineItem`, so write `public class SalesLineItem`.
2. **Attributes.** `-quantity : Integer` becomes `private readonly int quantity;`. It is `readonly` because a line's quantity does not change after the line is made in this iteration.
3. **Reference attributes.** The association from `SalesLineItem` to `ProductDescription` has multiplicity `1` and role name `description`. So add `private readonly ProductDescription description;`. Multiplicity `1` means a line item without a product must be impossible, so the constructor takes it as a parameter.
4. **Constructor.** In Unit 4's interaction diagram `Sale` sends `create(desc, quantity)` to `SalesLineItem`. That becomes a constructor with the parameters `(ProductDescription description, int quantity)`.
5. **Methods.** `+GetSubtotal() : Money` becomes `public decimal GetSubtotal()`. Its body comes from the interaction diagram for `GetTotal` (Figure 5.7): ask the description for its price, multiply by the quantity.
6. **Test it.** Four packets of noodles: 4 × 25 = NPR 100.00. Program 5.3 agrees.
:::

```csharp
// Program 5.3 — SalesLineItem written from its box in the class diagram
var noodles = new ProductDescription(1001, "Instant noodles", 25m);
var line = new SalesLineItem(noodles, 4);
Console.WriteLine($"{line.Quantity} x {noodles.Description}: NPR {line.GetSubtotal():F2}");

public class SalesLineItem
{
    private readonly int quantity;                       // attribute: quantity : Integer
    private readonly ProductDescription description;     // reference attribute, from the association

    public SalesLineItem(ProductDescription description, int quantity)   // from create(desc, quantity)
    {
        this.description = description;
        this.quantity = quantity;
    }

    public int Quantity => quantity;
    public decimal GetSubtotal() => description.Price * quantity;      // method: GetSubtotal() : Money
}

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
```

Output:

```text
4 x Instant noodles: NPR 100.00
```

::: {.interactive file="uml-to-csharp.html"}
Pick the association `Sale → SalesLineItem`. Before you change anything, predict the C# field that multiplicity `1..*` produces. Then switch the multiplicity to `0..1`, then to `1`, and watch the field and the constructor change. Finally switch to **navigable both ways**: which class gains a new field, and what does the reverse-engineering note say a tool would lose?
:::

### Collections for multiplicity greater than one
When a class must hold many objects (multiplicity `*` or `1..*`), its reference attribute is a *collection*. Choose the collection by how the objects are used:

| How the objects are used | C# collection | POS example |
|---|---|---|
| Kept in order, added at the end, all visited | `List<T>` | `Sale.lineItems` |
| Looked up by a key (a qualified association) | `Dictionary<TKey, T>` | `ProductCatalog.descriptions`, keyed by item ID |
| No duplicates, order unimportant | `HashSet<T>` | the set of cashiers logged in |
| Shown to other classes but not to be changed by them | `IReadOnlyList<T>` (returned by a property) | a sale's lines shown on the screen |

The collection field should be `private` and created once (`= new()`). The owning class then offers *meaningful* operations, such as `MakeLineItem`, instead of handing out the list. This keeps encapsulation (Unit 1): only `Sale` decides what goes into its line items.

A multiplicity of `1..*` has a lower bound that no C# collection type can enforce; an empty `List<T>` is still a valid list. If the rule matters, code must check it, for example by refusing `EndSale()` when a sale has no lines.

### Generalization, abstract classes and interfaces
Table 5.1 also covers the other relationships in a DCD. In Unit 4, payment was redesigned so that cash, card and wallet payments are kinds of `Payment`, and the wallet company's service is reached through an interface implemented by an Adapter. In UML an abstract class or operation is written in *italics* (or marked `{abstract}`), an interface box carries the stereotype `«interface»`, generalization is a solid line with a hollow triangle, and realization is a dashed line with a hollow triangle. Each maps to one C# construct:

```csharp
// Generalization and realization, read off a DCD
public interface IPaymentGateway                       // «interface» box
{
    bool Authorize(string walletId, decimal amount);
}

public abstract class Payment                          // abstract class: name in italics
{
    public decimal Amount { get; }
    protected Payment(decimal amount) => Amount = amount;   // # protected: only subclasses call it
    public abstract bool Authorize();                  // abstract operation: no body here
}

public class CashPayment : Payment                     // hollow triangle to Payment
{
    public CashPayment(decimal amount) : base(amount) { }
    public override bool Authorize() => true;          // cash needs no outside approval
}

public class WalletPayment : Payment
{
    private readonly IPaymentGateway gateway;          // association to an interface
    private readonly string walletId;

    public WalletPayment(decimal amount, string walletId, IPaymentGateway gateway) : base(amount)
    {
        this.walletId = walletId;
        this.gateway = gateway;
    }

    public override bool Authorize() => gateway.Authorize(walletId, Amount);
}
```

Notice that `WalletPayment` holds a reference of the *interface* type `IPaymentGateway`, not of a concrete adapter class. The DCD drew the association to the interface box, so the code depends only on the interface, and any adapter that implements it can be plugged in (the Adapter pattern of Unit 4). A class that realizes an interface must implement every operation of it; the C# compiler checks this for you.

### Interaction diagram to method bodies
The class definitions are now ready, but the methods are empty. Their bodies come from the interaction diagrams: **each message that an object receives is a method in its class, and the messages it sends inside that activation are the statements of the method, in the same order.**

```mermaid
%% caption: Figure 5.5 — Interaction diagram for EnterItem
sequenceDiagram
  participant C as :CashierScreen
  participant R as :Register
  participant PC as :ProductCatalog
  participant S as :Sale
  participant SL as sl : SalesLineItem
  C->>R: EnterItem(itemID, quantity)
  R->>PC: desc = GetProductDescription(itemID)
  PC-->>R: desc
  R->>S: MakeLineItem(desc, quantity)
  S->>SL: create(desc, quantity)
  S->>S: lineItems.Add(sl)
```

Read Figure 5.5 from the `Register`'s point of view. It receives `EnterItem(itemID, quantity)`. During that activation it sends two messages: first `GetProductDescription(itemID)` to the catalog, keeping the result in `desc`, then `MakeLineItem(desc, quantity)` to the sale. So the method is:

```csharp
// Register.EnterItem, read off Figure 5.5 (shown in full in Program 5.4)
public void EnterItem(int itemId, int quantity)
{
    ProductDescription description = catalog.GetProductDescription(itemId);   // message 1
    currentSale!.MakeLineItem(description, quantity);                            // message 2
}
```

Now read the same diagram from the `Sale`'s point of view. `Sale` receives `MakeLineItem(desc, quantity)` and sends `create(desc, quantity)` to a new `SalesLineItem`, then adds it to its `lineItems` collection. In C#, `create` becomes `new`:

```csharp
// Sale.MakeLineItem, read off Figure 5.5
public void MakeLineItem(ProductDescription description, int quantity) =>
    lineItems.Add(new SalesLineItem(description, quantity));
```

Each receiving object needs *visibility* of the object it sends to (Unit 4). `Register` can reach the catalog because it holds a reference attribute `catalog` (attribute visibility); `Sale` can reach the new line item because it just created it (local visibility). If you cannot find a way for an object to reach its target, the design has a gap: fix the diagram, then the code.

```mermaid
%% caption: Figure 5.6 — Interaction diagrams for MakeNewSale, EndSale and MakePayment
sequenceDiagram
  participant C as :CashierScreen
  participant R as :Register
  participant S as :Sale
  participant P as :Payment
  C->>R: MakeNewSale()
  R->>S: create()
  C->>R: EndSale()
  R->>S: BecomeComplete()
  C->>R: MakePayment(amount)
  R->>S: MakePayment(amount)
  S->>P: create(amount)
  S->>S: GetBalance()
  S->>P: Amount
```

Figure 5.6 gives three more methods. `MakeNewSale` creates a `Sale` and stores it in the reference attribute `currentSale`. `EndSale` only forwards `BecomeComplete()`; the sale sets its own `isComplete` flag (Information Expert). `MakePayment` forwards to the sale, and the sale creates the `Payment` (Creator: the sale records the payment). The last two messages work out the change, as in Unit 4's Figure 4.18: the sale computes its balance by reading the payment's `Amount`.

```mermaid
%% caption: Figure 5.7 — Interaction diagram for GetTotal
sequenceDiagram
  participant S as :Sale
  participant SL as sli : SalesLineItem
  participant PD as :ProductDescription
  loop for each SalesLineItem in lineItems
    S->>SL: st = GetSubtotal()
    SL->>PD: pr = Price
    PD-->>SL: pr
    SL-->>S: st
  end
```

A `loop` frame in an interaction diagram becomes a `foreach` over the collection. In Figure 5.7, `GetTotal` loops over `lineItems`, sending `GetSubtotal()` to each; each line item asks its description for the price. The message `Price` is simply reading the property `Price` in C#.

Putting all the pieces together gives Program 5.4. Every class, field and method in it can be traced to Figure 5.4 or to one of Figures 5.5 to 5.7.

```csharp
// Program 5.4 — The POS classes, written from the class diagram and the interaction diagrams
var store = new Store();
Register register = store.Register;

register.MakeNewSale();
register.EnterItem(1001, 4);     // instant noodles
register.EnterItem(1002, 3);     // bathing soap
register.EnterItem(1003, 2);     // biscuits
register.EndSale();
register.MakePayment(500m);

Sale sale = register.CurrentSale!;
Console.WriteLine($"Lines: {sale.LineCount}  Total: NPR {sale.GetTotal():F2}  Change: NPR {sale.GetBalance():F2}");

public class Payment
{
    public decimal Amount { get; }
    public Payment(decimal amount) => Amount = amount;
}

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

public class ProductCatalog
{
    private readonly Dictionary<int, ProductDescription> descriptions = new();   // qualified by itemId

    public ProductCatalog()                       // sample data; a real catalog reads a database
    {
        Add(new ProductDescription(1001, "Instant noodles", 25m));
        Add(new ProductDescription(1002, "Bathing soap", 60m));
        Add(new ProductDescription(1003, "Biscuits", 45m));
        Add(new ProductDescription(1004, "Cooking oil 1 L", 290m));
        Add(new ProductDescription(1005, "Toothpaste", 150m));
    }

    private void Add(ProductDescription d) => descriptions[d.ItemId] = d;
    public ProductDescription GetProductDescription(int itemId) => descriptions[itemId];
}

public class SalesLineItem
{
    private readonly int quantity;
    private readonly ProductDescription description;

    public SalesLineItem(ProductDescription description, int quantity)
    {
        this.description = description;
        this.quantity = quantity;
    }

    public decimal GetSubtotal() => description.Price * quantity;
}

public class Sale
{
    private const decimal VatRate = 0.13m;
    private readonly List<SalesLineItem> lineItems = new();   // 1..* SalesLineItem
    private readonly DateTime dateTime = DateTime.Now;
    private bool isComplete;
    private Payment? payment;                                  // 0..1 Payment

    public bool IsComplete => isComplete;
    public int LineCount => lineItems.Count;

    public void MakeLineItem(ProductDescription description, int quantity) =>
        lineItems.Add(new SalesLineItem(description, quantity));      // Sale creates SalesLineItem

    public void BecomeComplete() => isComplete = true;

    public decimal GetTotal()
    {
        decimal subtotal = 0m;
        foreach (SalesLineItem line in lineItems)
            subtotal += line.GetSubtotal();
        return subtotal + Math.Round(subtotal * VatRate, 2);
    }

    public void MakePayment(decimal amount) => payment = new Payment(amount);

    public decimal GetBalance() => (payment?.Amount ?? 0m) - GetTotal();
}

public class Register
{
    private readonly ProductCatalog catalog;
    private Sale? currentSale;                                 // 0..1 Sale

    public Register(ProductCatalog catalog) => this.catalog = catalog;

    public Sale? CurrentSale => currentSale;

    public void MakeNewSale() => currentSale = new Sale();

    public void EnterItem(int itemId, int quantity)
    {
        ProductDescription description = catalog.GetProductDescription(itemId);   // message 1
        currentSale!.MakeLineItem(description, quantity);                            // message 2
    }

    public void EndSale() => currentSale!.BecomeComplete();

    public void MakePayment(decimal amount) => currentSale!.MakePayment(amount);
}

public class Store
{
    public ProductCatalog Catalog { get; } = new();
    public Register Register { get; }

    public Store() => Register = new Register(Catalog);    // Store creates the Register
}
```

Output:

```text
Lines: 3  Total: NPR 418.10  Change: NPR 81.90
```

Two details are worth noticing. First, the domain classes never call `Console.WriteLine`; only the top-level code (which plays the user interface) prints. Keeping input/output out of `Sale` and `Register` means the same classes work with a console, a touch screen or a web page (Larman calls this the Model-View Separation principle). Second, `currentSale!` uses `!` to tell the compiler "this is not null here", because the cashier always starts a sale before entering items; topic 5.4 shows a safer way to handle a missing sale.

::: {.example title="Writing Sale.GetBalance from the design"}
The cashier needs the change. Unit 4 made `Sale` responsible for the balance, because the sale knows both its total and its payment (Information Expert). Unit 4's code writes it as the property `Balance` (message `1.2: Balance()` in Figure 4.18); in our DCD it is the operation `GetBalance()`. Both are the same responsibility; a C# property and a method without parameters are two ways to write it.

1. **Signature from the DCD.** `+GetBalance() : Money` becomes `public decimal GetBalance()`.
2. **Body from the interaction.** The sale reads its payment's `Amount` and sends `GetTotal()` to itself, then subtracts: balance = amount − total.
3. **Multiplicity.** The `payment` end has multiplicity `0..1`, so `payment` may be `null` before the customer pays. The code uses `payment?.Amount ?? 0m`: if there is no payment yet, the amount counts as 0.
4. **Check with numbers.** Subtotal = 100 + 180 + 90 = NPR 370.00. VAT = 13% of 370 = NPR 48.10. Total = NPR 418.10. Cash tendered NPR 500, so balance = 500 − 418.10 = NPR 81.90, which is what Program 5.4 prints as the change.
:::

### Order of implementation: least-coupled first
Which class do you write first? Larman's advice is to implement from the **least-coupled** class to the **most-coupled**: first the classes that depend on no other class, then the classes that depend only on those, and so on. Then every class you write can be compiled and tested at once, because everything it uses already exists.

To find the order, list for each class the other POS classes it uses in its code:

| Class | Uses | Level |
|---|---|---|
| `Payment` | nothing | 1 |
| `ProductDescription` | nothing | 1 |
| `ProductCatalog` | `ProductDescription` | 2 |
| `SalesLineItem` | `ProductDescription` | 2 |
| `Sale` | `SalesLineItem`, `Payment`, `ProductDescription` | 3 |
| `Register` | `ProductCatalog`, `Sale`, `ProductDescription` | 4 |
| `Store` | `ProductCatalog`, `Register` | 5 |

```mermaid
%% caption: Figure 5.8 — Order of implementation, least-coupled first
flowchart LR
  A["1. Payment, ProductDescription"] --> B["2. ProductCatalog, SalesLineItem"]
  B --> C[3. Sale]
  C --> D[4. Register]
  D --> E[5. Store]
```

A class's level is one more than the highest level of the classes it uses. Figure 5.8 shows the resulting order. `Store`, which creates everything, comes last.

### Test-first development
Larman also recommends **test-first development**, the practice at the heart of test-driven development (TDD).

::: definition
**Test-first development** means writing an automated test for a piece of behavior *before* writing the code that provides it, then writing just enough code to make the test pass, then improving (refactoring) the code while keeping the tests passing.
:::

Writing the test first forces you to decide exactly what a method should return, using its signature from the DCD, before you think about how. Program 5.5 shows the idea without a test framework: three checks for `Sale`, written before `GetTotal` and `GetBalance` had bodies. At first they failed; after the bodies of Program 5.4 were written they pass.

```csharp
// Program 5.5 — Test-first: these checks were written before Sale's GetTotal and GetBalance
int failed = 0;
void Check(string name, bool passed)
{
    Console.WriteLine($"{(passed ? "PASS" : "FAIL")}  {name}");
    if (!passed) failed++;
}

var noodles = new ProductDescription(1001, "Instant noodles", 25m);
var sale = new Sale();
Check("a new sale has total 0", sale.GetTotal() == 0m);
sale.MakeLineItem(noodles, 4);
Check("4 noodles at NPR 25 plus 13% VAT is NPR 113.00", sale.GetTotal() == 113.00m);
sale.MakePayment(200m);
Check("change from NPR 200 is NPR 87.00", sale.GetBalance() == 87.00m);
Console.WriteLine($"{failed} test(s) failed");

// paste the classes of Program 5.4 here
```

Output:

```text
PASS  a new sale has total 0
PASS  4 noodles at NPR 25 plus 13% VAT is NPR 113.00
PASS  change from NPR 200 is NPR 87.00
0 test(s) failed
```

The expected values were worked out by hand: 4 × 25 = NPR 100, plus 13% VAT of NPR 13 gives NPR 113.00; the change from NPR 200 is 200 − 113 = NPR 87.00. In real projects you use a unit-testing framework such as xUnit, NUnit or MSTest (`dotnet new xunit` creates a test project), which finds and runs tests automatically and reports the failures. The least-coupled order fits test-first well: `ProductDescription` and `SalesLineItem` can be tested before `Sale` exists.

::: {.try title="Add Sale.LineCount from the design"}
The cashier screen must show how many lines the current sale has. In the DCD you add `+GetLineCount() : Integer` to `Sale`.

1. **Signature (done):** C# style makes a read-only property, `public int LineCount`.
2. **Test first (done):** after the three noodle, soap and biscuit lines of Program 5.4, `LineCount` must be 3.
3. **Your turn:** write the body. Which field of `Sale` has the information? Which GRASP pattern says `Sale` is the right owner?
4. **Your turn:** write one more test for a brand-new sale, and state its expected value.
:::

::: misconception
**"Forward engineering means a tool generates all the code."** Tools can generate class skeletons from a DCD, so this is tempting. But a DCD contains no method bodies; the logic comes from the interaction diagrams and from the programmer. Code generation saves typing, not thinking.

**"An attribute missing from the class box should not be in the code."** Reference attributes are usually drawn as association lines, not written in the box. `SalesLineItem` needs a `description` field even though its box shows only `quantity`.

**"The code must match the first diagram forever."** Coding always reveals details the design missed (the `!` and `?` for null, the order of statements, extra helper methods). Change the code, and then update the diagram so that both stay true.
:::

::: keyidea
Class definitions come from the design class diagram (attributes, reference attributes from associations, collections for many, method signatures), and method bodies come from the interaction diagrams (each message sent becomes a statement); implement the least-coupled classes first and test each as you go.
:::

::: check
1. A DCD shows `Register --> "0..1" Sale : currentSale`. Write the C# field, and explain what the `?` in its type tells other programmers.
2. A communication diagram shows `:Sale` receiving `MakePayment(cash)` and sending `create(cash)` to `:Payment`. Write the C# method of `Sale`.
3. Explain why `Register` cannot be compiled and tested before `Sale`, but `SalesLineItem` can.
:::

## 5.3 Mapping code to design (Reverse Engineering)
Sagarmatha Mart buys a second shop that already runs a POS written five years ago. The original programmers have left; there are no diagrams, only 40,000 lines of C#. Before you can add wallet payments to it, you need to know what classes it has and how they talk. Reading every file is slow. Can the design be pulled out of the code?

::: definition
**Reverse engineering** is analyzing existing source code (or compiled code) to produce a higher-level description of it, such as UML class diagrams and sequence diagrams. **Round-trip engineering** is keeping a model and its code in step in both directions: forward engineering after the model changes, reverse engineering after the code changes.
:::

In plain words: forward engineering goes from diagram to code; reverse engineering goes from code back to diagram. Reverse engineering does not change the code; it only produces a picture of it.

### Why reverse engineer?
- **To understand inherited (legacy) code** before changing it, as at the second shop.
- **To check the code against the design.** A recovered diagram that shows `Register` calling `SalesLineItem` directly reveals that someone broke the design (coupling Unit 4 tried to avoid).
- **To update documentation** after several iterations of coding, so the design model is true again.
- **To plan a re-design**, for example before moving a desktop POS to the web.

### Code to class diagram: the rules
Reverse engineering a class diagram applies the rules of Table 5.1 backwards:

| In C# | In the class diagram |
|---|---|
| `class X` | Class box `X` |
| Field of a simple type (`int`, `decimal`, `string`, `bool`, `DateTime`) | Attribute, with visibility from `private`/`public` |
| Field whose type is another class `Y` | Navigable association `X --> Y`, role name = field name |
| Field of type `List<Y>`, `Y[]` or similar | Association `X --> Y` with multiplicity `*` |
| Field of type `Dictionary<K, Y>` | Association to `Y`, often shown as qualified by `K` |
| `class X : Y` (Y a class) | Generalization, X is a kind of Y |
| `class X : IY` (IY an interface) | Realization |
| Public method | Operation with its parameters and return type |
| A class used only as a parameter or local variable | Dependency (dashed arrow) |

### What a tool does
A reverse-engineering tool reads the code with a parser, or reads the compiled program, builds an internal model of classes, members and relationships, and then draws the diagram. Program 5.6 is a tiny tool of this kind. It uses C# **reflection** (the ability of a running program to inspect the types, fields and methods of compiled code) to read the classes of Program 5.4 and print a Mermaid class diagram, applying the rules above.

```mermaid
%% caption: Figure 5.9 — How a reverse-engineering tool works
flowchart LR
  A[Source or compiled code] --> B[Parser or reflection]
  B --> C[Model: classes, members, references]
  C --> D[Layout and drawing]
  D --> E[Class diagram]
  C --> F[Call analysis or tracing] --> G[Sequence diagram]
```

```csharp
// Program 5.6 — A tiny reverse-engineering tool: read compiled classes, print a class diagram
using System.Reflection;

string[] pos = { "Payment", "ProductDescription", "ProductCatalog", "SalesLineItem", "Sale", "Register", "Store" };
Type[] types = pos.Select(name => Type.GetType(name)!).ToArray();
const BindingFlags Declared = BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.DeclaredOnly;

Console.WriteLine("classDiagram");
foreach (Type t in types)
{
    var links = new List<string>();
    Console.WriteLine($"  class {t.Name} {{");
    foreach (FieldInfo f in t.GetFields(Declared).Where(f => !f.Name.Contains('<')).OrderBy(f => f.MetadataToken))
    {
        Type ft = f.FieldType;
        Type? element = ft.IsGenericType ? ft.GetGenericArguments().Last() : null;
        if (types.Contains(ft))                                    // a reference to another class
            links.Add($"  {t.Name} --> {ft.Name} : {f.Name}");
        else if (element != null && types.Contains(element))      // a collection of another class
            links.Add($"  {t.Name} --> \"*\" {element.Name} : {f.Name}");
        else
            Console.WriteLine($"    -{f.Name} : {ft.Name}");
    }
    foreach (PropertyInfo pr in t.GetProperties(Declared).OrderBy(pr => pr.MetadataToken))
        Console.WriteLine($"    +{pr.Name} : {pr.PropertyType.Name}");
    foreach (MethodInfo m in t.GetMethods(Declared).Where(m => m.IsPublic && !m.IsSpecialName).OrderBy(m => m.MetadataToken))
        Console.WriteLine($"    +{m.Name}({string.Join(", ", m.GetParameters().Select(p => p.Name))}) {m.ReturnType.Name}");
    Console.WriteLine("  }");
    links.ForEach(Console.WriteLine);
}

// paste the classes of Program 5.4 here
```

Output:

```text
classDiagram
  class Payment {
    +Amount : Decimal
  }
  class ProductDescription {
    +ItemId : Int32
    +Description : String
    +Price : Decimal
  }
  class ProductCatalog {
    +GetProductDescription(itemId) ProductDescription
  }
  ProductCatalog --> "*" ProductDescription : descriptions
  class SalesLineItem {
    -quantity : Int32
    +GetSubtotal() Decimal
  }
  SalesLineItem --> ProductDescription : description
  class Sale {
    -dateTime : DateTime
    -isComplete : Boolean
    +IsComplete : Boolean
    +LineCount : Int32
    +MakeLineItem(description, quantity) Void
    +BecomeComplete() Void
    +GetTotal() Decimal
    +MakePayment(amount) Void
    +GetBalance() Decimal
  }
  Sale --> "*" SalesLineItem : lineItems
  Sale --> Payment : payment
  class Register {
    +CurrentSale : Sale
    +MakeNewSale() Void
    +EnterItem(itemId, quantity) Void
    +EndSale() Void
    +MakePayment(amount) Void
  }
  Register --> ProductCatalog : catalog
  Register --> Sale : currentSale
  class Store {
    +Catalog : ProductCatalog
    +Register : Register
  }
```

How Program 5.6 works, step by step (you need to understand it, not to write such code):

1. **Find the classes.** `Type.GetType(name)` finds the compiled class for each POS name.
2. **Read the fields.** For each field it decides: if the field's type is another POS class, it is a single association; if it is a generic collection (`List<T>`, `Dictionary<K, T>`) of a POS class, it is an association with `*`; otherwise it is an attribute and is printed in the box. Fields whose names contain `<` are hidden fields the compiler makes for properties, so they are skipped.
3. **Read the properties and public methods** and print them in the box. `MetadataToken` only keeps them in the order they were written.
4. **Print the association lines** after each box.

Drawn as a diagram, the output is Figure 5.10.

```mermaid
%% caption: Figure 5.10 — The class diagram recovered by Program 5.6
classDiagram
  class Payment {
    +Amount : Decimal
  }
  class ProductDescription {
    +ItemId : Int32
    +Description : String
    +Price : Decimal
  }
  class ProductCatalog {
    +GetProductDescription(itemId) ProductDescription
  }
  ProductCatalog --> "*" ProductDescription : descriptions
  class SalesLineItem {
    -quantity : Int32
    +GetSubtotal() Decimal
  }
  SalesLineItem --> ProductDescription : description
  class Sale {
    -dateTime : DateTime
    -isComplete : Boolean
    +IsComplete : Boolean
    +LineCount : Int32
    +MakeLineItem(description, quantity) Void
    +BecomeComplete() Void
    +GetTotal() Decimal
    +MakePayment(amount) Void
    +GetBalance() Decimal
  }
  Sale --> "*" SalesLineItem : lineItems
  Sale --> Payment : payment
  class Register {
    +CurrentSale : Sale
    +MakeNewSale() Void
    +EnterItem(itemId, quantity) Void
    +EndSale() Void
    +MakePayment(amount) Void
  }
  Register --> ProductCatalog : catalog
  Register --> Sale : currentSale
  class Store {
    +Catalog : ProductCatalog
    +Register : Register
  }
```

Commercial and free tools do the same with much more care. Examples include the Class Designer in Visual Studio, Enterprise Architect, Visual Paradigm, StarUML with a C# extension, and small command-line tools that turn C# into PlantUML text [verify]. Many IDEs can also show a *code map* or call hierarchy of a method, which is a first step towards a sequence diagram.

### What is lost on the way back
Compare Figure 5.10 with the design in Figure 5.4. The recovered diagram is correct about the code, but it is **not** the design. Several things were lost or blurred:

| Design information | What reverse engineering recovers |
|---|---|
| Multiplicity `1..*` (Sale to SalesLineItem) | Only `*`: a `List<T>` can be empty, so the lower bound 1 is invisible |
| Multiplicity `0..1` versus `1` | Nothing in Program 5.6; `Sale?` and `Sale` are the same type at run time. Tools that read nullable annotations in source code can do better [verify] |
| Composition (filled diamond, Sale owns its lines) | A plain association; code does not say who owns whom |
| Associations made by properties (`Store.Catalog`, `Store.Register`) | Shown as attributes, so `Store` appears to have no associations |
| Constants and static members (`VatRate`) | Missing, because the tool read only instance fields |
| Private helpers (`ProductCatalog.Add`) | Missing, because the tool showed only public methods |
| Types in design vocabulary (`Money`, `ItemID`) | Implementation types (`Decimal`, `Int32`) |
| Responsibilities, design patterns, the *reason* for a design | Not in the code at all, unless written in comments |
| Which classes matter | Every class, including helpers and generated code, all at once |

Some lost information can be added back by a person who knows the domain (for example, "a sale always has at least one line, so the multiplicity is `1..*`"). Some, such as *why* `Sale` and not `Register` computes the total, can only be recovered from people or documents. This is why a recovered diagram is a starting point, not a finished design.

::: {.example title="Recovering a class diagram by hand"}
The second shop's POS contains this class:

```csharp
public class Refund
{
    private readonly Sale originalSale;
    private readonly List<SalesLineItem> returnedLines = new();
    private string reason;

    public Refund(Sale originalSale, string reason)
    {
        this.originalSale = originalSale;
        this.reason = reason;
    }

    public Sale OriginalSale => originalSale;
    public string Reason => reason;
    public decimal GetAmount() => returnedLines.Sum(line => line.GetSubtotal());
}
```

1. **Class box.** `Refund`.
2. **Simple fields become attributes.** `reason` is a `string`, so write `-reason : String`.
3. **Single references become associations.** `originalSale` has type `Sale`: draw `Refund --> Sale` with role name `originalSale`. It is `readonly` and not nullable, so a sensible multiplicity is `1`; a human adds this, because tools often omit it.
4. **Collections become associations with `*`.** `returnedLines` is a `List<SalesLineItem>`: draw `Refund --> "*" SalesLineItem : returnedLines`. Should it be `1..*`? The code does not say; ask the shop whether an empty refund is allowed.
5. **Methods become operations.** `+GetAmount() : Money`. The body tells us `Refund` sends `GetSubtotal()` to each returned line, which is useful for the sequence diagram. The constructor `Refund(Sale, string)` tells us who must be known when a refund is created.
6. **Remove noise.** The properties `OriginalSale` and `Reason` only expose the fields. A tool would list them as two extra attributes; a person draws each piece of information once.
:::

### A process for understanding legacy code
Reverse engineering a real system is more than pressing a button. A practical order of work is:

1. **Collect what exists.** Source code, build scripts, database schema, any old documents, and the people who use the system.
2. **Recover the big structure first.** Draw a package or component diagram (Unit 4) from the namespaces and assemblies, so you know which parts exist before you look at classes.
3. **Recover class diagrams for one area at a time.** For the second shop, start with the sales classes. Hide helpers and generated code; add multiplicities, ownership and role names that you confirm with the users.
4. **Recover sequence diagrams for the key use cases**, such as Process Sale, by static reading and by tracing real runs.
5. **Compare with what the business needs**, mark the parts that must change, and only then start forward engineering the changes.

### Code to sequence diagram
A class diagram shows structure. To recover *behavior*, you draw a sequence diagram for one method, by one of two methods:

- **Static analysis**: read the method's code. Each call on another object becomes a message arrow, in the order of the statements; a `foreach` becomes a `loop` frame; an `if` becomes an `alt` or `opt` frame; `new X(...)` becomes a `create` message.
- **Dynamic analysis**: run the program and record the calls that actually happen, with a debugger, a profiler or logging statements. This shows the real path for one input, including which overriding method polymorphism chose, but only for that input.

::: {.example title="Recovering the sequence diagram for Register.EndSale and MakePayment"}
From Program 5.4:

```csharp
public void EndSale() => currentSale!.BecomeComplete();
public void MakePayment(decimal amount) => currentSale!.MakePayment(amount);
// and in Sale:
public void MakePayment(decimal amount) => payment = new Payment(amount);
```

1. **Lifelines.** The objects involved are the caller (the UI), `:Register`, `:Sale` and `:Payment`.
2. **First method.** `EndSale` contains one call on `currentSale`: draw `:Register` → `:Sale` with `BecomeComplete()`.
3. **Second method.** `MakePayment` on `Register` contains one call: `:Register` → `:Sale` with `MakePayment(amount)`.
4. **Nested call.** Inside `Sale.MakePayment`, `new Payment(amount)` becomes `create(amount)` from `:Sale` to a new `:Payment`.
5. **Compare with the design.** The result is exactly Figure 5.6, so the code follows the design for these messages.
:::

```mermaid
%% caption: Figure 5.11 — Sequence diagram recovered from Sale.GetTotal and SalesLineItem.GetSubtotal
sequenceDiagram
  participant S as :Sale
  participant SL as line : SalesLineItem
  participant PD as description : ProductDescription
  loop foreach line in lineItems
    S->>SL: GetSubtotal()
    SL->>PD: Price
    PD-->>SL: price
    SL-->>S: subtotal
  end
  S->>S: Math.Round(subtotal * VatRate, 2)
```

Figure 5.11 is recovered statically from `Sale.GetTotal()` in Program 5.4. It matches the design in Figure 5.7, with one extra detail the design left out: the VAT rounding.

Static analysis has a limit with polymorphism. If `Sale` held a `Payment` and called `payment.Authorize()`, the code alone could not tell you whether `CashPayment` or `CardPayment` would run; that is decided at run time (Unit 1). Dynamic analysis shows which one ran, but only for the inputs you tried.

::: misconception
**"A reverse-engineered diagram is the design."** It looks like one, so this is tempting. It is a picture of the *code*, mistakes included, without intent, multiplicities, ownership or the reasons for decisions. Treat it as raw material that a designer must clean up.

**"Reverse engineering means decompiling someone else's software to copy it."** That is one meaning in security work. In OOAD it means recovering a model of code you are entitled to maintain, usually your own organization's.
:::

::: keyidea
Reverse engineering recovers the structure (class diagrams) and behavior (sequence diagrams) of existing code, but loses design intent such as lower-bound multiplicities, ownership and the reasons for decisions, so a person must complete the picture.
:::

::: check
1. Program 5.6 shows `Sale --> "*" SalesLineItem` but the design says `1..*`. Explain why the tool cannot know the lower bound, and where the rule must live instead.
2. When would you use dynamic analysis rather than static analysis to recover a sequence diagram? Give one POS example.
3. A recovered diagram shows `Register --> SalesLineItem`. The design in Figure 5.4 has no such arrow. What might this tell you about the code?
:::

## 5.4 Exception and error handling in object oriented based software development
A customer at Sagarmatha Mart hands over a packet whose barcode is torn; the cashier types 9999, which is not in the catalog. A minute later the wallet server, the *Payment Authorization Service* actor of the use case model, does not reply. In Program 5.1, `FindProduct` would return `-1`, and if one caller forgot to check it, the program would read `prices[-1]` and crash, or worse, print a wrong bill. How should a set of cooperating objects report a problem that one object finds but another object must deal with?

::: definition
An **error** is any condition that stops an operation from doing its job: a bad input, a missing record, a failed device or network, or a bug. An **exception** is an object that represents such a condition, created and *thrown* by the code that detects it and *caught* by code that can handle it. **Exception handling** is the language mechanism (in C#: `throw`, `try`, `catch`, `finally`) that transfers control from the point of the error to the nearest suitable handler, skipping the normal code in between.
:::

In plain words: when an object cannot do what was asked, it does not return a special number that the caller might ignore. It throws an exception object that says what went wrong, and the program jumps to code written to deal with exactly that problem.

### Return codes versus exceptions
Structured programs (Program 5.1) report errors with *return codes*. This has three weaknesses:

1. **Easy to ignore.** Nothing forces the caller to check for `-1`.
2. **Mixed with normal results.** `-1` is also a possible integer; for a price there may be no spare value to mean "error".
3. **Hard to pass upwards.** If the error is found three calls deep, every function on the way must check the code and return its own code.

An exception fixes all three. It cannot be silently ignored: if nobody catches it, the program stops with a message. It travels on its own channel, separate from return values. And it *propagates* automatically: it passes up through every method that does not catch it.

::: definition
**Propagation** is the movement of a thrown exception up the **call stack** (the chain of methods that are currently running, each called by the one below it) until a `catch` block for its type is found. Each method that it passes through ends at once, after running its `finally` blocks.
:::

### try, catch and finally
A `try` block holds code that might fail. One or more `catch` blocks follow, each for one exception type; the first matching one runs. A `finally` block runs **whether or not** an exception happened, so it is the place to release resources such as files, printers and database connections. Program 5.7 uses two exception types that the .NET library itself throws.

```csharp
// Program 5.7 — try, catch and finally with the library's own exceptions
var prices = new Dictionary<int, decimal> { [1001] = 25m, [1002] = 60m, [1003] = 45m };
string[][] scans = { ["1001", "4"], ["1002", "three"], ["9999", "1"] };   // item ID and quantity as typed

foreach (string[] scan in scans)
{
    try
    {
        int itemId = int.Parse(scan[0]);
        int quantity = int.Parse(scan[1]);          // may throw FormatException
        decimal price = prices[itemId];             // may throw KeyNotFoundException
        Console.WriteLine($"Added {itemId} x {quantity} = NPR {price * quantity:F2}");
    }
    catch (FormatException ex)
    {
        Console.WriteLine($"Bad quantity: {ex.Message}");
    }
    catch (KeyNotFoundException ex)
    {
        Console.WriteLine($"Unknown item: {ex.Message}");
    }
    finally
    {
        Console.WriteLine("  scanner ready");      // runs every time, error or not
    }
}
```

Output:

```text
Added 1001 x 4 = NPR 100.00
  scanner ready
Bad quantity: The input string 'three' was not in a correct format.
  scanner ready
Unknown item: The given key '9999' was not present in the dictionary.
  scanner ready
```

For the first scan everything works, and only `finally` runs after the `try`. For `"three"`, `int.Parse` throws a `FormatException`; the rest of the `try` block is skipped (no price lookup), the first `catch` runs, then `finally`. For `9999`, the dictionary throws `KeyNotFoundException`; the second `catch` runs. The messages come from the .NET library itself.

Three rules about `catch` blocks:

- **Catch specific types.** `catch (Exception)` catches everything, including bugs you did not expect, such as a `NullReferenceException`, and hides them.
- **Order from specific to general.** Since a `catch` for a base class also catches its subclasses, a `catch (Exception)` placed first would make the later blocks unreachable (the C# compiler reports this as an error).
- **Never leave a catch block empty.** An empty `catch { }` *swallows* the error: the program continues as if nothing happened, with wrong data.

### Exceptions are objects: custom exception classes
In .NET every exception is an object of a class derived from `System.Exception`, which carries a `Message`, a `StackTrace` (the list of methods it passed through) and an optional `InnerException` (an earlier exception that caused this one). Because exceptions are classes, you design them like any other classes: with a hierarchy, and with attributes that carry useful information.

For the POS, a base class `PosException` groups all errors of our domain, and subclasses name specific problems. `ItemNotFoundException` carries the item ID that was not found, so a handler can show it or log it.

```mermaid
%% caption: Figure 5.12 — Exception class hierarchy for the POS
classDiagram
  class Exception {
    <<exception>>
    +Message : String
    +StackTrace : String
    +InnerException : Exception
  }
  class PosException {
    <<exception>>
  }
  class ItemNotFoundException {
    <<exception>>
    +ItemId : Integer
  }
  class PaymentUnavailableException {
    <<exception>>
  }
  Exception <|-- PosException
  PosException <|-- ItemNotFoundException
  PosException <|-- PaymentUnavailableException
```

Conventions for custom exceptions in C#: the class name ends in `Exception`; it derives from `Exception` or from your own base class; it has a constructor taking a message and, where useful, one taking a message and an inner exception; the message is a complete sentence. Program 5.8 throws `ItemNotFoundException` deep in the catalog and catches it in the top-level code.

```csharp
// Program 5.8 — A custom exception travels from the catalog up to the caller
var register = new Register(new ProductCatalog());
register.MakeNewSale();
foreach (int itemId in new[] { 1001, 9999, 1003 })
{
    try
    {
        register.EnterItem(itemId, 1);
        Console.WriteLine($"Main: item {itemId} added");
    }
    catch (ItemNotFoundException ex)
    {
        Console.WriteLine($"Main: {ex.Message} Please scan again.");
    }
}
Console.WriteLine($"Main: {register.LineCount} line(s) in the sale");

public class PosException : Exception                       // base class for all POS errors
{
    public PosException(string message) : base(message) { }
    public PosException(string message, Exception inner) : base(message, inner) { }
}

public class ItemNotFoundException : PosException
{
    public int ItemId { get; }
    public ItemNotFoundException(int itemId)
        : base($"Item {itemId} is not in the catalog.") => ItemId = itemId;
}

public class ProductCatalog
{
    private readonly Dictionary<int, string> descriptions = new()
    {
        [1001] = "Instant noodles", [1002] = "Bathing soap", [1003] = "Biscuits",
    };

    public string GetProductDescription(int itemId)
    {
        if (!descriptions.TryGetValue(itemId, out string? description))
            throw new ItemNotFoundException(itemId);
        return description;
    }
}

public class Register
{
    private readonly ProductCatalog catalog;
    private List<string> lines = new();
    public Register(ProductCatalog catalog) => this.catalog = catalog;

    public int LineCount => lines.Count;
    public void MakeNewSale() => lines = new List<string>();

    public void EnterItem(int itemId, int quantity)
    {
        Console.WriteLine($"Register: looking up {itemId}");
        try
        {
            string description = catalog.GetProductDescription(itemId);
            lines.Add($"{description} x {quantity}");
        }
        finally
        {
            Console.WriteLine("Register: display refreshed");
        }
    }
}
```

Output:

```text
Register: looking up 1001
Register: display refreshed
Main: item 1001 added
Register: looking up 9999
Register: display refreshed
Main: Item 9999 is not in the catalog. Please scan again.
Register: looking up 1003
Register: display refreshed
Main: item 1003 added
Main: 2 line(s) in the sale
```

To keep the program short, the catalog here returns only the description text (`string`), not a `ProductDescription` object as in Program 5.4; the exception handling is the same either way.

Follow item 9999. `GetProductDescription` throws. The exception propagates out of the catalog method into `EnterItem`, which has no `catch`, only a `finally`; so `EnterItem` prints "display refreshed" and ends. The exception reaches the `try` in the top-level code, whose `catch` prints the message. Note that "Main: item 9999 added" is **never** printed: the statement after the failed call was skipped. The loop then carries on with 1003, so the sale ends with 2 lines.

::: {.example title="Predicting output when nobody catches"}
Remove the `try`/`catch` from the top-level code of Program 5.8, keeping the classes the same:

```csharp
// Variant of Program 5.8 — the same classes, but no try/catch in the top-level code
var register = new Register(new ProductCatalog());
register.MakeNewSale();
foreach (int itemId in new[] { 1001, 9999, 1003 })
{
    register.EnterItem(itemId, 1);
    Console.WriteLine($"Main: item {itemId} added");
}
```

1. **Item 1001** works as before: three lines of output.
2. **Item 9999.** "Register: looking up 9999" is printed, then the catalog throws. No method on the call stack has a matching `catch`.
3. **Unhandled exception.** The .NET runtime prints `Unhandled exception.`, the exception's type and message and its stack trace, and ends the program with an error code. Item 1003 is never scanned.
4. **The finally block.** In our test with .NET 10 on Linux, the runtime printed the error first and then still ran the `finally` block of `EnterItem`. The C# language does not promise that `finally` runs when an exception is never caught, so never rely on it in that case [verify].

The real output (each `at` line also shows the file name and line number):

```text
Register: looking up 1001
Register: display refreshed
Main: item 1001 added
Register: looking up 9999
Unhandled exception. ItemNotFoundException: Item 9999 is not in the catalog.
   at ProductCatalog.GetProductDescription(Int32 itemId)
   at Register.EnterItem(Int32 itemId, Int32 quantity)
   at Program.<Main>$(String[] args)
Register: display refreshed
```
:::

::: {.interactive file="exception-propagation.html"}
Set the item IDs to `1001, 9999, 1003`, Register to **no catch**, the `catch` in Main **on** and `finally` **on**: this is Program 5.8. Predict the output, then step through it and watch the call stack. Now set Register to **catch and handle** and step again. Which line in the output is now false, and why is swallowing the exception at that level a bug?
:::

::: {.try title="Log and re-throw"}
The shop wants every unknown item written to a log at the register, but the top-level code must still tell the cashier to scan again. Change `EnterItem` in Program 5.8.

1. **Done:** add `catch (ItemNotFoundException ex)` between the `try` and the `finally` blocks of `EnterItem`.
2. **Done:** inside it, print `Register: logged "<message>"` as a stand-in for writing to a log file.
3. **Your turn:** write the last statement of the `catch` block, so that the exception continues to the top-level code with its original stack trace.
4. **Your turn:** predict the complete output for items 1001, 9999 and 1003. In which order do the log line, the `finally` line and the top-level message appear?
:::

### throw versus throw ex
Sometimes a method catches an exception only to log it, then passes it on. C# has two ways to pass it on, and they are not the same.

- `throw;` (with no expression, allowed only inside a `catch`) **re-throws the same exception** with its original stack trace.
- `throw ex;` throws the exception object again **as if it were new at this point**: its stack trace is reset to start here. The information about where the error really happened is lost.

```csharp
// Program 5.9 — "throw;" keeps the original stack trace, "throw ex;" replaces it
using System.Diagnostics;

foreach (bool plainThrow in new[] { true, false })
{
    try
    {
        new Register(plainThrow).EnterItem(9999);
    }
    catch (KeyNotFoundException ex)
    {
        var frames = new StackTrace(ex).GetFrames().Select(f => f.GetMethod()!.Name);
        Console.WriteLine($"{(plainThrow ? "throw;   " : "throw ex;")} trace: {string.Join(" <- ", frames)}");
    }
}

public class ProductCatalog
{
    public string GetProductDescription(int itemId) =>
        throw new KeyNotFoundException($"Item {itemId} is not in the catalog.");
}

public class Register(bool plainThrow)
{
    private readonly ProductCatalog catalog = new();

    public void EnterItem(int itemId)
    {
        try
        {
            catalog.GetProductDescription(itemId);
        }
        catch (KeyNotFoundException ex)
        {
            Console.WriteLine($"Register: logged \"{ex.Message}\"");
            if (plainThrow)
                throw;          // re-throw the same exception, trace intact
#pragma warning disable CA2200      // the compiler warns about this line; we do it on purpose
            else
                throw ex;       // starts a new trace from here
#pragma warning restore CA2200
        }
    }
}
```

Output:

```text
Register: logged "Item 9999 is not in the catalog."
throw;    trace: GetProductDescription <- EnterItem <- <Main>$
Register: logged "Item 9999 is not in the catalog."
throw ex; trace: EnterItem <- <Main>$
```

The stack trace lists methods from where the exception was thrown down to the top-level code (`<Main>$` is the name the compiler gives the top-level statements). With `throw;` the trace still starts in `GetProductDescription`, where the problem is. With `throw ex;` it starts in `EnterItem`, and a programmer reading the log would look for the bug in the wrong method. The .NET code analyzers that run with every `dotnet build` even warn about `throw ex;` (rule CA2200); Program 5.9 has to switch that warning off to show the problem. The rule: **to pass on the same exception, write `throw;`. To add information, throw a new exception and pass the old one as its inner exception.**

### Checked exceptions: Java versus C#
You know exceptions from Java, where there are two kinds. A **checked exception** (such as `IOException`) must either be caught or be declared in the method header with `throws`; the compiler refuses code that ignores it. An **unchecked exception** (a subclass of `RuntimeException`, such as `NullPointerException`) needs neither. C# has **only unchecked exceptions**: there is no `throws` clause, and the compiler never forces you to catch anything. The C# designers judged that forced declarations lead programmers to write empty `catch` blocks just to satisfy the compiler [verify].

So in C# the list of exceptions a method can throw is part of its *documentation*, not of its signature. Write it in XML documentation comments (`/// <exception cref="ItemNotFoundException">`) and in the design (see "Exceptions in UML" below), so that the caller knows what to expect.

### Releasing resources: finally and using
A receipt file, a database connection or the cash drawer's port must be released even when an error happens halfway. `finally` does this, but C# has a shorter form for any object that implements `IDisposable`: the `using` statement calls the object's `Dispose()` method when the block ends, normally or by an exception.

```csharp
public class ReceiptPrinter
{
    public void Save(string path, decimal total)
    {
        using var receipt = new StreamWriter(path);   // closed when Save ends, even after an exception
        receipt.WriteLine("Sagarmatha Mart");
        receipt.WriteLine($"Total NPR {total:F2}");
    }
}
```

The compiler turns this `using` into a `try`/`finally` whose `finally` calls `receipt.Dispose()`, which closes the file.

### Where to catch: exceptions in a layered design
Larman organizes a system into **layers**, groups of classes with one kind of job, where a higher layer calls the layer below it. The POS has three: the **UI layer** (the cashier's screen), the **domain layer** (`Register`, `Sale` and friends) and the **technical services layer** (database access, the payment gateway, the receipt printer). An exception usually starts in a low layer and is best handled in a higher one. Three guidelines decide where each `catch` goes:

1. **Catch only where you can do something useful**: retry, use another method, or tell the user. Otherwise let the exception propagate.
2. **Translate at layer boundaries.** A technical exception such as `TimeoutException` or a database error means nothing to the domain. The technical-services class (often an Adapter, Unit 4) catches it and throws a domain exception such as `PaymentUnavailableException`, with the original as the inner exception. This is called **exception translation** (or wrapping). Higher layers then depend only on domain exceptions, not on a vendor's library.
3. **Have a last handler at the top.** The UI layer, or the program's entry point, catches what is left, shows a polite message, logs the details, and keeps the counter running if that is safe.

Larman's book gives these ideas pattern names: *Convert Exceptions* (guideline 2), *Name the Problem Not the Thrower* (call it `ItemNotFoundException`, not `CatalogException`), and *Centralized Error Logging* and *Error Dialog* (guideline 3) [verify].

```mermaid
%% caption: Figure 5.13 — Where exceptions are thrown, translated and caught
flowchart TB
  subgraph UI[UI layer]
    U[Screen: catch, inform, log]
  end
  subgraph DOM[Domain layer]
    D[Register, Sale: let pass]
  end
  subgraph TS[Technical services layer]
    T[Adapter: translate]
    SDK[Wallet SDK: throws]
  end
  SDK -->|TimeoutException| T
  T -->|PaymentUnavailableException| D
  D -->|propagates| U
```

Program 5.10 follows Figure 5.13. `WalletSdk` stands in for the third-party library through which the POS talks to the Payment Authorization Service; here that service times out. The adapter translates the timeout; `Register` does not catch, because it cannot fix a network fault; the UI catches the domain exception, tells the cashier what to do and logs the technical cause from `InnerException`.

```csharp
// Program 5.10 — Layers: the adapter translates, the domain passes on, the UI decides
// ---- UI layer: the cashier's screen ----
var register = new Register(new WalletGatewayAdapter(new WalletSdk(online: false)));
try
{
    register.PayByWallet("98XXXXXX21", 418.10m);
}
catch (PaymentUnavailableException ex)
{
    Console.WriteLine($"Screen: {ex.Message} Please ask for cash or card.");
    Console.WriteLine($"Log:    {ex.InnerException!.GetType().Name}: {ex.InnerException.Message}");
}

// ---- Domain layer ----
public class PaymentUnavailableException(string message, Exception inner) : Exception(message, inner);

public interface IPaymentGateway
{
    void Charge(string walletId, decimal amount);
}

public class Register(IPaymentGateway gateway)
{
    public void PayByWallet(string walletId, decimal amount)
    {
        gateway.Charge(walletId, amount);    // no try/catch: Register cannot fix a network fault
        Console.WriteLine($"Paid NPR {amount:F2} by wallet");
    }
}

// ---- Technical services layer ----
public class WalletGatewayAdapter(WalletSdk sdk) : IPaymentGateway   // Adapter (Unit 4)
{
    public void Charge(string walletId, decimal amount)
    {
        try
        {
            sdk.SendPaymentRequest(walletId, (long)(amount * 100));      // the SDK counts paisa
        }
        catch (TimeoutException ex)
        {
            throw new PaymentUnavailableException("The wallet service is not answering.", ex);
        }
    }
}

public class WalletSdk(bool online)                     // stands in for a third-party library
{
    public void SendPaymentRequest(string walletId, long paisa)
    {
        if (!online) throw new TimeoutException($"No reply from wallet server after 30 s (request {paisa} paisa).");
    }
}
```

Output:

```text
Screen: The wallet service is not answering. Please ask for cash or card.
Log:    TimeoutException: No reply from wallet server after 30 s (request 41810 paisa).
```

The amount travels as 418.10 × 100 = 41810 paisa, as the log shows. The line "Paid NPR 418.10 by wallet" is not printed, because `Charge` never returned normally. The cashier sees a sentence they can act on; the programmer reading the log sees the real cause.

| Layer | Typical action | POS example |
|---|---|---|
| Technical services | Catch library exceptions, translate to domain exceptions, keep the original as inner exception | Timeout becomes `PaymentUnavailableException` |
| Domain | Throw domain exceptions when a rule is broken; usually let others pass; use `finally` to restore state | `ItemNotFoundException`, `InvalidOperationException` when no sale is in progress |
| UI | Catch, show a clear message, log the details, continue if safe | "Please ask for cash or card." |

### Expected problems: validate instead of throw
Exceptions are for *exceptional* situations. Some problems are part of normal use: a cashier mistypes a quantity many times a day. For these, check first and avoid the exception. C# offers the **Try pattern**: `int.TryParse(text, out int quantity)` returns `false` instead of throwing, and `Dictionary.TryGetValue` (used inside `ProductCatalog` in Program 5.8) does the same for lookups. Validate user input in the UI layer, close to the user, and keep exceptions for the cases that the current method cannot handle. Exceptions also cost more run time than an `if`, so do not use them for ordinary control flow such as ending a loop.

### Exceptions in UML
UML has several ways to record exceptions in a design, so that programmers know which errors to throw and catch.

- **Class diagrams.** Exception classes are drawn as ordinary classes, often marked with the stereotype `«exception»`, with generalization arrows for the hierarchy, as in Figure 5.12. An operation's possible exceptions can be listed in its property string, or, as Larman shows, in an extra compartment of the class box headed "exceptions thrown" [verify].
- **Sequence diagrams.** UML 2 has no special arrow for an exception. A common convention is a dashed return arrow from the thrower, labelled with the exception, combined with a `break` frame: a `break` fragment runs instead of the rest of the enclosing interaction, which is exactly what an exception does.
- **Activity diagrams.** UML 2 has an *exception handler* notation: a zigzag "lightning bolt" arrow from a protected action to a handler action, labelled with the exception type. An *interruptible region* (a dashed rounded box) with a lightning-bolt edge shows that an event, such as a cancel, ends all actions inside it.
- **State diagrams** (Unit 4). An error decides which transition fires. In Unit 4's `Sale` state machine, a payment that is too small makes the guard `[amount >= total]` false, and a refused card or wallet payment is never recorded; in both cases the sale stays in `AwaitingPayment`. The cashier can then try another payment or cancel, moving it to `Cancelled`.

```mermaid
%% caption: Figure 5.14 — Showing ItemNotFoundException in a sequence diagram with a break frame
sequenceDiagram
  participant UI as :CashierScreen
  participant R as :Register
  participant PC as :ProductCatalog
  UI->>R: EnterItem(9999, 1)
  R->>PC: GetProductDescription(9999)
  break item 9999 not in catalog
    PC--)UI: ItemNotFoundException
    UI->>UI: show "Please scan again"
  end
  Note over R: MakeLineItem is skipped
```

In Figure 5.14 the exception jumps from the catalog straight to the UI, passing through `Register` without a handler. The note after the `break` frame shows that the rest of `EnterItem` never runs. Mermaid draws `break` as a labelled box; in standard UML it is a frame with the keyword `break` in its corner.

::: {.example title="Designing the errors for Make Payment"}
Requirement: *"If a card or wallet payment cannot be authorized, the system shall tell the cashier and allow another payment method."*

1. **List the error conditions.** The payment service is not reachable (timeout); the payment is refused (not enough balance); the amount is less than the total.
2. **Name domain exceptions.** `PaymentUnavailableException` and `PaymentDeclinedException`, both subclasses of `PosException`. A cash amount below the total is different: it is a business rule, so `Sale` itself enforces it, as the guard `[amount >= total]` in Unit 4's state machine says: the payment is not recorded and the sale stays in `AwaitingPayment`. The screen may also compare the amount with the total to show a friendly message at once, but that is only a convenience; the rule lives in the domain, so it holds for every screen. (Program 5.4 is the first iteration and does not check it yet; a later iteration adds the check to `Sale.MakePayment`.)
3. **Decide who throws.** The gateway adapter in technical services translates timeouts into `PaymentUnavailableException` and a "refused" reply into `PaymentDeclinedException`.
4. **Decide who catches.** The domain cannot choose another payment method; the cashier can. So the UI layer catches `PosException` subclasses, shows the message and offers other methods.
5. **Record it in UML.** Add the two classes to the exception hierarchy (Figure 5.12) and a `break` frame to the `MakePayment` sequence diagram.
:::

::: misconception
**"Catch every exception everywhere, to be safe."** It feels safe, but a `catch` that cannot fix the problem only hides it. The interactive page shows the result: `Register` catches the unknown item and the top-level code prints "item 9999 added", a false statement that leads to a wrong bill. Catch where you can act.

**"`throw ex;` and `throw;` are the same."** Both re-throw, so it is tempting. `throw ex;` discards where the error really happened (Program 5.9).

**"`finally` is only for errors."** `finally` runs on the normal path too; it is for clean-up that must always happen.
:::

::: keyidea
Throw a specific exception object where a problem is detected, let it propagate through layers that cannot fix it, translate technical exceptions into domain ones at layer boundaries, and catch only where something useful can be done, re-throwing with `throw;` when you must pass the same exception on.
:::

::: check
1. In Program 5.8, suppose `EnterItem` has no `finally` block. Which output line disappears, and does the program still finish? Explain.
2. A colleague writes `catch (Exception) { }` around the whole of `Register.MakePayment`. Describe one way this could lose money for the shop.
3. Why should `WalletGatewayAdapter`, not `Register`, convert `TimeoutException` into `PaymentUnavailableException`? Use the idea of coupling from Unit 4.
:::

## Connections
This last unit closes the loop that Unit 1 opened. **Unit 1** defined OOA, OOD and OOP and showed small C# programs; here OOP became a disciplined translation of a design, not a fresh start. **Unit 2** gave the UML notation and the Unified Process: implementation is the discipline that dominates its construction phase, and round-trip engineering is how the model and code stay consistent across iterations. **Unit 3** produced the domain model and system sequence diagrams for Process Sale; the system operations found there (`MakeNewSale`, `EnterItem`, `EndSale`, `MakePayment`) are exactly the public methods of `Register` in Program 5.4. **Unit 4** assigned responsibilities with GRASP and GoF patterns, decided visibility and drew the interaction diagrams; in this unit every one of those decisions became a field, a constructor or a statement, and the Adapter pattern became the natural place to translate exceptions.

The path from requirement to running code is now complete: use case → domain model → system sequence diagram → interaction diagrams and DCD → C# classes and methods → tests. Reverse engineering lets you walk the same path backwards when you meet code without a design.

In practice you will meet these ideas in every software job. Modern IDEs generate class skeletons and draw class diagrams; unit-testing frameworks support test-first development; and every web or mobile application needs a clear policy for where errors are caught, logged and shown. Your Software Engineering course this semester covers testing and maintenance in more depth; this unit gives you the object-oriented view of both.

## Summary
- Structured implementation organizes a program as functions acting on shared data; object-oriented implementation organizes it as objects that own their data and cooperate through messages, so changes stay local and the code mirrors the design.
- Forward engineering maps a design class diagram to class definitions: attributes become fields or properties, navigable associations become reference attributes, multiplicity `*` or `1..*` becomes a collection, `0..1` a nullable reference, and operations become method signatures.
- Interaction diagrams give method bodies: each message an object receives is one of its methods, and the messages it sends during that activation are the method's statements; `create` becomes `new` and a `loop` frame becomes `foreach`.
- Implement and test classes from least-coupled to most-coupled (Payment and ProductDescription first, Store last), and write tests before the code they test.
- Reverse engineering recovers class and sequence diagrams from code by static or dynamic analysis, but loses lower-bound multiplicities, ownership, design vocabulary and design intent, so a person must complete the picture.
- Round-trip engineering keeps the design model and the code consistent in both directions.
- An exception is an object thrown where an error is detected; it propagates up the call stack until a matching `catch`, and `finally` blocks run on the way.
- Custom exception classes form a hierarchy (such as `PosException` and its subclasses) and carry data about the error.
- `throw;` re-throws an exception with its original stack trace; `throw ex;` loses where the error happened.
- In a layered design, technical services translate library exceptions into domain exceptions, the domain usually lets them pass, and the UI layer catches them, informs the user and logs the details.

## Key terms
| Term | Meaning |
|---|---|
| Implementation | Turning a design into source code, building it and testing the parts. |
| Object-oriented implementation | Implementation as classes whose objects own their data and cooperate by messages. |
| Structured (procedural) implementation | Implementation as functions acting on separately kept, often shared, data. |
| Forward engineering | Producing source code from a design model. |
| Code generation | A tool automatically producing code (usually skeletons) from a model. |
| Reference attribute | An attribute that refers to another object; implied by a navigable association. |
| Test-first development | Writing an automated test before the code it tests, then making it pass. |
| Reverse engineering | Producing a design-level description, such as UML diagrams, from existing code. |
| Round-trip engineering | Keeping model and code consistent in both directions. |
| Error | A condition that stops an operation from doing its job. |
| Exception | An object representing an error, thrown where it is detected and caught where it can be handled. |
| Exception handling | The language mechanism (`throw`, `try`, `catch`, `finally`) that moves control from an error to its handler. |
| Propagation | An exception moving up the call stack until a matching `catch` is found. |
| Call stack | The chain of methods currently running, each called by the one below it. |

## Practice questions

### Short answer
**Q1.** What is forward engineering? *[2 marks · Remember]*

**Q2.** Define reverse engineering and round-trip engineering. *[2 marks · Remember]*

**Q3.** What is a reference attribute? Give one example from the POS. *[2 marks · Understand]*

**Q4.** Write the C# field for the association `Sale --> "1..*" SalesLineItem : lineItems`. *[2 marks · Apply]*

**Q5.** State the purpose of the `finally` block. *[2 marks · Understand]*

**Q6.** Differentiate between `throw;` and `throw ex;` in C#. *[2 marks · Understand]*

### Medium answer
**Q7.** Compare structured and object-oriented implementation, using a POS example to show how each handles a change in requirements. *[5 marks · Analyze]* *(links Unit 1)*

**Q8.** Explain how a design class diagram is mapped to C# class definitions. Illustrate with the class `SalesLineItem`. *[5 marks · Apply]*

**Q9.** What information is lost when a class diagram is reverse-engineered from code? Explain with examples. *[5 marks · Analyze]*

**Q10.** Explain exception propagation with a short C# example. What happens if no method catches the exception? *[5 marks · Apply]*

### Long answer
**Q11.** Explain how interaction diagrams are mapped to method bodies. Using the `EnterItem` and `MakePayment` interaction diagrams of Process Sale, write the C# methods of `Register` and `Sale`, and explain the order in which you would implement the POS classes. *[10 marks · Apply]* *(links Unit 4)*

**Q12.** Discuss exception and error handling in object-oriented software. Cover `try`/`catch`/`finally`, custom exception classes, where exceptions should be caught in a layered architecture, and how exceptions are shown in UML. *[10 marks · Evaluate]* *(links Unit 4)*

**Q13.** *(Case)* Sagarmatha Mart adds the use case **Handle Returns**: the Cashier enters the receipt number of an earlier sale and the items being returned, and the system refunds their price plus VAT, in cash only; a refund above NPR 5,000 needs a Supervisor's approval. (a) Draw a small DCD for the classes `ReturnsDesk`, `Refund`, `Sale` and `SalesLineItem`, and write the C# class definition of `Refund` from it. (b) Write the method `ReturnsDesk.ProcessReturn` from this interaction: the desk asks a `SaleLog` for the sale with the given receipt number, creates a `Refund` for that sale, and adds each returned line to it. (c) Design the exceptions for an unknown receipt number and for returning more items than were bought, and say in which layer each is caught. *[10 marks · Create]* *(links Unit 3)*

## Answers

### Before you start
1. `Sale`. By Creator, the class that contains (aggregates) the `SalesLineItem` objects and records them should create them; a sale is made of its line items.
2. `1..*` means "at least one, with no upper limit". Example: a completed sale has one or more sales line items.
3. A solid line with a filled arrowhead is a synchronous message (a call: the sender waits). A dashed arrow is a reply (return) message carrying the result back.

### 5.1 Introduction (object oriented implementation; structured vs object oriented based implementation)
1. Program 5.1 would need a second set of sale arrays and counter (`lineProduct2`, `lineQty2`, `lineCount2`) or two-dimensional arrays indexed by counter number, and every function would need an extra parameter saying which counter's data to use. Program 5.2 needs no change because each `Register` holds its own `Sale` object; creating another register creates another, independent sale.
2. `prices[-1]` throws an `IndexOutOfRangeException` in C# (in C it would read random memory and print a wrong price without any error). Either way the error appears far from its cause: the real problem was the unknown item, but the crash or wrong bill shows up later.
3. A small, stable, calculation-heavy program, for example a one-off script that converts a price list file from one format to another. It has few concepts, will not grow, and a set of functions is simpler to write and read than a class design.

### 5.2 Mapping design to code (Forward Engineering): class diagram to object oriented code, interaction diagram to object oriented code
1. `private Sale? currentSale;`. The `?` says the reference may be `null` (multiplicity `0..1`): there may be no sale in progress, so code that uses it must check or be sure a sale was started.
2. `public void MakePayment(decimal amount) => payment = new Payment(amount);` (with a field `private Payment? payment;`).
3. `Register.EnterItem` calls `Sale.MakeLineItem`, and `Register` holds a `Sale` field, so `Register` does not compile until `Sale` exists. `SalesLineItem` uses only `ProductDescription`, which has no dependencies, so it can be written and tested as soon as `ProductDescription` exists.

**Your turn:** `Sale` holds the `lineItems` list, so by Information Expert `Sale` should answer the question. Body: `public int LineCount => lineItems.Count;`. (Program 5.4 already contains exactly this property, and its output line `Lines: 3` is the test of step 2 passing.) A second test: `Check("a new sale has 0 lines", new Sale().LineCount == 0);` with expected value 0.

### 5.3 Mapping code to design (Reverse Engineering)
1. In C#, a `List<SalesLineItem>` can hold zero or more items; the type is the same whether the design said `*` or `1..*`. The lower bound is a rule of the domain, so it must live in code that enforces it (for example `EndSale` refusing an empty sale), in a test, or in the design documents; the tool cannot see it in the field's type.
2. Use dynamic analysis when the path depends on run-time values or polymorphism, so that reading the code does not tell you which methods actually run. Example: to see which `Payment` subclass's `Authorize()` runs for a wallet payment, run a wallet sale and record the calls.
3. Some code in `Register` uses `SalesLineItem` directly, for example creating line items itself or reading their subtotals. This breaks the design (Creator gave that job to `Sale`) and raises coupling; the code should be checked and probably refactored back to the design.

### 5.4 Exception and error handling in object oriented based software development
1. The line "Register: display refreshed" after "Register: looking up 9999" disappears, because nothing in `EnterItem` runs once the exception leaves it. The program still finishes: the `catch` in the top-level code still handles the exception, and items 1001 and 1003 are processed as before (for them the line also disappears, since it was printed only by `finally`).
2. If the gateway times out or refuses the payment, the empty `catch` swallows the exception, `MakePayment` returns normally, and the sale may be recorded as paid. The customer leaves with the goods, but no money was received.
3. `TimeoutException` comes from the wallet library, a technical detail. If `Register` caught it, the domain layer would be coupled to that library's exception types, and switching to another wallet provider could change them. The adapter already depends on the library (its job is to wrap it), so translating there keeps the domain coupled only to its own `PaymentUnavailableException` (Low Coupling).

**Your turn:** the last statement is `throw;`, which passes the same exception on with its stack trace intact (`throw ex;` would reset it). The complete `Register` class:

```csharp
// Variant of Program 5.8 — EnterItem logs and re-throws
public class Register
{
    private readonly ProductCatalog catalog;
    private List<string> lines = new();
    public Register(ProductCatalog catalog) => this.catalog = catalog;

    public int LineCount => lines.Count;
    public void MakeNewSale() => lines = new List<string>();

    public void EnterItem(int itemId, int quantity)
    {
        Console.WriteLine($"Register: looking up {itemId}");
        try
        {
            string description = catalog.GetProductDescription(itemId);
            lines.Add($"{description} x {quantity}");
        }
        catch (ItemNotFoundException ex)
        {
            Console.WriteLine($"Register: logged \"{ex.Message}\"");
            throw;
        }
        finally
        {
            Console.WriteLine("Register: display refreshed");
        }
    }
}
```

Output, with the rest of Program 5.8 unchanged:

```text
Register: looking up 1001
Register: display refreshed
Main: item 1001 added
Register: looking up 9999
Register: logged "Item 9999 is not in the catalog."
Register: display refreshed
Main: Item 9999 is not in the catalog. Please scan again.
Register: looking up 1003
Register: display refreshed
Main: item 1003 added
Main: 2 line(s) in the sale
```

The order for 9999 is: the `catch` runs first (log line), then `finally` as the exception leaves `EnterItem`, then the top-level `catch`. You can check this on the interactive page with Register set to **catch, log and throw;**.

### Practice questions
**Q1.** Forward engineering is producing source code from a design model: class definitions from design class diagrams, and method bodies from interaction diagrams. When a tool does it automatically it is called code generation.

**Q2.** Reverse engineering is analyzing existing code to produce a higher-level description, such as UML class and sequence diagrams. Round-trip engineering keeps the model and code consistent in both directions: forward engineering after model changes, reverse engineering after code changes.

**Q3.** A reference attribute is an attribute whose value is a reference to another object, not a simple value. It comes from a navigable association in the DCD. Example: `SalesLineItem` has the reference attribute `description` of type `ProductDescription`.

**Q4.** `private readonly List<SalesLineItem> lineItems = new();`. The multiplicity is greater than one, so the field is a collection; the role name gives the field name. The lower bound 1 must be checked by code.

**Q5.** A `finally` block contains code that runs whether the `try` block finishes normally or with an exception. It is used for clean-up that must always happen, such as closing files or connections and refreshing a display.

**Q6.** `throw;` re-throws the caught exception with its original stack trace, so the log still shows where the error happened. `throw ex;` throws the same object as if new, resetting the stack trace to the current method, so the origin is lost.

**Q7.** Marking points:

- Definition of structured implementation: functions acting on shared data. (1)
- Definition of OO implementation: objects owning data, cooperating by messages. (1)
- POS example of a change in the structured version, showing changes spread across functions. (1)
- Same change in the OO version, showing it stays local. (1)
- At least three criteria compared, with a judgement of when each fits. (1)

Model answer: Structured implementation builds a program as a set of functions that act on data stored separately, often in global variables or arrays. A POS written this way keeps the catalog and the current sale in arrays, and functions such as `EnterItem`, `ComputeTotal` and `PrintReceipt` all read and write those arrays. Errors are reported by return codes such as `-1`.

Object-oriented implementation builds the program from classes whose objects keep their own data private and cooperate by sending messages. The same POS has a `Register` that asks a `ProductCatalog` for a `ProductDescription` and tells a `Sale` to make a `SalesLineItem`. Each class corresponds to a class in the design.

Consider the change "open a second counter". In the structured version the sale *is* the global arrays, so there is room for only one; the programmer must duplicate the arrays or add a counter parameter to every function. In the OO version the program simply creates a second `Register`, which creates its own `Sale`; no class changes.

| Criterion | Structured | Object-oriented |
|---|---|---|
| Unit of code | Function | Class |
| Data | Shared, global | Private to its object |
| Error reporting | Return codes | Exceptions |
| Effect of change | Spread across functions | Local to a few classes |

Structured implementation remains a good choice for small, stable programs; OO implementation is better for large, long-lived systems such as a POS whose requirements keep changing.

**Q8.** Marking points:

- Class box to class; attributes to fields or properties with mapped types. (1)
- Visibility symbols to access modifiers. (1)
- Navigable associations to reference attributes, named by role; multiplicity rules (`1`, `0..1`, `*`). (1.5)
- Operations to method signatures, `create` to constructor. (1)
- Correct `SalesLineItem` example. (0.5)

Model answer: Each element of a design class diagram has a direct translation into C#. A class box becomes a `public class` with the same name. Each attribute becomes a field, or a property when it is public, with its UML type mapped to a C# type: `Integer` to `int`, `Money` to `decimal` (exact for money), `Boolean` to `bool`. The visibility marks become access modifiers: `+` public, `-` private, `#` protected, `~` internal.

Associations are not written in the class box, but they matter. Each navigable association becomes a reference attribute in the class at the tail of the arrow, named after the role name at the head. Multiplicity decides its type: `1` becomes a plain reference set in the constructor, `0..1` a nullable reference, and `*` or `1..*` a collection such as `List<T>`, or `Dictionary<K, T>` for a qualified association. Each operation becomes a method with the same parameters and return type, with the C# naming convention (`GetSubtotal` becomes `GetSubtotal`), and a `create` message becomes a constructor.

For `SalesLineItem` the DCD shows `-quantity : Integer`, `+GetSubtotal() : Money` and an association with multiplicity 1 to `ProductDescription` with role name `description`:

```csharp
public class SalesLineItem
{
    private readonly int quantity;                      // attribute
    private readonly ProductDescription description;    // reference attribute from the association

    public SalesLineItem(ProductDescription description, int quantity)
    {
        this.description = description;
        this.quantity = quantity;
    }

    public decimal GetSubtotal() => description.Price * quantity;
}
```

The class box gives only the signatures; the body of `GetSubtotal` comes from the interaction diagram for `GetTotal`.

**Q9.** Marking points:

- Reverse engineering recovers structure from code, but the result is a picture of the code, not of the design. (1)
- At least four kinds of lost information, each with an example. (3)
- How the gaps are filled (domain knowledge, documents, people). (1)

Model answer: Reverse engineering reads code and produces diagrams. A tool can reliably recover classes, fields, methods, inheritance and which classes refer to which. But a class diagram contains design information that is not present in code, so some of it is lost.

First, multiplicity lower bounds: a `List<SalesLineItem>` field gives `*`, because a list may be empty, even if the design said `1..*`. Second, optionality: whether a single reference is `0..1` or `1` is often not visible, because nullable and non-nullable references are the same type at run time. Third, ownership: a filled diamond (composition, a sale owns its lines) becomes a plain association, since code does not say who owns whom. Fourth, the difference between an association and an attribute is blurred: a reference held in a property, such as `Store.Register`, may be shown as an attribute, so `Store` appears to have no associations. Fifth, design vocabulary such as `Money` and `ItemID` is replaced by implementation types (`Decimal`, `Int32`). Finally, design intent, such as the GRASP reasons for giving `GetTotal` to `Sale`, is not in the code at all.

So a recovered diagram is a starting point. A designer who knows the domain adds multiplicities and ownership back, removes helper classes that clutter the picture, and records the reasons for decisions from documents or by asking the original team.

**Q10.** Marking points:

- Definition of propagation and the call stack. (1.5)
- Correct C# example with a throw in an inner method and a catch in an outer one. (1.5)
- Explanation that methods in between end at once and their `finally` blocks run. (1)
- Unhandled case: runtime message, stack trace, program ends. (1)

Model answer: When a method throws an exception and does not catch it, the method ends at once and the exception passes to the method that called it. This continues up the call stack, the chain of methods currently running, until a method with a matching `catch` block is found. Methods in between do not run the rest of their code, but their `finally` blocks run as the exception passes.

```csharp
// Answer Q10 — propagation through EnterItem
try
{
    new Register(new ProductCatalog()).EnterItem(9999);
    Console.WriteLine("added");
}
catch (ItemNotFoundException ex)
{
    Console.WriteLine(ex.Message);
}

public class ItemNotFoundException(int itemId) : Exception($"Item {itemId} is not in the catalog.");

public class ProductCatalog
{
    private readonly Dictionary<int, string> descriptions = new() { [1001] = "Instant noodles" };
    public string GetProductDescription(int itemId) =>
        descriptions.TryGetValue(itemId, out string? d) ? d : throw new ItemNotFoundException(itemId);
}

public class Register(ProductCatalog catalog)
{
    public void EnterItem(int itemId)
    {
        try { catalog.GetProductDescription(itemId); }
        finally { Console.WriteLine("EnterItem: finally runs"); }
    }
}
```

Output:

```text
EnterItem: finally runs
Item 9999 is not in the catalog.
```

Here `GetProductDescription` throws. `Register.EnterItem` has no `catch`, so it ends at once, but its `finally` block runs first. The exception reaches the top-level `try`, the `catch` prints the message, and "added" is never printed.

If no method catches the exception, it reaches the top of the call stack. The .NET runtime then prints "Unhandled exception." with the exception's type, message and stack trace, and ends the program with an error code. Any remaining work, such as the next items in a sale, is never done.

**Q11.** Marking points:

- Rule: each received message is a method; messages sent during its activation become statements in order; `create` becomes `new`; `loop` becomes `foreach`. (2)
- Correct `Register.EnterItem` from the `EnterItem` diagram, with visibility of the catalog and sale explained. (2)
- Correct `Sale.MakeLineItem`. (1)
- Correct `Register.MakePayment` and `Sale.MakePayment` from the `MakePayment` diagram. (2)
- Least-coupled implementation order with reasons. (2)
- Mention of testing each class as it is written. (1)

Model answer: The design class diagram gives each class its fields and method signatures, but not what the methods do. That comes from the interaction diagrams. The rule is simple: each message an object *receives* is a method of its class, and the messages it *sends* while that message is active are the statements of the method, in the same order. A `create` message becomes `new`, a `loop` frame becomes a `foreach` over a collection, and a value returned by a message becomes a local variable.

In the `EnterItem` diagram, `:Register` receives `EnterItem(itemID, quantity)`, sends `GetProductDescription(itemID)` to `:ProductCatalog` and then `MakeLineItem(desc, quantity)` to the current `:Sale`. `:Sale` sends `create(desc, quantity)` to a new `:SalesLineItem` and adds it to `lineItems`. `Register` can reach the catalog and the sale through its reference attributes `catalog` and `currentSale` (attribute visibility, Unit 4).

```csharp
public class Register
{
    private readonly ProductCatalog catalog;
    private Sale? currentSale;
    public Register(ProductCatalog catalog) => this.catalog = catalog;

    public void MakeNewSale() => currentSale = new Sale();

    public void EnterItem(int itemId, int quantity)
    {
        ProductDescription description = catalog.GetProductDescription(itemId);
        currentSale!.MakeLineItem(description, quantity);
    }

    public void MakePayment(decimal amount) => currentSale!.MakePayment(amount);
}

public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();
    private Payment? payment;

    public void MakeLineItem(ProductDescription description, int quantity) =>
        lineItems.Add(new SalesLineItem(description, quantity));

    public void MakePayment(decimal amount) => payment = new Payment(amount);
}
```

In the `MakePayment` diagram, `:Register` receives `MakePayment(amount)` and forwards it to `:Sale`; `:Sale` sends `create(amount)` to a new `:Payment` and keeps it in its `payment` attribute (multiplicity `0..1`, hence `Payment?`). The design decisions of Unit 4 are visible: `Register` is the controller and only delegates; `Sale` is the creator of line items and payments.

The classes should be implemented from least-coupled to most-coupled. `Payment` and `ProductDescription` use no other POS class, so they come first. `ProductCatalog` and `SalesLineItem` use only `ProductDescription`. `Sale` uses `SalesLineItem` and `Payment`. `Register` uses `ProductCatalog` and `Sale`. `Store`, which creates the catalog and the register, comes last. In this order every class compiles as soon as it is written, and it can be tested at once, preferably by writing its tests first (for example, "4 noodles at NPR 25 plus VAT total NPR 113.00") and then the code that makes them pass.

**Q12.** Marking points:

- Error versus exception; weaknesses of return codes. (1.5)
- `try`/`catch`/`finally` semantics and catch ordering, with an example. (2)
- Custom exception classes: hierarchy, naming, data, inner exception. (2)
- Layered design: translate at boundaries, catch where you can act, top-level handler; `throw;` versus `throw ex;`. (2.5)
- Exceptions in UML: class diagram, sequence diagram (`break`), activity diagram handler. (1.5)
- Evaluation: when not to use exceptions (expected input errors, Try pattern). (0.5)

Model answer: An error is any condition that stops an operation from doing its job, such as an unknown item ID or a payment server that does not reply. Structured programs report errors with return codes such as `-1`, which callers can forget to check, which mix with normal results, and which every function must pass up by hand. Object-oriented languages use exceptions instead: an exception is an object, thrown where the error is detected, that propagates up the call stack until code that can handle it catches it.

In C#, code that may fail goes in a `try` block. `catch` blocks follow, each for one exception type, ordered from specific to general; the first match runs. A `finally` block runs in every case and is used for clean-up. For example, when scanning an item, `int.Parse` may throw `FormatException` and a dictionary lookup may throw `KeyNotFoundException`, each with its own `catch`, and a `finally` block makes the scanner ready again.

Since exceptions are objects, we design them as classes. A POS defines a base class `PosException : Exception` and subclasses such as `ItemNotFoundException`, which carries the missing `ItemId`, and `PaymentUnavailableException`. Names end in `Exception`, messages are complete sentences, and a constructor accepting an inner exception lets one exception wrap its cause. Handlers can then catch exactly the problems they understand.

Where to catch is a design decision. In a layered POS, the technical services layer (for example a wallet gateway adapter) catches library exceptions such as `TimeoutException` and translates them into domain exceptions, keeping the original as the inner exception; this keeps the domain independent of the vendor's library. The domain layer (`Register`, `Sale`) throws domain exceptions when its rules are broken but usually does not catch, because it cannot fix a network fault. The UI layer catches what reaches it, tells the cashier what to do ("ask for cash or card"), and logs the details. A method that catches only to log must re-throw with `throw;`, which keeps the original stack trace, not `throw ex;`, which loses where the error happened. An empty `catch` must never be used, since it hides errors.

UML can record these decisions. In class diagrams, exception classes appear with the stereotype `«exception»` and a generalization hierarchy, and an operation's exceptions can be listed with it. In sequence diagrams, a `break` frame shows that the rest of an interaction is skipped when an exception occurs, with a dashed arrow labelled with the exception. Activity diagrams have an exception-handler notation: a lightning-bolt arrow from a protected action to its handler.

Finally, exceptions are not for everything. Expected problems, such as a mistyped quantity, are better handled by validation in the UI or the Try pattern (`int.TryParse`), which is clearer and cheaper. Used for truly exceptional conditions and caught where something useful can be done, exceptions make an OO system both safer and easier to maintain.

**Q13.** Marking points:

- (a) DCD with correct classes, attributes, navigable associations and multiplicities; `Refund` class definition consistent with it. (3)
- (b) `ProcessReturn` written from the interaction, with statements in message order and `create` as `new`. (3)
- (c) Two well-named exception classes in a hierarchy; correct throwing class and catching layer, with reasons. (3)
- Consistency with the existing POS classes and names. (1)

Model answer: **(a)** `ReturnsDesk` is the controller for the new use case; it knows a `SaleLog`, which finds old sales by receipt number. A `Refund` refers to exactly one original `Sale` and holds one or more returned `SalesLineItem` objects.

```mermaid
%% caption: Answer Q13 — DCD for Handle Returns
classDiagram
  class ReturnsDesk {
    +ProcessReturn(receiptNo, lines) Refund
  }
  class SaleLog {
    +FindSale(receiptNo) Sale
  }
  class Refund {
    +AddLine(line)
    +GetAmount() Money
  }
  ReturnsDesk --> "1" SaleLog : log
  Refund --> "1" Sale : originalSale
  Refund --> "1..*" SalesLineItem : returnedLines
  Sale *-- "1..*" SalesLineItem : lineItems
```

```csharp
public class Refund
{
    private readonly Sale originalSale;                               // multiplicity 1
    private readonly List<SalesLineItem> returnedLines = new();       // 1..*

    public Refund(Sale originalSale) => this.originalSale = originalSale;

    public void AddLine(SalesLineItem line) => returnedLines.Add(line);

    public decimal GetAmount()
    {
        decimal subtotal = returnedLines.Sum(line => line.GetSubtotal());
        return subtotal + Math.Round(subtotal * 0.13m, 2);            // price plus VAT
    }
}
```

**(b)** The desk receives `ProcessReturn`, sends `FindSale(receiptNo)` to the log, sends `create(sale)` to a new `Refund`, and then, in a loop, `AddLine` for each returned line:

```csharp
public class SaleLog
{
    private readonly Dictionary<int, Sale> sales = new();      // completed sales by receipt number
    public Sale FindSale(int receiptNo) => sales[receiptNo];
}

public class ReturnsDesk
{
    private readonly SaleLog log;
    public ReturnsDesk(SaleLog log) => this.log = log;

    public Refund ProcessReturn(int receiptNo, List<SalesLineItem> lines)
    {
        Sale sale = log.FindSale(receiptNo);      // message 1: FindSale
        var refund = new Refund(sale);            // message 2: create
        foreach (SalesLineItem line in lines)     // loop frame
            refund.AddLine(line);                 // message 3: AddLine
        return refund;
    }
}
```

**(c)** Two domain exceptions, both subclasses of `PosException`: `SaleNotFoundException` (carrying the receipt number) and `InvalidReturnException` (carrying the item ID and the quantities bought and returned). `SaleLog.FindSale` throws `SaleNotFoundException`, because it is the object that discovers the sale is missing; if the log reads a database, its technical errors are translated into a domain exception at that boundary. `Refund.AddLine` (or `ReturnsDesk`, which can compare with the original sale) throws `InvalidReturnException`, since the rule "cannot return more than was bought" is a domain rule. Neither is caught in the domain layer, which cannot fix them. The UI layer catches both, shows "Receipt not found, please check the number" or "Only 2 were bought", and lets the cashier correct the input. In the sequence diagram for `ProcessReturn`, each exception is shown with a `break` frame; in the class diagram, both classes are added under `PosException` with the stereotype `«exception»`. The Supervisor rule is also a business rule, so the domain enforces it, not the screen. The amount is known only after `ProcessReturn` has built the `Refund`, so `Refund` offers `NeedsApproval` (true when `GetAmount()` is above NPR 5,000) and an operation `Approve(supervisorId)`. `ReturnsDesk.CompleteRefund(refund)` refuses to pay out a refund that needs approval and has none, throwing `ApprovalRequiredException`. The UI only asks: when `NeedsApproval` is true (or the exception arrives), it shows "Supervisor approval needed", lets the Supervisor approve, and calls `CompleteRefund` again. Every screen, now or later, gets the rule for free.

## Further reading
- Craig Larman, *Applying UML and Patterns: An Introduction to Object-Oriented Analysis and Design and Iterative Development*, 3rd edition. Mapping designs to code for the NextGen POS (class definitions from DCDs, methods from interaction diagrams, order of implementation, test-first development), and exceptions and error handling in design.
- Grady Booch, Robert A. Maksimchuk, Michael W. Engle et al., *Object-Oriented Analysis and Design with Applications*, 3rd edition. The move from design to implementation within an iterative process, and the object model behind it.
- Grady Booch, James Rumbaugh, Ivar Jacobson, *The Unified Modeling Language User Guide*. Forward and reverse engineering of class and interaction diagrams, and modeling signals and exceptions.
- Perdita Stevens, Rob Pooley, *Using UML: Software Engineering with Objects and Components*, 2nd edition. Implementing designs, round-trip engineering and the role of tools.
