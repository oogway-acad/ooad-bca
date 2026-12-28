# Unit 2: Unified Modeling Language (UML)

## Learning objectives
By the end of this unit you will be able to:

1. Describe what UML is, what it is not, and how it grew out of the Booch, OMT and OOSE methods into the UML 2 standard. *(Remember)*
2. Explain the building blocks of UML (things, relationships, diagrams) and its common mechanisms such as stereotypes, notes and constraints. *(Understand)*
3. Draw classes, objects, multiplicities and the six class relationships in correct UML notation, and write the matching C# code. *(Apply)*
4. Classify the UML 2 diagrams into structure and behavior diagrams, and choose the right diagram for a given modeling question. *(Analyze)*
5. Use include, extend and generalization in use case diagrams, and generalization and specialization in class diagrams, for a real system. *(Apply)*
6. Explain iterative and incremental development and the four phases of the Unified Process with their milestones. *(Understand)*
7. Plan the iterations of a small project and justify which use cases go first. *(Evaluate)*

## Before you start
- The ten basic concepts of OOAD: object, class, abstraction, encapsulation, hierarchy, polymorphism and the rest (Unit 1).
- The "is-a" and "part-of" hierarchies of the Sagarmatha Mart POS, and Figures 1.6 and 1.7 (Unit 1).
- Life cycle models such as waterfall, incremental and spiral (Software Engineering, this semester).
- Inheritance and interfaces in Java or C++ (your earlier OOP courses).

::: check
1. In Unit 1, `CashPayment`, `CardPayment` and `WalletPayment` formed one kind of hierarchy, and `Sale` with its `SalesLineItem`s formed another. Name the two kinds.
2. What are the main outputs of OOA and of OOD? Name two for each.
3. In the waterfall model, when does the customer first see working software?
:::

## The big picture
Five students build the Sagarmatha Mart POS as their major project. On day one each draws "the design" on paper. Ramesh draws classes as clouds; Sita draws boxes; Bikash draws arrows that mean "calls" while Anita's arrows mean "inherits". After a week nobody can read anyone else's drawing, and two of them have coded `Payment` in two different ways.

Engineers in other fields solved this long ago. An electrician in Pokhara can read a wiring plan drawn in Biratnagar, because the symbols are standard. Software needed the same thing: a standard set of symbols for classes, objects, messages and states, so that a design drawn by one person can be read, checked and coded by another. That standard is the **Unified Modeling Language (UML)**. This unit teaches its history, its building blocks and diagrams, the special relationships of use cases and classes, and the **Unified Process**, the iterative way of working in which you will use UML for the rest of this course.

Figure 2.1 shows how the five topics fit together.

```mermaid
%% caption: Figure 2.1 — Concept map of Unit 2
mindmap
  root((UML))
    2.1 What and why
      A modeling language
      Booch, OMT, OOSE
      UML 1.1 to UML 2
    2.2 Building blocks
      Things
      Relationships
      Diagrams
      Common mechanisms
    2.3 Diagrams
      Structure diagrams
      Behavior diagrams
    2.4 Special relationships
      Include and extend
      Generalization
      Specialization
    2.5 Life cycle
      Iterative and incremental
      UP phases
```

## 2.1 Introduction to UML and UML history
Look at Figure 1.6 in Unit 1. You read the hollow triangle as "is a kind of" and the filled diamond as "is made of", even though nobody had taught you UML yet. Why do those exact symbols mean those exact things, all over the world? Who decided, and why do we need a *standard* at all?

::: definition
The **Unified Modeling Language (UML)** is a standard graphical language for **visualizing, specifying, constructing and documenting** the artifacts of a software-intensive system. It is maintained by the **Object Management Group (OMG)**, an international standards body.

A **model** is a simplified description of a system, made for a purpose. An **artifact** is any piece of information a project produces: a requirement, a diagram, source code, a test plan.
:::

In plain words: UML is a set of standard pictures, with exact meanings, for drawing software.

### The four jobs of UML
The definition names four jobs. Each one is a reason to draw a diagram.

| Job | What it means | Sagarmatha Mart example |
|---|---|---|
| Visualizing | Making the structure of a system visible, so people can talk about it | A class diagram on the whiteboard shows the team that `Sale` holds `SalesLineItem`s |
| Specifying | Stating decisions exactly, without ambiguity | The diagram says a sale has `1..*` line items, not "some" |
| Constructing | Connecting models to code; tools can generate code from diagrams (forward engineering) and diagrams from code (reverse engineering) | A tool turns the `Payment` hierarchy into C# class skeletons (Unit 5) |
| Documenting | Recording requirements, architecture and design for later readers | A new programmer joining next year reads the diagrams before the code |

### What UML is not
Three facts about UML surprise students.

1. **UML is a language, not a method.** A *method* (or *process*) tells you what to do, in what order, and who does it. UML only gives you the symbols and their meaning. The Unified Process in topic 2.5 is a process that *uses* UML; you could also use UML inside Scrum or even waterfall.
2. **UML is not a programming language.** You do not "run" a class diagram. Tools can generate code skeletons from it, but the design decisions are yours.
3. **UML does not tell you what a good design is.** You can draw a terrible design in perfect UML. Units 3 and 4 teach how to *think*; UML records the thinking.

Craig Larman describes three ways to use UML: as a **sketch** (quick, partial, at a whiteboard; the most common), as a **blueprint** (detailed diagrams for programmers), and as a **programming language** (a complete model from which a tool generates the program; still rare). This course uses sketches and blueprints.

### History: from the "method wars" to one language
UML did not appear from nowhere. It was made by merging the best ideas of earlier object-oriented methods.

**The method wars (about 1989–1994).** As OO programming spread (Smalltalk, C++), many authors published their own OO methods, each with its own notation. The *User Guide* reports that their number grew from fewer than 10 to more than 50 in this period [verify]. A class was a cloud in one book and a box in another, and teams argued about notation instead of design. Three methods became the most popular:

- The **Booch method**, by **Grady Booch** of Rational Software Corporation, described in his book *Object-Oriented Design with Applications* (1991). It was strong in *design and construction*. Classes were drawn as dashed "clouds".
- **OMT (Object Modeling Technique)**, by **James Rumbaugh** and colleagues at General Electric, described in *Object-Oriented Modeling and Design* (1991). It was strong in *analysis* and in data-heavy systems. Classes were boxes.
- **OOSE (Object-Oriented Software Engineering)**, by **Ivar Jacobson** of Objectory AB in Sweden (book, 1992). Its great idea was the **use case**: describe the system by the stories of how its users use it. It was strong in *requirements* and business modeling.

Other methods of the time included Coad–Yourdon, Shlaer–Mellor and Fusion; ideas from several of them also reached UML.

**Unification (1994–1997).**

- In **1994**, Rumbaugh left General Electric and joined Booch at Rational to merge their methods.
- In **October 1995** they released a draft **Unified Method 0.8** [verify]. That year Rational bought Objectory, and **Jacobson** joined, bringing use cases.
- The **"three amigos"** chose to unify only the *language*, not a full method, and renamed it the **Unified Modeling Language**: versions 0.9 and 0.91 appeared in 1996 [verify].
- A consortium of "UML Partners" (IBM, HP, Microsoft, Oracle and others, with Rational) offered UML 1.0 to the OMG in January 1997 [verify].
- In **November 1997** the OMG adopted **UML 1.1** as a standard. From then on, UML belonged to the OMG, not to one company.

**Growth (1998–today).**

- Minor revisions, UML 1.2 to 1.5, followed between 1998 and 2003 [verify]. UML 1.4.2 was also published as the international standard ISO/IEC 19501 in 2005 [verify].
- **UML 2.0**, a major revision, was adopted in 2003 and formally released in 2005 [verify]. It made the language more exact, renamed the *collaboration* diagram the *communication* diagram, added *composite structure*, *interaction overview* and *timing* diagrams, and made the *package* diagram an official diagram type: 13 types [verify]. A 14th, the *profile* diagram, came in UML 2.2 [verify].
- **UML 2.5** (2015) rewrote and simplified the specification. **UML 2.5.1** (2017) is the latest version as of 2026 [verify].

```mermaid
%% caption: Figure 2.2 — A short history of UML
timeline
  1989-1994 : Method wars
            : Booch, OMT, OOSE and many more
  1994 : Rumbaugh joins Booch at Rational
  1995 : Unified Method 0.8
       : Jacobson joins with use cases
  1996 : UML 0.9 and 0.91
  1997 : UML 1.1 adopted by OMG
  1998-2003 : UML 1.2 to 1.5
  2005 : UML 2.0 released
  2015-2017 : UML 2.5 and 2.5.1
```

| Criterion | Booch method | OMT | OOSE |
|---|---|---|---|
| Author | Grady Booch | James Rumbaugh et al. | Ivar Jacobson |
| Main strength | Design and construction | Analysis, data-intensive systems | Requirements, use cases |
| Gave UML | Much of the design and implementation notation; packages and components ideas | Class diagram notation (boxes, associations) | Use cases and use case diagrams |

### Why a unified language helped
One notation lets students, companies and tools (StarUML, Visual Paradigm, draw.io and many more) read the same symbols. The three methods together cover the whole life cycle, from use cases to design. And because the OMG, not one company, owns the standard, anyone can use and implement it.

::: misconception
**"UML is a method for developing software."** The name has "Unified" in it, like the Unified Process, so the two are easy to mix up. UML is only a *language*: symbols and their meaning. The Unified Process is a *process* that uses the language.

**"UML means drawing every diagram in full detail before coding."** That is one style (blueprint), not a rule of UML. Most teams sketch only the diagrams that help them decide something.
:::

::: keyidea
UML is the standard *language* of OO modeling, made in 1994–1997 by merging the Booch, OMT and OOSE methods and owned since UML 1.1 (1997) by the OMG; it says how to draw a design, not how to find a good one.
:::

::: check
1. A friend says, "We are using UML, so we don't need a development process." Explain what is wrong with this statement.
2. Which of the three methods merged into UML gave it the use case, and why was that idea important?
3. Explain why a standard owned by the OMG was better for the software industry than three competing notations owned by their authors.
:::

## 2.2 Notation and basic building blocks of UML
You already know English grammar: words (nouns, verbs), rules for joining them, and sentences built from both. If you know the words but not the rules, "sale the line contains item" is nonsense. UML works the same way. Which "words" does UML have, and what rules join them into a diagram that means one thing only?

::: definition
The **building blocks of UML** are of three kinds:

- **Things**: the basic elements of a model (for example a class, a use case, a package).
- **Relationships**: the ways things are connected (for example generalization, association).
- **Diagrams**: graphical views that show a chosen set of things and relationships.

**Notation** is the set of graphical symbols used to draw these building blocks.
:::

Plainly: things are the *nouns* of UML, relationships are the *verbs* that join them, and diagrams are the *sentences and paragraphs*. Figure 2.3 shows the full family, using the grouping in the *User Guide*.

```mermaid
%% caption: Figure 2.3 — The building blocks of UML
flowchart TB
  B[UML building blocks] --> T[Things]
  B --> R[Relationships]
  B --> D[Diagrams]
  T --> T1[Structural]
  T --> T2[Behavioral]
  T --> T3[Grouping]
  T --> T4[Annotational]
  T1 --> T1a[Class, interface, collaboration, use case,<br/>active class, component, artifact, node]
  T2 --> T2a[Interaction, state machine,<br/>activity]
  T3 --> T3a[Package]
  T4 --> T4a[Note]
  R --> R1[Dependency, association,<br/>generalization, realization]
  D --> D1[Structure and<br/>behavior diagrams]
```

### Things
**Structural things** are the nouns of a model: mostly static parts.

| Thing | Meaning | Symbol | Drawn as | POS example |
|--------------|------------------------|--------------------------|------------------|------------------|
| Class | A description of a set of objects with the same attributes, operations and relationships | ![Class](notation/cls_class.png){width=1.55in} | Rectangle with compartments | `Sale` |
| Interface | A named set of operations a class promises to provide | ![Interface](notation/u2_interface.png){width=1.55in} | Rectangle marked «interface», or a small circle ("lollipop") | `ITaxCalculator` |
| Use case | A set of actions the system performs that gives a useful result to an actor | ![Use case](notation/uc_usecase.png){width=1.55in} | Oval (ellipse) | Process Sale |
| Collaboration | A group of elements working together to provide some behavior | ![Collaboration](notation/u2_collab.png){width=1.55in} | Dashed oval | The objects that carry out Process Sale |
| Active class | A class whose objects run their own thread of control | ![Active class](notation/u2_activeclass.png){width=1.55in} | Class box with double side lines | A `ReceiptPrinter` job queue |
| Component | A replaceable, modular part of a system with interfaces | ![Component](notation/cmp_component.png){width=1.55in} | Rectangle with a component icon | `Payments.dll` |
| Artifact | A physical file used or produced by the system | ![Artifact](notation/dep_artifact.png){width=1.55in} | Rectangle with «artifact» and a page icon | `pos-setup.exe` |
| Node | A physical computer or device at run time | ![Node](notation/dep_node.png){width=1.55in} | 3-D box (cube) | The counter PC, the database server |

**Behavioral things** are the verbs: the dynamic parts, over time.

- An **interaction**: messages exchanged among objects for a purpose (arrows, as in Figure 1.7).
- A **state machine**: the states an object passes through and the events that move it (rounded rectangles).
- An **activity**: a flow of steps, or actions (rounded rectangles joined by arrows).

**Grouping things** organize a model. The only one is the **package**: a folder-like box (a rectangle with a tab) that holds other elements. The Sales, Catalog and Payments modules of Figure 1.5 would be three packages.

**Annotational things** explain. The only one is the **note**: a rectangle with a folded corner, joined by a dashed line to the element it explains.

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Interaction | ![Interaction](notation/sq_sync.png){width=1.55in} | State machine | ![State machine](notation/st_transition.png){width=1.55in} |
| Activity | ![Activity](notation/act_flow.png){width=1.55in} | Package | ![Package](notation/pkg_package.png){width=1.55in} |
| Note | ![Note](notation/cls_note.png){width=1.55in} |   |   |

### Relationships
::: definition
UML has four basic kinds of relationship between things:

- **Dependency**: a "uses" relationship. A change in one thing (the supplier) may affect the other (the client), but not necessarily the reverse.
- **Association**: a structural link. Objects of one class are connected to objects of another and can reach them. **Aggregation** and **composition** are special associations for whole–part links.
- **Generalization**: an "is-a-kind-of" relationship between a general element (parent) and a more specific one (child). The child inherits the parent's features.
- **Realization**: a "promises and keeps" relationship. One element (such as an interface) specifies a contract, and another (such as a class) carries it out.
:::

Counting aggregation and composition separately, you meet **six** relationships in class diagrams. Learn them as a set; the symbol at each end of the line carries the meaning.

| Relationship | Meaning | Symbol | Notation | POS example | Usual C# form |
|-----------------|--------------|--------------------|-----------------|-----------------|---------------|
| Association | "is connected to", "knows" | ![Association](notation/cls_assoc.png){width=1.2in} | Solid line, optional open arrow for direction | `Register` — `ProductCatalog` | A field holding a reference |
| Aggregation | Whole with *shared* parts; part can exist alone | ![Aggregation](notation/cls_agg.png){width=1.2in} | Solid line, **hollow** diamond at the whole | `Promotion` ◇— `ProductDescription` | A list of objects made elsewhere |
| Composition | Whole that *owns* its parts; parts die with it | ![Composition](notation/cls_comp.png){width=1.2in} | Solid line, **filled** diamond at the whole | `Sale` ◆— `SalesLineItem` | A private list the whole creates itself |
| Generalization | "is a kind of" | ![Generalization](notation/cls_gen.png){width=1.2in} | Solid line, **hollow triangle** at the parent | `CashPayment` → `Payment` | `class CashPayment : Payment` |
| Realization | "implements" | ![Realization](notation/cls_real.png){width=1.2in} | **Dashed** line, hollow triangle at the interface | `VatCalculator` ⇢ `ITaxCalculator` | `class VatCalculator : ITaxCalculator` |
| Dependency | "uses for a moment" | ![Dependency](notation/cls_dep.png){width=1.2in} | **Dashed** line, open arrow at the supplier | `Sale` ⇢ `ITaxCalculator` | A parameter or local variable |

A **Promotion** here is a new class: a group of products on special offer, such as a "Dashain offer". Biscuits exist whether or not they are in the offer, and the same biscuits may be in two offers at once. That is why the diamond is hollow: the parts are *shared*, not owned.

### Class notation in detail
A class is a rectangle with three compartments: **name**, **attributes**, **operations**. Only the name is required; you hide compartments you do not need.

- **Visibility** before each member: `+` public, `-` private, `#` protected, `~` package (internal).
- **Attribute** syntax: `visibility name : Type [multiplicity] = default`, for example `- isComplete : Boolean = false`.
- **Operation** syntax: `visibility name(parameter : Type) : ReturnType`, for example `+ MakeLineItem(desc : ProductDescription, quantity : Integer)`.
- A **static** (class-level) member is underlined. An **abstract** class or operation is written in *italics*, or marked `{abstract}`.
- An **object** is drawn as a rectangle with its name **underlined**, in the form `objectName : ClassName`, for example <u>sale1043 : Sale</u>, with attribute *values* instead of types.

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Visibility | ![Visibility](notation/cls_visibility.png){width=1.55in} | Attribute | ![Attribute](notation/cls_attribute.png){width=1.55in} |
| Operation | ![Operation](notation/cls_operation.png){width=1.55in} | Static member | ![Static member](notation/cls_static.png){width=1.55in} |
| Abstract class | ![Abstract class](notation/cls_abstract.png){width=1.55in} | Object | ![Object](notation/obj_object.png){width=1.55in} |

**Multiplicity** says how many objects can be at one end of an association:

| Multiplicity | Meaning | Example |
|---|---|---|
| `1` | exactly one | each line item belongs to exactly 1 sale |
| `0..1` | zero or one | a sale has 0 or 1 payment (none until paid) |
| `*` or `0..*` | zero or more | a promotion groups any number of products |
| `1..*` | one or more | a completed sale has at least 1 line item |

Figure 2.4 puts this notation together for three POS classes.

```mermaid
%% caption: Figure 2.4 — Class notation: compartments, visibility, multiplicity
classDiagram
  direction LR
  class Sale {
    -dateTime : DateTime
    -isComplete : Boolean = false
    +MakeLineItem(desc, quantity) void
    +GetTotal() Money
  }
  class SalesLineItem {
    -quantity : Integer
    +GetSubtotal() Money
  }
  class ProductDescription {
    -itemID : Integer
    -description : String
    -price : Money
  }
  Sale "1" *-- "1..*" SalesLineItem : contains
  SalesLineItem "*" --> "1" ProductDescription : described by
```

Read Figure 2.4 aloud: "One `Sale` contains one or more `SalesLineItem`s, and owns them. Each `SalesLineItem` is described by exactly one `ProductDescription`; a description may describe many line items." The open arrowhead on the second line shows **navigability**: a line item can reach its description, but the description does not keep a list of line items. (Mermaid writes the return type after the brackets; standard UML writes `+GetTotal() : Money`. These notes write operations in C# PascalCase, as in the code; Larman's book writes them in camelCase, `makeNewSale()`.)

### Rules and common mechanisms
UML also has **rules**; a model that obeys them is *well-formed*. The *User Guide* groups them as rules for **names**, **scope** (where a name has meaning), **visibility** (who can see a name), **integrity** (how things may relate) and **execution** (what running a dynamic model means).

UML also has four **common mechanisms** that work the same way on every diagram:

1. **Specifications**: behind every symbol is a full description; the box is only a view of it, so `Sale` can show all its attributes on one diagram and only its name on another.
2. **Adornments**: extra marks on a symbol that add detail, such as visibility signs, multiplicities, role names and navigability arrows.
3. **Common divisions**: two splits used everywhere. *Class and object*: `Sale` and <u>sale1043 : Sale</u>. *Interface and implementation*: `ITaxCalculator` and `VatCalculator` (Unit 1).
4. **Extensibility mechanisms**: three ways to extend UML without changing the standard.

::: definition
- A **stereotype** creates a new kind of element from an existing one. It is written in guillemets, «like this», above the name: «interface», «include», «entity», «controller».
- A **tagged value** adds a new property to an element, written in braces: `{version = 2.1}`, `{author = Sita}`.
- A **constraint** adds a rule that must hold, written in braces as text: `{total = sum of line subtotals}`, `{ordered}`, `{quantity >= 1}`.
:::

In UML 2, tagged values are defined as properties of a stereotype, for example «versioned» `{version = 2.1}`.

A note with a constraint might say: `{a Sale cannot change after isComplete = true}`. This is the invariant you met in Program 1.3, now written in UML.

### From notation to code
Figure 2.5 shows all six class relationships in one small POS model, and Program 2.1 writes the same model in C#. Compare each line of the figure with its comment in the code.

```mermaid
%% caption: Figure 2.5 — The six class relationships in the POS
classDiagram
  direction LR
  class ITaxCalculator {
    <<interface>>
    +TaxFor(amount) Money
  }
  class Payment {
    <<abstract>>
    +amount : Money
  }
  Register "1" --> "1" ProductCatalog : looks up in
  Register "1" --> "0..1" Sale : current sale
  ProductCatalog "1" --> "*" ProductDescription : contains
  Promotion "*" o-- "*" ProductDescription : groups
  Sale "1" *-- "1..*" SalesLineItem : contains
  SalesLineItem "*" --> "1" ProductDescription
  VatCalculator ..|> ITaxCalculator
  Sale ..> ITaxCalculator : uses
  CashPayment --|> Payment
```

```csharp
// Program 2.1 — The class relationships of Figure 2.5, written in C#
var catalog = new ProductCatalog();
catalog.Add(new ProductDescription(1001, "Instant noodles", 25m));
catalog.Add(new ProductDescription(1003, "Biscuits", 45m));

var dashain = new Promotion("Dashain offer");
dashain.Add(catalog.GetProductDescription(1003));            // the offer groups a product it does not own

var register = new Register(catalog);
register.MakeNewSale();
register.EnterItem(1001, 4);
register.EnterItem(1003, 2);
Sale sale = register.CurrentSale;

decimal total = sale.GetTotal(new VatCalculator());
var cash = new CashPayment(500m);
Console.WriteLine($"{sale.LineCount} line items, total NPR {total:F2}");
Console.WriteLine($"Cash NPR {cash.Amount:F2}, change NPR {cash.ChangeFor(total):F2}");
Console.WriteLine($"{dashain.Name}: {dashain.Count} product(s)");

public class ProductCatalog                                // association: catalog -> descriptions
{
    private readonly Dictionary<int, ProductDescription> descriptions = new();
    public void Add(ProductDescription d) => descriptions[d.ItemID] = d;
    public ProductDescription GetProductDescription(int itemID) => descriptions[itemID];
}

public class Promotion                                     // aggregation: a whole of shared parts
{
    private readonly List<ProductDescription> products = new();   // made elsewhere, not owned
    public string Name { get; }
    public Promotion(string name) => Name = name;
    public void Add(ProductDescription product) => products.Add(product);
    public int Count => products.Count;
}

public class Register                                      // association: Register -> catalog, Sale
{
    private readonly ProductCatalog catalog;
    private Sale? currentSale;
    public Register(ProductCatalog catalog) => this.catalog = catalog;

    public Sale CurrentSale => currentSale ?? throw new InvalidOperationException("no sale in progress.");
    public void MakeNewSale() => currentSale = new Sale();
    public void EnterItem(int itemID, int quantity) =>
        CurrentSale.MakeLineItem(catalog.GetProductDescription(itemID), quantity);
}

public class Sale
{
    private readonly List<SalesLineItem> lineItems = new();  // composition: Sale creates and owns its lines
    public void MakeLineItem(ProductDescription product, int quantity) =>
        lineItems.Add(new SalesLineItem(product, quantity));
    public int LineCount => lineItems.Count;
    public decimal GetSubtotal() => lineItems.Sum(item => item.GetSubtotal());
    public decimal GetTotal(ITaxCalculator tax) =>          // dependency: tax is only a parameter
        GetSubtotal() + tax.TaxFor(GetSubtotal());
}

public interface ITaxCalculator { decimal TaxFor(decimal amount); }

public class VatCalculator : ITaxCalculator                // realization
{
    public decimal TaxFor(decimal amount) => Math.Round(amount * 0.13m, 2);
}

public abstract class Payment                              // generalization: the general class ...
{
    public decimal Amount { get; }
    protected Payment(decimal amount) => Amount = amount;
}

public class CashPayment : Payment                         // ... and a special kind of it
{
    public CashPayment(decimal tendered) : base(tendered) { }
    public decimal ChangeFor(decimal total) => Amount - total;
}

// ProductDescription and SalesLineItem: paste them here from Program 1.1
```

Output:

```text
2 line items, total NPR 214.70
Cash NPR 500.00, change NPR 285.30
Dashain offer: 1 product(s)
```

The sale has 4 noodles (4 × 25 = NPR 100) and 2 biscuits (2 × 45 = NPR 90), so the subtotal is NPR 190. VAT is 13% of 190 = NPR 24.70, and the total is NPR 214.70. From NPR 500 the change is NPR 285.30.

The code shows the difference between aggregation and composition. `Promotion.Add` receives a `ProductDescription` made elsewhere, which still lives in the catalog: shared. `Sale.MakeLineItem` creates each `SalesLineItem` itself and never hands it out: owned. And `Sale` keeps no `ITaxCalculator` field; it uses one only during a method call: a dependency, not an association.

::: {.example title="Turning requirement sentences into UML relationships"}
The Sagarmatha Mart owner writes: *"A store has several registers. Each register records sales. A receipt printer prints a sale it is given. Card and wallet payments are payments."* Draw the relationships.

1. **Find the classes (nouns):** Store, Register, Sale, ReceiptPrinter, Payment, CardPayment, WalletPayment.
2. **"A store has several registers."** Whole–part. Can a register exist without the store? In this shop a register is installed in one store and is scrapped with it, so use **composition**: `Store "1" *-- "1..*" Register`. (If registers were moved between branches, aggregation would fit better. The words alone do not decide; the domain rule does.)
3. **"Each register records sales."** A lasting link, but a sale is not *part of* a register. Use plain **association** with a name and multiplicities: `Register "1" -- "*" Sale : records`.
4. **"A receipt printer prints a sale it is given."** The printer does not keep the sale; it receives it as a parameter of `Print(sale)`. That is a **dependency**: dashed arrow from `ReceiptPrinter` to `Sale`.
5. **"Card and wallet payments are payments."** "Is a kind of" gives **generalization**: hollow triangles from `CardPayment` and `WalletPayment` pointing to `Payment`.
6. **Say each aloud to check:** "a register *is part of* a store" (true), "a sale *is part of* a register" (false, so no diamond), "a card payment *is a* payment" (true).
:::

::: {.try title="Read the notation"}
Here is part of a class diagram: `Customer "1" -- "0..*" LoyaltyCard`, `LoyaltyCard "1" *-- "1..*" PointsEntry`, `GoldCard --|> LoyaltyCard`, `LoyaltyCard ..> Sale : EarnPointsFrom`.

1. First line (done): a customer may hold zero or more loyalty cards; each card belongs to exactly one customer. Plain association.
2. Your turn: say the second line in words. What happens to the points entries if a card is cancelled and deleted?
3. Your turn: what are the third and fourth lines, and how would each look in C#?
:::

::: {.interactive file="uml-relationship-drill.html"}
Before you answer item 2 (the Dashain offer), decide: hollow or filled diamond, and at which end of the line? Then work through all twelve items. For every one you miss, read the explanation and say the "is part of" or "is a kind of" sentence aloud.
:::

::: misconception
**"The generalization arrow points from parent to child, because the parent gives its features to the child."** Tempting, since inheritance "flows down". But in UML the hollow triangle always sits at the **parent**: the child points to what it is a kind of. `CashPayment --|> Payment`.

**"Aggregation and composition are the same; use whichever."** They differ in ownership. Composition: the whole creates and owns the parts, and a part belongs to one whole at a time (a line item belongs to one sale). Aggregation: parts are shared and live on their own (a product in an offer). When unsure, a plain association is safer than a wrong diamond.
:::

::: keyidea
UML is built from things (nouns), relationships (verbs) and diagrams (sentences); in class diagrams, six relationships carry the meaning, and the symbol at the end of the line (open arrow, hollow or filled diamond, hollow triangle, dashed or solid) tells you which.
:::

::: check
1. Explain why the line from `Promotion` to `ProductDescription` has a hollow diamond but the line from `Sale` to `SalesLineItem` has a filled one.
2. A class `ReportGenerator` has a method `Print(Sale s)` and no fields. Which relationship joins it to `Sale`, and how is it drawn?
3. Name the three extensibility mechanisms of UML and give one POS example of each.
:::

## 2.3 UML diagrams
An architect designing a house in Bhaktapur does not draw one picture. There is a floor plan, an elevation, an electrical plan and a plumbing plan. Each shows the same house from one angle, for one reader. Software is the same: no single picture can show what the POS *is made of*, what it *does*, and *in what order*. Which UML diagram should you draw for which question?

::: definition
A **diagram** is a graphical presentation of a set of model elements, usually drawn as nodes (things) joined by paths (relationships). Each diagram is a **view** (projection) of the model, chosen for one purpose.

**Structure diagrams** show the static parts of a system: what exists and how it is connected. **Behavior diagrams** show the dynamic parts: what happens over time.
:::

The **model** is the full description of the system; a **diagram** shows part of it. `Sale` exists once in the model but may appear on ten diagrams; removing it from one diagram does not delete it from the model.

### The fourteen diagrams of UML 2
UML 2.5 defines 14 diagram types: seven structure diagrams and seven behavior diagrams. Four of the behavior diagrams are **interaction diagrams**, which focus on messages between objects. Figure 2.6 shows the family tree.

```mermaid
%% caption: Figure 2.6 — The fourteen diagram types of UML 2.5
flowchart TB
  D[UML diagram] --> S[Structure diagrams]
  D --> B[Behavior diagrams]
  S --> S1[Class]
  S --> S2[Object]
  S --> S3[Package]
  S --> S4[Component]
  S --> S5[Composite structure]
  S --> S6[Deployment]
  S --> S7[Profile]
  B --> B1[Use case]
  B --> B2[Activity]
  B --> B3[State machine]
  B --> I[Interaction diagrams]
  I --> I1[Sequence]
  I --> I2[Communication]
  I --> I3[Interaction overview]
  I --> I4[Timing]
```

| Diagram | Question it answers | POS example | Taught in |
|---|---|---|---|
| Class | Which classes, attributes, operations, relationships? | `Sale`, `SalesLineItem`, `ProductDescription` (Figure 2.4) | Units 3, 4, 5 |
| Object | Which objects and values at one moment? | Sale 1043 with its two line items (Figure 2.8) | This unit |
| Package | How is the model grouped? | Sales, Catalog, Payments, Inventory | Unit 4 |
| Component | Which software parts, joined by which interfaces? | `Payments.dll` offers `IPaymentGateway` | Unit 4 |
| Composite structure | What is inside one class at run time? | The parts inside a `Register` | (advanced) |
| Deployment | Which software runs on which hardware? | POS app on counter PCs, database on a server | Unit 4 |
| Profile | Which stereotypes extend UML? | A «posDevice» stereotype | (advanced) |
| Use case | Who uses the system, for what? | Cashier → Process Sale (Figure 2.7) | Units 2, 3 |
| Activity | What is the flow of steps? | Steps of Process Sale (Figure 2.10) | Unit 3 |
| State machine | Which states does one object pass through? | A `Sale`: entering items, awaiting payment, paid (Figure 2.9) | Unit 4 |
| Sequence | Who sends which message, in what order? | Enter item (Figure 1.7) | Units 3, 4 |
| Communication | Same, drawn on links, numbered | Enter item as numbered messages | Unit 4 |
| Interaction overview | How do interactions fit into a flow? | Process Sale as a flow of smaller interactions | (advanced) |
| Timing | How do states change against time? | Card reader timeout after 30 seconds | (advanced) |

Older books, written for UML 1.x, list **nine** diagrams: class, object, use case, sequence, collaboration, statechart, activity, component and deployment. In UML 2 the *collaboration* diagram is called the **communication** diagram and the *statechart* is the **state machine** diagram. If an exam question says "the nine UML diagrams", it means this older list.

### A short tour of the most used diagrams
You will study most of these in detail in later units. Here you need to *recognize* each and know what it is for.

**Use case diagram.** It shows **actors** (roles of people or systems outside our system, drawn as stick figures) and the **use cases** they take part in (ovals), inside a **system boundary** (a rectangle). A line joins an actor to each use case it takes part in. The real detail is in the written use case text (Unit 3).

```mermaid
%% caption: Figure 2.7 — Use case diagram for the Sagarmatha Mart POS (flowchart approximation)
flowchart LR
  C[Cashier] --- PS([Process Sale])
  C --- HR([Handle Returns])
  M[Store Manager] --- MI([Manage Inventory])
  subgraph POS[Sagarmatha Mart POS]
    PS
    HR
    MI
  end
  PS --- PA[Payment Authorization Service]
```

In real UML, actors in Figure 2.7 are stick figures labelled underneath, use cases are ovals, and the system boundary is a plain rectangle with the system name at the top. The **Payment Authorization Service** (the bank or wallet company that approves card and wallet payments) is also an actor: an actor can be another computer system, not only a person.

**Class diagram.** The most important structure diagram (Figures 2.4 and 2.5). In analysis (Unit 3) it shows real-world concepts and is called a *domain model*; in design (Unit 4) it shows software classes.

**Object diagram.** A snapshot of objects and links at one moment, like a photo of the memory. It is useful for checking a class diagram with a concrete case.

```mermaid
%% caption: Figure 2.8 — Object diagram: sale 1043 at one moment (flowchart approximation)
flowchart LR
  S["sale1043 : Sale<br/>isComplete = false"] --- L1["line1 : SalesLineItem<br/>quantity = 4"]
  S --- L2["line2 : SalesLineItem<br/>quantity = 2"]
  L1 --- P1["noodles : ProductDescription<br/>itemID = 1001, price = 25"]
  L2 --- P2["biscuits : ProductDescription<br/>itemID = 1003, price = 45"]
```

In real UML each box in Figure 2.8 has its name underlined (<u>sale1043 : Sale</u>), and the links are plain lines with no multiplicities: an object diagram shows *actual* objects, so every count is known. Notice it shows the same sale as Program 2.1 after both items were entered (isComplete is the flag of Program 1.3, which Program 2.1 leaves out).

**Sequence diagram.** Objects across the top, time running down, messages as arrows: Figure 1.7 in Unit 1 was one. A **communication diagram** shows the same messages drawn on the links between objects, numbered for order.

**State machine diagram.** The life of one object: its states (rounded boxes), the events that move it between them, and its start (filled circle) and end (bullseye). Figure 2.9 shows a `Sale`, with the state names Unit 4 uses.

```mermaid
%% caption: Figure 2.9 — State machine diagram of a Sale
stateDiagram-v2
  [*] --> EnteringItems : MakeNewSale
  EnteringItems --> EnteringItems : EnterItem
  EnteringItems --> AwaitingPayment : EndSale
  AwaitingPayment --> Paid : MakePayment
  EnteringItems --> Cancelled : Cancel
  AwaitingPayment --> Cancelled : Cancel
  Paid --> [*]
  Cancelled --> [*]
```

Read Figure 2.9: a sale starts in **EnteringItems** and stays there while items are entered; `EndSale` moves it to **AwaitingPayment**, where no more items are accepted (the rule Program 1.3 checks in code) and there is no way back; a payment makes it **Paid**. Before it is paid, a sale can also be **Cancelled**. Unit 4 adds guards to this machine.

**Activity diagram.** A flowchart of actions with decisions (diamonds), and bars that split and join parallel flows. It suits business processes and the steps of a use case.

```mermaid
%% caption: Figure 2.10 — Activity diagram of Process Sale (flowchart approximation)
flowchart TB
  A((Start)) --> B[Start new sale]
  B --> C[Scan item]
  C --> D{More items?}
  D -- yes --> C
  D -- no --> E[End sale, show total]
  E --> F{Payment type?}
  F -- cash --> G[Take cash, give change]
  F -- card or wallet --> H[Get authorization]
  G --> I[Print receipt]
  H --> I
  I --> J((End))
```

In real UML the start of Figure 2.10 is a filled black circle, the end is a bullseye, actions are rounded rectangles, and the two branches meet again at a diamond-shaped **merge** node.

### Choosing a diagram
No project draws all fourteen, and each diagram costs time to keep up to date. Draw one when it helps you *think* or *communicate* something that matters. For most student projects, class, use case and sequence diagrams, plus a state machine for any object with an important life cycle, are enough.

::: {.example title="Which diagram answers the team's question?"}
The Sagarmatha Mart team has five questions. Choose a diagram for each.

1. *"Who uses the system, and for what?"* Users and goals: a **use case diagram**.
2. *"When the cashier scans an item, which object asks the catalog for the price?"* Messages between objects in time order: a **sequence diagram**.
3. *"Can a sale take more items after EndSale?"* The life of one object and the events allowed in each state: a **state machine diagram** of `Sale`.
4. *"Which classes do we need, and how are they linked?"* Static structure: a **class diagram**.
5. *"The app runs on counter PCs and the database on a back-office server. How are they connected?"* Hardware and what runs on it: a **deployment diagram**.

The rule behind every answer: first decide whether the question is about **structure** (what exists) or **behavior** (what happens); then pick the diagram whose question matches.
:::

::: misconception
**"An activity diagram is just a flowchart, and a sequence diagram is just an activity diagram turned sideways."** An activity diagram shows *steps*, with no need to say which object does them. A sequence diagram shows *objects and messages*: who asks whom. They answer different questions.

**"A class diagram is the same as an ER diagram."** Both show boxes and lines with multiplicities, so this is tempting. But a class diagram also shows *operations* (behavior), generalization, interfaces and navigability; an ER diagram shows only stored data.
:::

::: keyidea
Each UML diagram is one view of one model: structure diagrams (class, object, package, component, deployment...) show what exists, behavior diagrams (use case, activity, state machine and the interaction diagrams) show what happens.
:::

::: check
1. Your friend wants to show that a library book can be *available*, *on loan*, *reserved* or *lost*, and what moves it between these. Which diagram should they draw, and why not a class diagram?
2. Explain the difference between a model and a diagram, using the class `Sale` as an example.
3. Name the four interaction diagrams of UML 2 and say which one shows time order most clearly.
:::

## 2.4 Extend, generalization, specialization
At Sagarmatha Mart, every sale and every return needs the product looked up by barcode. Some sales get a loyalty discount. A supervisor can do everything a cashier does, plus approve refunds above NPR 5,000. Payments come in kinds: cash, card, wallet. Should "look up the product" be copied into two use cases? Should the discount be written inside Process Sale? UML has three relationships for these situations (include, extend and generalization), and specialization is generalization seen from the other side.

::: definition
- **Include**: a base use case *always* runs the behavior of another, included use case, at a stated point. The included use case is usually shared by several base use cases. Drawn as a dashed arrow from the **base** to the **included** use case, labelled «include».
- **Extend**: an extending use case *optionally* adds behavior to a base use case, at a named **extension point**, when a condition is true. The base use case is complete without it and does not know it exists. Drawn as a dashed arrow from the **extending** use case to the **base**, labelled «extend».
- **Generalization**: a relationship between a general element and a more specific one; the specific one inherits everything of the general one and may add or change. It applies to classes, actors and use cases. Drawn as a solid line with a hollow triangle at the general element.
- **Specialization**: the same relationship seen from the other direction: creating a more specific element (subclass, child actor, child use case) from a general one by adding or changing features.
:::

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Include | ![Include](notation/uc_include.png){width=1.55in} | Extend | ![Extend](notation/uc_extend.png){width=1.55in} |
| Extension point | ![Extension point](notation/uc_extpoint.png){width=1.55in} | Generalization (actors) | ![Generalization (actors)](notation/uc_gen.png){width=1.55in} |

Plainly: **include** says "this always happens, and it is written once, over there"; **extend** says "sometimes, extra steps are plugged in here"; **generalization** says "these are kinds of that".

### Include
Process Sale and Handle Returns both need: "scan the barcode; the system finds the description and price; if the barcode is unknown, the cashier types the item ID." Written twice, it must be fixed twice. Instead, write it once as **Look Up Product**, and at the right step each base use case says *"Include Look Up Product."* The base is *incomplete* without it, and the arrow goes from the base to the included use case, because the base *knows about* it. Include is like calling one function from two places.

### Extend
Sagarmatha Mart runs a loyalty scheme. If the customer shows a membership card before paying, the system applies a 5% members' discount and adds points. Most sales have no card.

- Process Sale names an **extension point**, say *"before payment"*.
- **Apply Loyalty Discount** extends Process Sale at that point, with the **condition** *[customer shows a membership card]*.
- Process Sale is complete and correct without it, and its text does not mention loyalty at all. The arrow goes from the extension (Apply Loyalty Discount) to the base (Process Sale): the *extension* knows where it plugs in; the base does not know about it.

Why this direction matters: if the shop later adds "Donate Change to Charity" as another extension, Process Sale does not change at all. New optional behavior is added beside a stable base, much as polymorphism let Unit 1 add a payment type without changing the register.

| Criterion | «include» | «extend» |
|---|---|---|
| Is the extra behavior always performed? | Yes, every time | No, only when a condition holds |
| Arrow direction | From base to included | From extending to base |
| Does the base know about the other? | Yes, its text says "include..." | No, the base is unaware |
| Is the base complete alone? | No | Yes |
| Usual purpose | Reuse common steps in several use cases | Add optional or exceptional behavior without changing the base |
| POS example | Process Sale «include» Look Up Product | Apply Loyalty Discount «extend» Process Sale |
| Like in code | A function call | A plug-in or event handler |

### Generalization of actors and use cases
**Actor generalization.** A **Supervisor** at Sagarmatha Mart can do everything a **Cashier** does (Process Sale, Handle Returns), and can also approve refunds above NPR 5,000. Draw a generalization from Supervisor to Cashier (triangle at Cashier). Supervisor then takes part in every use case Cashier does, without drawing the lines twice. Read it: "a supervisor *is a kind of* cashier".

**Use case generalization.** **Make Payment** is a general use case: "the customer pays; the system records the payment". **Pay by Cash**, **Pay by Card** and **Pay by Wallet** are its specializations: each is a kind of Make Payment, with its own special steps (count change; contact the bank; send a request to the phone). Draw generalizations from each child to Make Payment. Use case generalization is used less often than include and extend; use it only when the children really are kinds of the parent.

```mermaid
%% caption: Figure 2.11 — Include, extend and generalization in the POS use case diagram (flowchart approximation)
flowchart LR
  Sup[Supervisor] -- is a kind of --> Cas[Cashier]
  Cas --- PS
  Cas --- HR
  subgraph POS[Sagarmatha Mart POS]
    PS([Process Sale])
    HR([Handle Returns])
    LP([Look Up Product])
    LD(["Apply Loyalty Discount"])
    MP([Make Payment])
    PC([Pay by Cash])
    PW([Pay by Wallet])
    PS -. "«include»" .-> LP
    HR -. "«include»" .-> LP
    PS -. "«include»" .-> MP
    LD -. "«extend» before payment" .-> PS
    PC -- is a kind of --> MP
    PW -- is a kind of --> MP
  end
```

In real UML, the "is a kind of" arrows in Figure 2.11 are unlabelled solid lines with a **hollow triangle** at Cashier and at Make Payment; «include» and «extend» are dashed open arrows, as drawn. The extension point *before payment* is listed inside the Process Sale oval, and the condition *[customer shows a membership card]* goes in a note on the «extend» arrow. Pay by Card is left out to save space.

### Generalization and specialization of classes
In class diagrams the same relationship builds the "is-a" hierarchy of Unit 1. The two words name two *directions of thinking*:

- **Generalization (bottom-up)**: you notice that `CashPayment`, `CardPayment` and `WalletPayment` all have an amount and a time, and all can be authorized. You *generalize*: move the common features into a new superclass `Payment`.
- **Specialization (top-down)**: you start with `ProductDescription`, then find that milk and bread are special: they have an expiry date, and the shop gives 20% off on the expiry day. You *specialize*: create a subclass `PerishableProductDescription` that adds an attribute and changes one operation.

The *relationship* drawn is the same in both cases: a hollow triangle at the superclass. A subclass **inherits** all attributes, operations and relationships of its superclass, and may **add** new ones or **override** (redefine) operations. A superclass that should never have objects of its own is **abstract** (name in italics): there is no "plain payment" at the counter, only cash, card or wallet ones.

```mermaid
%% caption: Figure 2.12 — Generalization and specialization of classes
classDiagram
  class Payment {
    <<abstract>>
    +amount : Money
    +Authorize()* String
  }
  class CashPayment {
    +ChangeFor(total) Money
    +Authorize() String
  }
  class CardPayment {
    +lastFour : String
    +Authorize() String
  }
  class WalletPayment {
    +walletId : String
    +Authorize() String
  }
  Payment <|-- CashPayment
  Payment <|-- CardPayment
  Payment <|-- WalletPayment
  class ProductDescription {
    +price : Money
    +PriceOn(day) Money
  }
  class PerishableProductDescription {
    +expiry : Date
    +PriceOn(day) Money
  }
  ProductDescription <|-- PerishableProductDescription
```

In Figure 2.12, the asterisk after `Authorize()` marks an abstract operation (Mermaid's way; real UML writes it in italics). Each payment subclass overrides it. Several subclasses can share one triangle, as in the payment tree; UML calls such a group a **generalization set** and lets you add constraints to it, such as `{complete, disjoint}`: every payment is one of the listed kinds (complete) and never two at once (disjoint).

Program 2.2 writes the product side of Figure 2.12 in C#.

```csharp
// Program 2.2 — Generalization and specialization: perishable products
var today = new DateOnly(2026, 10, 12);
List<ProductDescription> products =
[
    new ProductDescription(1003, "Biscuits", 45m),
    new PerishableProductDescription(1006, "Milk 1 L", 110m, expiry: today),
    new PerishableProductDescription(1007, "Bread", 60m, expiry: today.AddDays(3)),
];

foreach (ProductDescription p in products)          // the loop sees only the general class
    Console.WriteLine($"{p.Description,-9} NPR {p.PriceOn(today),6:F2}");

public class ProductDescription                     // the general class (superclass)
{
    public int ItemID { get; }
    public string Description { get; }
    public decimal Price { get; }

    public ProductDescription(int itemID, string description, decimal price)
    {
        ItemID = itemID;
        Description = description;
        Price = price;
    }

    public virtual decimal PriceOn(DateOnly day) => Price;
}

public class PerishableProductDescription : ProductDescription   // the special class (subclass)
{
    public DateOnly Expiry { get; }                 // added attribute

    public PerishableProductDescription(int itemID, string description, decimal price, DateOnly expiry)
        : base(itemID, description, price) => Expiry = expiry;

    public override decimal PriceOn(DateOnly day) => // changed behavior: 20% off on the expiry day
        day == Expiry ? Math.Round(Price * 0.80m, 2) : Price;
}
```

Output:

```text
Biscuits  NPR  45.00
Milk 1 L  NPR  88.00
Bread     NPR  60.00
```

The milk expires today, so its price is 80% of 110 = NPR 88.00. The bread expires in three days, so it keeps its full NPR 60.00, and the biscuits are not perishable at all. The loop never asks "is this perishable?": the subclass's override runs by polymorphism (Unit 1). This version of `ProductDescription` is a stand-alone example; it adds the `virtual` method that makes specialization possible.

### When is a subclass justified?
Larman gives two tests a subclass must pass, and reasons to create one.

- **The 100% rule**: 100% of the superclass's definition (its attributes and associations) must apply to the subclass. Everything true of every `Payment` (it has an amount, it pays for a sale) is true of a `WalletPayment`.
- **The is-a rule**: every member of the subclass set must be a member of the superclass set. Every wallet payment *is a* payment.

Even when both tests pass, create a subclass only if it differs in a way that matters: it has **extra attributes**, it has **extra associations**, or it is **handled or behaves differently**. A "large sale" (over NPR 10,000) is a sale, but it has no new attributes and behaves the same; a Boolean `isLarge` or a simple check is enough.

| Criterion | Generalization | Specialization |
|---|---|---|
| Direction of thinking | Bottom-up: from several specific classes to one general class | Top-down: from one general class to more specific classes |
| Question asked | "What do these classes have in common?" | "Which kinds of this class behave differently?" |
| Result | A new superclass (often abstract) | A new subclass |
| POS example | Cash, card, wallet → `Payment` | `ProductDescription` → `PerishableProductDescription` |
| UML symbol | Hollow triangle at the superclass | The same symbol |

::: {.example title="Should this be a subclass of Payment?"}
The team suggests four new classes. Test each.

1. **`GiftVoucherPayment`.** 100% rule: it has an amount and pays for a sale (yes). Is-a rule: every voucher payment is a payment (yes). Difference that matters: it has a voucher code and is authorized by checking the voucher (yes). **Subclass.**
2. **`PaymentReceipt`.** Is-a rule: is a receipt a payment? No, it is a document *about* a payment. **Not a subclass**; use an association `PaymentReceipt "1" -- "1" Payment`.
3. **`LargeCashPayment`** (cash over NPR 10,000). It passes both rules, but it has no new attributes or associations and is handled exactly like other cash. **Not a subclass**; at most a rule inside `CashPayment`.
4. **`Supervisor`.** Not a payment at all. It is an actor, and in the use case model it specializes the actor `Cashier`. **Not a subclass of Payment.**
:::

::: {.try title="Model returns"}
Handle Returns works like this: *"The cashier scans the returned item (looking up the product, as in a sale). If the refund is above NPR 5,000, a supervisor must approve it. Refunds are paid in cash only."*

1. Done: Handle Returns «include» Look Up Product, because every return needs the product found.
2. Your turn: how would you model "supervisor approval above NPR 5,000"? Name the use case, the relationship, the arrow direction and the condition.
3. Your turn: a teammate wants `Refund` with subclasses `CashRefund` and `LargeRefund` (above NPR 5,000). Apply the 100% rule, the is-a rule and the "difference that matters" test. Are they justified?
:::

::: misconception
**"«extend» means inheritance, like `extends` in Java."** The word is the same, so this is very common. In use cases, «extend» means *optional extra behavior plugged in at an extension point*. "Is a kind of" between use cases is **generalization**, drawn with a hollow triangle.

**"Include arrows point to the use case that uses them."** Draw the include arrow *from* the base *to* the included use case (Process Sale ⇢ Look Up Product), and the extend arrow *from* the extension *to* the base (Apply Loyalty Discount ⇢ Process Sale). Think: the arrow starts at the use case that *knows about* the other.

**"Break every use case into small included pieces."** This turns a use case diagram into a function-call chart. Use include only for real shared behavior, such as Look Up Product.
:::

::: keyidea
Include is mandatory shared behavior (arrow from base), extend is optional behavior plugged into a base that does not know it (arrow to base), and generalization/specialization is "is a kind of" for actors, use cases and classes: the same hollow triangle, whether you reached it bottom-up or top-down.
:::

::: check
1. A college library system has Issue Book and Renew Book, and both check whether the member has unpaid fines. Which relationship would you use, and in which direction is the arrow?
2. "Pay Fine Online" can happen during Issue Book if the member has fines and wants to pay at once. Is this include or extend? Explain.
3. Explain the difference between generalization and specialization, if both are drawn with the same symbol.
:::

## 2.5 Object-oriented development life cycle (Iterative and incremental life cycle – Unified Process (UP) phases)
Imagine the Sagarmatha Mart project in strict waterfall: the owner first sees the POS after eight months. By then the wallet company has changed its API, VAT rules have a new exemption, and cashiers say the screen is too slow for a Dashain rush, so code "finished" months ago must change. Could the owner see a working piece in the first month, and could change be absorbed instead of feared?

::: definition
- An **iteration** is a short, fixed-length mini-project that produces a tested, working (but partial) system. Each iteration includes its own requirements, design, implementation and test work.
- **Iterative development** builds the system through a series of iterations, each one improving the work of the last using feedback.
- **Incremental development** grows the system piece by piece: each iteration adds an **increment**, a new working part of the functionality.
- **Timeboxing** fixes the end date of an iteration; if all planned work does not fit, work is moved to a later iteration, not the date.
- The **Unified Process (UP)** is an iterative and incremental software development process that is use-case driven, architecture-centric and risk-driven, organized into four phases: Inception, Elaboration, Construction and Transition.
:::

Plainly: instead of doing each *activity* once for the whole system, you do *all* activities many times, for a small part each time, and the system grows like a building floor by floor, with each floor usable.

### Iterative and incremental, together
The two words are often used together but mean different things. **Iterative** is about *repeating and refining*: the first version of Process Sale handles only cash; feedback improves it. **Incremental** is about *adding*: each iteration adds new pieces, such as wallet payment, then returns. The UP is both.

```mermaid
%% caption: Figure 2.13 — One iteration: a mini-project that ends in a working increment
flowchart LR
  P[Plan iteration] --> R[Requirements]
  R --> D[Design]
  D --> I[Implement]
  I --> T[Test and integrate]
  T --> E[Working increment, feedback]
  E -- next iteration --> P
```

Figure 2.13 shows one iteration. Each pass around the loop ends with a system that runs and can be shown to users. Larman recommends iterations of about **two to six weeks**: long enough to build something real, short enough to get fast feedback.

Why iterate? Early feedback catches wrong requirements before much code depends on them, and risky parts are tried while there is still time to change course. The cashiers can try the first increment on a real counter and say "the screen is too slow" in week 4, not month 8.

| Criterion | Waterfall | Iterative and incremental (UP) |
|---|---|---|
| Order of activities | Each activity once, in sequence, for the whole system | All activities in every iteration, for a part of the system |
| First working software | Near the end | After the first one or two iterations |
| Handling changed requirements | Costly; finished stages must be redone | Expected; absorbed in the next iteration |
| Risk | Discovered late, often in testing or integration | Attacked early: risky parts are built first |
| Customer feedback | Mostly at the start and the end | After every iteration |
| Progress measured by | Documents finished | Working, tested software |
| Fits | Small, very stable, well-understood projects | Most real projects, where requirements change |

### The Unified Process
The **Unified Process** was described by the three amigos in their 1999 book *The Unified Software Development Process* [verify]. Its best-known refinement is Rational Software's commercial **Rational Unified Process (RUP)**, from 1998 [verify]. This course follows Larman's light, agile form of the UP.

UP has four key characteristics:

1. **Use-case driven.** Use cases are the starting point for planning, design and testing. Each iteration builds and tests a chosen set of use cases (or scenarios of them).
2. **Architecture-centric.** The core architecture (the main parts and how they connect, such as layers for user interface, domain logic and database) is built and tested early, and later work fits into it.
3. **Iterative and incremental.** As explained above, the system grows through short timeboxed iterations.
4. **Risk-driven.** The riskiest and most valuable work goes into the early iterations: if something is going to fail, it should fail early and cheaply.

### The four phases
A UP project has four **phases**. Each contains one or more iterations and ends with a **milestone**: a checkpoint where the team and the customer decide whether to go on.

```mermaid
%% caption: Figure 2.14 — UP phases, iterations and milestones for the Sagarmatha Mart POS
flowchart LR
  subgraph In[Inception]
    I1[I1]
  end
  subgraph El[Elaboration]
    E1[E1] --> E2[E2]
  end
  subgraph Co[Construction]
    C1[C1] --> C2[C2] --> C3[C3]
  end
  subgraph Tr[Transition]
    T1[T1]
  end
  I1 --> M1{{Lifecycle objectives}} --> E1
  E2 --> M2{{Lifecycle architecture}} --> C1
  C3 --> M3{{Initial operational capability}} --> T1
  T1 --> M4{{Product release}}
```

**Inception** asks: *Is this project worth doing, and roughly what is it?* The team writes a vision, names most use cases, details the most important few, lists the key risks and makes a rough estimate. Larman stresses that inception is *not* a requirements phase but a quick feasibility study, often a week or two. At the **Lifecycle Objectives** milestone everyone agrees the scope and decides to go on, or to stop cheaply.

**Elaboration** asks: *Can we build it, and what is the architecture?* The team programs and tests the **core architecture** and the highest-risk parts, and discovers and stabilizes most requirements. It produces real, tested code, not only designs. Milestone: **Lifecycle Architecture**.

**Construction**, usually the longest phase, builds and tests the remaining use cases. Milestone: **Initial Operational Capability**, a system good enough for beta use. **Transition** delivers it: beta tests, fixes, training, data conversion and deployment. Milestone: **Product Release**.

| Phase | Main goal | Ends with milestone | Sagarmatha Mart |
|---|---|---|---|
| Inception | Vision and feasibility | Lifecycle Objectives | Agree scope: sales, returns, inventory, three payment kinds |
| Elaboration | Core architecture, high risks, most requirements | Lifecycle Architecture | Process Sale with cash; wallet payment through the real eSewa or Khalti test API |
| Construction | Build the remaining system | Initial Operational Capability | Handle Returns, Manage Inventory, loyalty discount, reports |
| Transition | Deploy to users | Product Release | Pilot at counter 1, train cashiers, go live on all counters |

### Disciplines: the work inside each iteration
Phases are about *time*. **Disciplines** (also called workflows) are about *kinds of work*. The UP names six core disciplines: **Business Modeling**, **Requirements**, **Analysis and Design**, **Implementation**, **Test** and **Deployment**, and three supporting ones: **Configuration and Change Management**, **Project Management** and **Environment** (tools and process set-up).

Every iteration does some work in most disciplines; what changes is the *mix*. In inception, most effort goes to business modeling and requirements; in elaboration, requirements and design are at their peak while implementation starts; in construction, implementation and test dominate; in transition, deployment rises.

| Discipline | Inception | Elaboration | Construction | Transition |
|---|---|---|---|---|
| Business Modeling | High | Medium | Low | Very low |
| Requirements | High | High | Low | Very low |
| Analysis and Design | Low | High | Medium | Low |
| Implementation | Very low | Medium | High | Low |
| Test | Very low | Medium | High | Medium |
| Deployment | None | Very low | Low | High |

This table is a rough picture of the famous UP "hump chart", where each discipline's effort rises and falls across the phases like a hill. The key lesson: **phases are not disciplines**. Elaboration is not "the design phase"; it has requirements, design, coding and testing, all at once.

::: {.example title="Planning the iterations of the Sagarmatha Mart POS"}
The team has one week for inception and chooses timeboxed iterations of 3 weeks. It plans 2 elaboration iterations, 3 construction iterations and 1 transition iteration. When does each milestone fall?

1. **Rank the work by risk and value.** Process Sale is the core of the business and shapes the architecture, so it goes first. Wallet payment depends on an outside company's API, a big technical risk, so it also goes early. Handle Returns and Manage Inventory are valuable but use the same architecture, so they come later. The loyalty discount is low risk and lowest value: last.
2. **Inception (I1), week 1.** Vision, use case names, top risks. Milestone *Lifecycle Objectives* at the end of week 1.
3. **Elaboration.** E1 (weeks 2–4): Process Sale, cash only, end to end with database and receipt printer. E2 (weeks 5–7): card and wallet payment against the real test API. Elaboration ends at 1 + 2 × 3 = week 7: milestone *Lifecycle Architecture*.
4. **Construction.** C1 Handle Returns, C2 Manage Inventory, C3 loyalty discount and reports. Construction ends at 7 + 3 × 3 = week 16: milestone *Initial Operational Capability*.
5. **Transition (T1).** Pilot at one counter, train cashiers, fix defects. The project ends at 16 + 3 = week 19: milestone *Product Release*.
6. **Compare with waterfall.** The owner sees a working cash sale at the end of week 4 (end of E1), instead of only at the end of the project.
:::

::: {.try title="Shorter iterations"}
The owner asks for feedback more often, so the team switches to 2-week iterations, keeping one week of inception and the same number of iterations in each phase.

1. Done: inception still ends at week 1.
2. Your turn: in which week does the Lifecycle Architecture milestone now fall?
3. Your turn: in which week is the Product Release? How many weeks shorter is the whole plan, and is the project really doing less work? Explain.
:::

::: {.interactive file="up-iterations.html"}
Set the iteration length to 2 weeks. Before stepping through, predict the week of the Lifecycle Architecture milestone and the week of the Product Release, and which use cases already work when elaboration ends. Then step through the iterations and check. Finally, switch on the waterfall comparison: in which week does the owner first see a working sale in each plan?
:::

::: misconception
**"Inception is the requirements phase, elaboration is the design phase, construction is coding, transition is testing."** This maps UP onto waterfall, and it is the most common mistake. Every phase contains requirements, design, coding and testing work; only the *mix* changes. Elaboration ends with tested code, not just documents.

**"Iterative means no planning: just start coding and see."** UP iterations are timeboxed and planned, with the riskiest work chosen first and a milestone at the end of each phase.
:::

::: keyidea
The UP builds software iteratively and incrementally in short timeboxed iterations, tackling risk and core architecture first, across four phases (Inception, Elaboration, Construction, Transition) whose milestones are decision points, not waterfall stages.
:::

::: check
1. A team calls its first three months "elaboration" and produces only diagrams, no code. What has the team misunderstood about the UP?
2. Explain why wallet payment was placed in elaboration for Sagarmatha Mart, even though the loyalty discount is easier to build.
3. Which milestone ends each phase of the UP? What decision is taken at the end of inception?
:::

## Connections
Unit 1 gave you the *ideas* of OO; this unit gave you the *language* to draw them and the *process* to use them. The hollow triangle of Figure 1.6 is generalization, Figure 1.7 is a sequence diagram, and the rules of Program 1.3 become UML constraints and the state machine of Figure 2.9.

**Unit 3** does object-oriented analysis inside the UP's inception and elaboration: you will write use cases in full (using the include and extend of topic 2.4), build the domain model as a class diagram, and draw activity and system sequence diagrams. **Unit 4** uses class, interaction, state, component and deployment diagrams for design, guided by patterns. **Unit 5** maps the class and interaction diagrams to C#, as Programs 2.1 and 2.2 began to do, and back again.

In industry, UML is the common language of design discussions and tools, and the UP's iterative ideas live on in agile methods such as Scrum (Software Engineering): short timeboxed sprints, working software as the measure of progress, risky work first.

## Summary
- UML is a standard graphical language for visualizing, specifying, constructing and documenting software; it is a language, not a method or process.
- UML merged Booch's method, Rumbaugh's OMT and Jacobson's OOSE (use cases) at Rational in 1994–1997; the OMG adopted UML 1.1 in 1997, and UML 2.x is current.
- UML's building blocks are things (structural, behavioral, grouping, annotational), relationships and diagrams; stereotypes, tagged values and constraints extend it.
- The six class relationships: association, aggregation (hollow diamond, shared parts), composition (filled diamond, owned parts), generalization (hollow triangle at the parent), realization (dashed, hollow triangle) and dependency (dashed arrow).
- UML 2.5 has 14 diagrams: seven structure and seven behavior diagrams, four of them interaction diagrams; choose one by the question it answers.
- «include» is mandatory shared behavior (arrow from the base); «extend» is optional behavior at an extension point (arrow to the base, which does not know it).
- Generalization (bottom-up) and specialization (top-down) are two views of one "is a kind of" relationship for classes, actors and use cases; a subclass must pass the 100% and is-a rules.
- The UP builds software in short timeboxed iterations, each ending in a working increment, risk first, across Inception, Elaboration, Construction and Transition, ending in the milestones Lifecycle Objectives, Lifecycle Architecture, Initial Operational Capability and Product Release.

## Key terms
| Term | Meaning |
|---|---|
| Unified Modeling Language (UML) | Standard graphical language for visualizing, specifying, constructing and documenting software. |
| Object Management Group (OMG) | The standards body that owns UML. |
| Model | A simplified description of a system, made for a purpose. |
| Artifact | Any information a project produces: diagram, code, test plan. |
| Building blocks of UML | Things, relationships and diagrams. |
| Notation | UML's set of graphical symbols. |
| Dependency | "Uses" relationship; dashed arrow to the supplier. |
| Association | Structural link between classes; solid line. |
| Aggregation | Whole–part link with shared parts; hollow diamond. |
| Composition | Whole–part link where the whole owns its parts; filled diamond. |
| Generalization | "Is a kind of" relationship; hollow triangle at the general element. |
| Realization | One element carries out another's contract; dashed line, hollow triangle. |
| Multiplicity | How many objects may be at one end of an association: `1`, `0..1`, `1..*`. |
| Stereotype | A new kind of element built from an existing one, written «name». |
| Tagged value | A new property of an element, `{name = value}`. |
| Constraint | A rule that must hold, written in braces. |
| Diagram | A graphical view of chosen model elements. |
| Structure diagram | Shows the static parts of a system. |
| Behavior diagram | Shows what happens in a system over time. |
| Include | A base use case always performs another use case's behavior. |
| Extend | A use case optionally adds behavior to a base at an extension point. |
| Specialization | Making a more specific element by adding or changing features. |
| Iteration | Short fixed-length mini-project ending in a tested, working partial system. |
| Iterative development | Refining the system through repeated iterations and feedback. |
| Incremental development | Adding a new working part of the system in each iteration. |
| Increment | The working functionality one iteration adds. |
| Timeboxing | Fixing an iteration's end date; work moves, the date does not. |
| Unified Process (UP) | Iterative, incremental, use-case driven, architecture-centric, risk-driven process with four phases. |

## Practice questions

### Short answer
**Q1.** What is UML? Who are known as the "three amigos"? *[2 marks · Remember]*

**Q2.** List the three kinds of building blocks of UML. *[2 marks · Remember]*

**Q3.** Differentiate between aggregation and composition with one example each. *[2 marks · Understand]*

**Q4.** What is a stereotype in UML? Give two examples. *[2 marks · Understand]*

**Q5.** In an ATM system, Withdraw Cash always runs Validate PIN, and Print Mini Statement runs only if the customer asks for it during Withdraw Cash. Name the relationship in each case and the direction of its arrow. *[2 marks · Apply]*

**Q6.** Name the four phases of the Unified Process and the milestone that ends the elaboration phase. *[2 marks · Remember]*

**Q7.** A C# class `Sale` has a private field `List<SalesLineItem> lineItems`, creates every `SalesLineItem` itself and never gives them to other objects. Which UML relationship does this code show, and how is it drawn? *[2 marks · Apply]* *(links Unit 1)*

### Medium answer
**Q8.** Explain the history of UML, from the method wars to UML 2. *[5 marks · Understand]*

**Q9.** Classify the UML 2 diagrams into structure and behavior diagrams. Give the purpose of any five of them. *[5 marks · Understand]*

**Q10.** Explain generalization and specialization with a class diagram for the payments of a supermarket. When should a subclass be created? *[5 marks · Apply]*

**Q11.** Compare the iterative and incremental life cycle with the waterfall model. Why is the UP called risk-driven? *[5 marks · Analyze]*

### Long answer
**Q12.** Describe the four phases of the Unified Process with their goals, outputs and milestones. Explain why the UP is called use-case driven, architecture-centric, and iterative and incremental. *[10 marks · Understand]*

**Q13.** *(Case)* A bus company runs an online ticket system for routes such as Kathmandu–Pokhara. A passenger searches for buses and books a seat; every booking checks seat availability, and so does changing a booking. A passenger may apply a student discount code while booking, but most do not. Payment is by card or mobile wallet through an outside payment gateway. A counter agent can do everything a passenger does and can also cancel any booking. (a) Draw a use case diagram showing include, extend, and actor generalization. (b) Identify five classes, draw a class diagram with at least one composition, one association with multiplicities and one generalization, and justify each relationship. (c) Plan the iterations for this project in UP phases, and say which use case you would build first and why. *[10 marks · Create]* *(links Unit 1)*

## Answers

### Before you start
1. The payment classes form an "is-a" hierarchy (generalization, implemented by inheritance). The sale and its line items form a "part-of" hierarchy (aggregation in Unit 1's general sense; in UML it is composition, the filled diamond of Figure 1.6, because the sale owns its lines).
2. OOA: use cases and the domain model. OOD: class diagrams and interaction diagrams (such as sequence diagrams).
3. Only near the end, after requirements, design and coding are complete and testing begins or the system is delivered.

### 2.1 Introduction to UML and UML history
1. UML is a *language*, not a process. It gives symbols and their meaning, but says nothing about which activities to do, in what order, or who does them. The team still needs a process, such as the UP or Scrum, to organize the work; UML is only used inside it.
2. OOSE, by Ivar Jacobson. The use case describes the system from the user's view, as stories of how actors use it to reach goals. This gave UML a way to capture requirements and to drive planning and testing, which the Booch method and OMT were weaker at.
3. With three notations, users had to learn several sets of symbols, diagrams could not move between tools, and teams argued about notation. One open standard owned by a neutral body lets every tool, book, course and company use the same symbols; no single company controls it, so everyone can adopt it and contribute to it.

### 2.2 Notation and basic building blocks of UML
1. A product exists on its own in the catalog and may be in several promotions at once, so the promotion *shares* its parts: aggregation, hollow diamond. A line item is created by its sale, belongs to only that sale and has no meaning without it, so the sale *owns* it: composition, filled diamond.
2. Dependency. `ReportGenerator` only uses a `Sale` during `Print`, as a parameter, and keeps no reference. It is drawn as a dashed line with an open arrowhead from `ReportGenerator` to `Sale`.
3. Stereotype: «interface» on `ITaxCalculator`. Tagged value: `{version = 2.1}` on the `Payments` package. Constraint: `{quantity >= 1}` on `SalesLineItem`.

**Your turn:** Second line: one loyalty card contains one or more points entries, and owns them (composition, filled diamond at `LoyaltyCard`). If the card is deleted, its points entries are deleted with it; they cannot move to another card. Third line: generalization; a gold card is a kind of loyalty card: `public class GoldCard : LoyaltyCard`. Fourth line: dependency; the loyalty card uses a sale only for a moment, for example a method `public void EarnPointsFrom(Sale sale)` with no field of type `Sale`.

### 2.3 UML diagrams
1. A state machine diagram of `Book`, with states Available, OnLoan, Reserved and Lost, and events such as `Issue`, `Return`, `Reserve` and `ReportLost` on the arrows. A class diagram shows only that `Book` has a `status` attribute; it cannot show which changes are allowed or which event causes each change.
2. The model holds the one, complete description of `Sale`: all its attributes, operations and relationships. A diagram is a view: Figure 2.4 shows `Sale` with attributes, Figure 2.5 shows it with only its name. Both show the same model element; hiding an attribute on one diagram does not remove it from the model.
3. Sequence, communication, interaction overview and timing diagrams. The sequence diagram shows time order most clearly, because time runs down the page.

### 2.4 Extend, generalization, specialization
1. Include: create a use case Check Fines, and draw «include» arrows from Issue Book and from Renew Book to Check Fines, because both always perform the check.
2. Extend. Paying the fine happens only under a condition (the member has fines *and* chooses to pay now), and Issue Book is complete without it. Draw «extend» from Pay Fine Online to Issue Book, at an extension point such as "fines found", with the condition in a note.
3. They are the same relationship seen from two directions. Generalization is bottom-up: you find common features in several specific classes and move them into a new superclass. Specialization is top-down: you start from a general class and create a subclass that adds or changes features. In both cases the diagram shows a hollow triangle at the general class.

**Your turn:** Supervisor approval: a use case **Approve Large Refund** that «extend»s Handle Returns, with the arrow from Approve Large Refund to Handle Returns, at an extension point such as "before refund", with the condition *[refund > NPR 5,000]*. The Supervisor actor takes part in it. It is extend, not include, because most returns need no approval and Handle Returns is complete without it. For the classes: neither subclass is justified. Both pass the 100% and is-a rules (every cash refund and every large refund is a refund), but neither differs in a way that matters. Refunds are paid in cash only, so `CashRefund` is the same as `Refund`; a large refund has no extra attributes or associations, and its approval is a use case step, not a new kind of object. One class `Refund` (an amount, the returned line item) is enough, with a check such as `amount > 5000` where approval is needed.

### 2.5 Object-oriented development life cycle (Iterative and incremental life cycle – Unified Process (UP) phases)
1. The team treats elaboration as a waterfall "design phase". In the UP, elaboration builds and tests the core architecture and the riskiest parts in real code, in timeboxed iterations. A milestone of "diagrams only" proves nothing about whether the system can be built.
2. The UP is risk-driven: risky work goes first so that problems are found early and cheaply. Wallet payment depends on an outside company's API that the team does not control and may not understand; if it cannot work as planned, the team must know in week 7, not week 18. The loyalty discount is simple and changes nothing in the architecture, so it can safely wait.
3. Inception ends with Lifecycle Objectives, Elaboration with Lifecycle Architecture, Construction with Initial Operational Capability, Transition with Product Release. At the end of inception, the customer and team agree the scope, main risks and rough cost, and decide whether to continue into elaboration or to stop.

**Your turn:** Lifecycle Architecture: 1 + 2 × 2 = week 5. Product Release: 1 + 2 × 2 + 3 × 2 + 1 × 2 = week 13. The plan is 19 − 13 = 6 weeks shorter. But the team is not doing the same work faster: with the same number of iterations of shorter length, each iteration holds less work, so less would be built in total. To build the same system with 2-week iterations, the team would need more iterations, and the end date would be about the same.

### Practice questions
**Q1.** UML (Unified Modeling Language) is a standard graphical language for visualizing, specifying, constructing and documenting the artifacts of a software system, maintained by the OMG. The "three amigos" are Grady Booch, James Rumbaugh and Ivar Jacobson, who created UML at Rational Software.

**Q2.** Things (structural, behavioral, grouping and annotational), relationships (dependency, association, generalization, realization) and diagrams.

**Q3.** Both are whole–part associations. In aggregation the parts are shared and can exist without the whole (a `Promotion` groups `ProductDescription`s; hollow diamond). In composition the whole owns its parts and they are destroyed with it (a `Sale` owns its `SalesLineItem`s; filled diamond).

**Q4.** A stereotype is an extensibility mechanism that creates a new kind of model element from an existing one, shown in guillemets above the name. Examples: «interface» on a class box, «include» on the relationship between two use cases.

**Q5.** Withdraw Cash «include» Validate PIN: the check always happens, so the dashed arrow goes from the base, Withdraw Cash, to Validate PIN. Print Mini Statement «extend» Withdraw Cash: it is optional and Withdraw Cash is complete without it, so the dashed arrow goes from Print Mini Statement to Withdraw Cash, at an extension point with the condition *[customer asks for a statement]*.

**Q6.** Inception, Elaboration, Construction and Transition. Elaboration ends with the Lifecycle Architecture milestone.

**Q7.** Composition: the sale creates and owns its line items, which belong to it alone and live only as long as it does (the private field is the encapsulation of Unit 1). It is drawn as a solid line with a filled diamond at `Sale`, usually with multiplicity `1` at `Sale` and `1..*` at `SalesLineItem`.

**Q8.** Marking points:

- The method wars: many OO methods and notations, causing confusion. (1)
- Booch method, OMT (Rumbaugh) and OOSE (Jacobson) with the strength of each. (1.5)
- Unification at Rational: Rumbaugh 1994, Jacobson 1995, renaming to UML. (1)
- Standardization: UML Partners, OMG adoption of UML 1.1 in 1997. (1)
- UML 2.x: major revision, new diagrams, 2.5.1 latest. (0.5)

Model answer: In the late 1980s and early 1990s, object-oriented programming spread quickly, and many authors published their own object-oriented analysis and design methods. Each method had its own notation, so the same class might be drawn as a cloud in one book and a box in another. This period is called the "method wars". Users and tool makers were confused, and teams argued about symbols instead of design.

Three methods became the most popular. Grady Booch's method was strong in design and construction. James Rumbaugh's Object Modeling Technique (OMT), developed at General Electric, was strong in analysis. Ivar Jacobson's Object-Oriented Software Engineering (OOSE) introduced the use case and was strong in requirements.

In 1994 Rumbaugh joined Booch at Rational Software Corporation, and they began merging their methods; a draft "Unified Method" appeared in 1995. In 1995 Jacobson also joined Rational and brought use cases. The three, called the "three amigos", decided to unify the notation only, not a full process, and renamed their work the Unified Modeling Language. Many companies joined as UML Partners, and the language was offered to the Object Management Group (OMG). In November 1997 the OMG adopted UML 1.1 as a standard.

Minor revisions (1.2 to 1.5) followed. UML 2.0 was a major revision in the mid-2000s; it made the language more exact, renamed the collaboration diagram as the communication diagram, and added new diagrams. UML 2.5 simplified the specification, and UML 2.5.1 (2017) is the current version. Today UML is the standard language of object-oriented modeling, supported by many tools.

**Q9.** Marking points:

- Correct split: seven structure diagrams and seven behavior diagrams. (1)
- Interaction diagrams named as a sub-group of behavior diagrams. (1)
- Purpose of five diagrams, correctly stated. (3)

Model answer: UML 2.5 defines fourteen diagrams in two groups.

**Structure diagrams** show the static parts of a system: class, object, package, component, composite structure, deployment and profile diagrams.

**Behavior diagrams** show the dynamic parts: use case, activity and state machine diagrams, plus four **interaction diagrams**: sequence, communication, interaction overview and timing.

Purposes of five:

- **Class diagram**: shows the classes of a system with their attributes, operations and relationships (association, aggregation, composition, generalization, realization, dependency). Example: `Sale`, `SalesLineItem` and `ProductDescription` in a POS.
- **Use case diagram**: shows the actors and the use cases they take part in, inside the system boundary. Example: a Cashier takes part in Process Sale.
- **Sequence diagram**: shows the messages sent between objects in time order, with time running down the page. Example: the register asks the catalog for a product description, then tells the sale to make a line item.
- **State machine diagram**: shows the states of one object over its life and the events that change them. Example: a sale goes from EnteringItems to AwaitingPayment to Paid (or to Cancelled).
- **Deployment diagram**: shows the hardware nodes and the software that runs on each. Example: the POS application on counter PCs, the database on a server.

**Q10.** Marking points:

- Definition of generalization (bottom-up, common features to superclass). (1)
- Definition of specialization (top-down, subclass adds or changes). (1)
- Correct class diagram with hollow triangles at the superclass and an abstract superclass. (1.5)
- When to create a subclass: 100% rule, is-a rule, and a real difference (attributes, associations, behavior). (1.5)

Model answer: Generalization and specialization are two views of the same "is a kind of" relationship. **Generalization** is bottom-up: we notice that several classes share attributes and operations, and we move the common features into a new, more general superclass. **Specialization** is top-down: from a general class we create a more specific subclass that inherits everything from it and adds new attributes or overrides operations.

In a supermarket, cash, card and wallet payments all have an amount and all must be authorized. Generalizing gives an abstract superclass `Payment`:

```mermaid
%% caption: Answer Q10 — Payment generalization
classDiagram
  class Payment {
    <<abstract>>
    +amount : Money
    +Authorize()* String
  }
  class CashPayment {
    +ChangeFor(total) Money
  }
  class CardPayment {
    +lastFour : String
  }
  class WalletPayment {
    +walletId : String
  }
  Payment <|-- CashPayment
  Payment <|-- CardPayment
  Payment <|-- WalletPayment
```

The hollow triangle sits at `Payment`, the superclass. `Payment` is abstract (italic name), because every real payment is one of the three kinds. Each subclass adds its own attribute or operation (cash works out the change) and overrides `Authorize()`.

A subclass should be created only when it passes two rules and differs in a useful way. By the **100% rule**, all the attributes and associations of the superclass must apply to the subclass. By the **is-a rule**, every member of the subclass must be a member of the superclass. And the subclass must have extra attributes, extra associations, or different behavior. For example, a "large cash payment" passes both rules but has nothing extra and behaves the same, so it should not be a subclass; a "payment receipt" fails the is-a rule, so it is associated with a payment, not a subclass of it.

**Q11.** Marking points:

- Waterfall: each activity once, in sequence. (1)
- Iterative and incremental: short timeboxed iterations, each through all activities, each ending in a working increment. (1.5)
- At least three points of comparison (feedback, change, risk, first working software). (1.5)
- Risk-driven: riskiest work in early iterations, with a reason. (1)

Model answer: In the **waterfall model**, each activity (requirements, design, coding, testing) is done once for the whole system, in sequence. The customer sees working software only near the end.

In the **iterative and incremental life cycle**, the project is divided into short, timeboxed iterations of a few weeks. Each iteration is a mini-project with its own requirements, design, coding and testing, and ends with a tested, working part of the system. Each iteration *adds* functionality (incremental) and *improves* earlier work using feedback (iterative).

| Criterion | Waterfall | Iterative and incremental |
|---|---|---|
| First working software | At the end | After the first iterations |
| Changing requirements | Costly to absorb | Absorbed in the next iteration |
| Risk | Found late | Attacked early |
| Feedback | At start and end | After every iteration |

The UP is called **risk-driven** because the team ranks work by risk and builds the riskiest parts first, in the elaboration phase. In a supermarket POS, wallet payment through an outside company's API is risky, so it is built in an early iteration. If it fails, the team learns early, while there is time and money to change the plan, instead of discovering the problem just before release.

**Q12.** Marking points:

- Inception: goal, outputs, Lifecycle Objectives milestone. (1.5)
- Elaboration: goal (architecture, risks, requirements), outputs, Lifecycle Architecture milestone. (1.5)
- Construction: goal, outputs, Initial Operational Capability milestone. (1.5)
- Transition: goal, outputs, Product Release milestone. (1.5)
- Use-case driven explained. (1)
- Architecture-centric explained. (1)
- Iterative and incremental explained, with timeboxing; phases are not waterfall stages. (2)

Model answer: The Unified Process (UP) divides a project into four phases. Each phase contains one or more timeboxed iterations and ends with a milestone where the stakeholders decide whether to continue.

**Inception** is a short feasibility phase. The team writes a vision, names most use cases and details the most important ones, lists the key risks and makes a rough estimate. It is not a full requirements phase; it may last a week or two. It ends with the **Lifecycle Objectives** milestone, where the scope is agreed and the decision to go on is taken.

**Elaboration** builds and tests the core architecture and the highest-risk parts of the system in real code, while most requirements are discovered and stabilized. Its outputs are a tested core architecture, most use cases written in detail, the domain model and realistic estimates. It ends with the **Lifecycle Architecture** milestone.

**Construction** builds the remaining use cases in iterations, tests them and prepares the system for users. It is usually the longest phase. It ends with the **Initial Operational Capability** milestone: a system ready for beta release.

**Transition** delivers the system to users: beta testing, fixing defects, training, data conversion and deployment. It ends with the **Product Release** milestone.

For a supermarket POS, inception agrees the scope (sales, returns, inventory, payments); elaboration builds Process Sale with cash and tests wallet payment against the real API; construction adds Handle Returns, Manage Inventory and the loyalty discount; transition pilots the system on one counter and trains the cashiers.

The UP is **use-case driven** because use cases are the basis of the whole process: they capture requirements, each iteration is planned as a set of use cases (or scenarios) to build, design shows how objects realize them, and tests check them.

It is **architecture-centric** because the main structure of the system (its layers, main subsystems and their interfaces) is built and proved early, in elaboration, and all later work fits into this architecture. A sound architecture makes the system easier to understand, extend and reuse.

It is **iterative and incremental** because the system is built through a series of short, timeboxed iterations of about two to six weeks. Each iteration includes requirements, design, implementation and test work, and ends with a working, tested increment of the system. Feedback from each iteration improves the next. Because every phase contains all kinds of work, the UP phases are not the stages of a waterfall: elaboration is not just design, and construction is not just coding.

**Q13.** Marking points:

- (a) Actors Passenger, Counter Agent (generalization to Passenger), Payment Gateway; use cases with a correct «include» (Check Seat Availability) and «extend» (Apply Student Discount) in the correct directions. (3.5)
- (b) Five sensible classes; composition, association with multiplicities and generalization, each correctly drawn and justified. (3.5)
- (c) Iterations in four UP phases; first use case justified by risk and value. (3)

Model answer: **(a) Use case diagram.**

```mermaid
%% caption: Answer Q13 — Bus ticket use case diagram (flowchart approximation)
flowchart LR
  Ag[Counter Agent] -- is a kind of --> Pa[Passenger]
  Pa --- SB
  Pa --- BS
  Pa --- CB
  Ag --- CA
  subgraph BTS[Bus Ticket System]
    SB([Search Buses])
    BS([Book Seat])
    CB([Change Booking])
    CA([Cancel Any Booking])
    SA([Check Seat Availability])
    SD([Apply Student Discount])
    BS -. "«include»" .-> SA
    CB -. "«include»" .-> SA
    SD -. "«extend» before payment" .-> BS
  end
  BS --- PG[Payment Gateway]
```

The passenger uses Search Buses, Book Seat and Change Booking. Book Seat and Change Booking both always check seat availability, so both «include» Check Seat Availability (arrows from the base use cases). Apply Student Discount happens only when a passenger enters a code, and Book Seat is complete without it, so it «extend»s Book Seat at the extension point "before payment" (arrow from Apply Student Discount to Book Seat). Counter Agent is a kind of Passenger: it inherits every use case of Passenger and adds Cancel Any Booking. The Payment Gateway is an outside system actor. (In real UML, actors are stick figures, use cases ovals, and the generalization is a solid line with a hollow triangle at Passenger.)

**(b) Class diagram.**

```mermaid
%% caption: Answer Q13 — Bus ticket class diagram
classDiagram
  class Payment {
    <<abstract>>
    +amount : Money
  }
  Bus "1" --> "*" Trip : runs
  Trip "1" *-- "1..*" Seat : has
  Booking "*" --> "1" Trip : for
  Booking "0..1" --> "1..*" Seat : reserves
  Passenger "1" -- "*" Booking : makes
  Booking "1" --> "0..1" Payment : paid by
  Payment <|-- CardPayment
  Payment <|-- WalletPayment
```

Classes: `Bus`, `Trip` (one journey of a bus on a date), `Seat`, `Passenger`, `Booking`, `Payment` (with `CardPayment` and `WalletPayment`). Composition: a `Trip` owns its `Seat`s; a seat for the 7 a.m. Kathmandu–Pokhara trip on one date has no meaning without that trip and is deleted with it (filled diamond at `Trip`). Association with multiplicities: one passenger makes zero or more bookings, each booking is made by exactly one passenger (`1` and `*`); a booking reserves one or more seats, and a seat may be free, so `0..1` at Booking. Generalization: card and wallet payments are kinds of payment; they pass the 100% rule (both have an amount and pay for a booking) and the is-a rule, and each is handled differently, so they are subclasses of an abstract `Payment` (hollow triangle at `Payment`). These classes come from abstraction (Unit 1): only the features the booking system needs are kept.

**(c) Iteration plan.** Inception (1 week): vision, use case list, top risks (the payment gateway, double booking of a seat when two passengers book at once). Elaboration, two iterations: first, Book Seat with Check Seat Availability, end to end with the database, including the double-booking case; second, payment through the real gateway's test system. Milestone: Lifecycle Architecture. Construction, two or three iterations: Change Booking, Cancel Any Booking, Apply Student Discount, reports. Milestone: Initial Operational Capability. Transition: pilot on one route, train counter agents, fix defects, release on all routes.

Build **Book Seat** first. It is the core of the business (no bookings, no income), it shapes the architecture (database, seat locking, user interface), and it holds the biggest technical risk: two passengers booking the same seat at the same moment. Finding problems here early is cheap; finding them during transition would be costly. The student discount is low risk and lower value, so it comes late.

## Further reading
- Grady Booch, James Rumbaugh, Ivar Jacobson, *The Unified Modeling Language User Guide*. The building blocks of UML (things, relationships, diagrams), the common mechanisms, and the authors' own account of where UML came from.
- Craig Larman, *Applying UML and Patterns: An Introduction to Object-Oriented Analysis and Design and Iterative Development*, 3rd edition. UML as sketch and blueprint, the iterative and agile Unified Process, its phases and disciplines, use case include and extend, and the rules for conceptual subclasses.
- Perdita Stevens, Rob Pooley, *Using UML: Software Engineering with Objects and Components*, 2nd edition. A clear tour of the UML diagrams, class relationships and use case relationships, with advice on when each is worth drawing.
- Grady Booch, Robert A. Maksimchuk, Michael W. Engle et al., *Object-Oriented Analysis and Design with Applications*, 3rd edition. UML notation for the object model, and the iterative, incremental development life cycle.
