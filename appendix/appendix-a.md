# Appendix A: UML Diagram Reference for Sagarmatha Mart

This appendix is a reference card for all fourteen UML 2.5 diagram types. Use it when you revise, when you draw a diagram in the exam, or when you are not sure which symbol to use. Every example uses the same case study as the units: the **Sagarmatha Mart** point-of-sale (POS) system, with its classes (`Register`, `Sale`, `SalesLineItem`, `ProductCatalog`, `ProductDescription`, `Payment`), its use cases (Process Sale, Handle Returns, Manage Inventory) and its outside actor, the **Payment Authorization Service**.

Each section has the same layout:

- **Meaning**: the question the diagram answers, and whether it is **static** (shows what exists; time plays no part) or **dynamic** (shows what happens over time).
- **Key notation**: the symbols you need to draw it in an exam.
- **When to use / when not to**.
- **Sagarmatha Mart example**: one figure. Mermaid, the drawing tool used for these notes, cannot draw every UML symbol. Where it cannot, the figure is a close approximation and the text says what the real symbol looks like. In the exam, always draw the real symbol.
- **Common mistakes**.
- **Where in the notes**: the unit, topic and figure that teach it.

As in the units, operations are written in C# PascalCase (`MakeNewSale()`, `EnterItem(itemID, quantity)`); Larman's book writes them in camelCase (`makeNewSale()`). Appendix B compares diagrams that students often confuse.

UML 2.5 groups the fourteen diagrams into two families. **Structure diagrams** are static. **Behaviour diagrams** are dynamic, and four of them are **interaction diagrams**, which focus on messages between objects (Figure A.1).

```mermaid
%% caption: Figure A.1 — The fourteen UML 2.5 diagrams: structure, behaviour and interaction
flowchart TB
  D["UML 2.5 diagram"] --> S["Structure diagrams (static)"]
  D --> B["Behaviour diagrams (dynamic)"]
  S --> S1["A.1 Class"]
  S --> S2["A.2 Object"]
  S --> S3["A.3 Package"]
  S --> S4["A.4 Component"]
  S --> S5["A.5 Deployment"]
  S --> S6["A.6 Composite structure"]
  S --> S7["A.7 Profile"]
  B --> B1["A.8 Use case"]
  B --> B2["A.9 Activity"]
  B --> B3["A.10 State machine"]
  B --> I["Interaction diagrams"]
  I --> I1["A.11 Sequence"]
  I --> I2["A.12 Communication"]
  I --> I3["A.13 Interaction overview"]
  I --> I4["A.14 Timing"]
```

| Family | Diagrams | One-line question |
|---|---|---|
| Structure | Class, object, package, component, deployment, composite structure, profile | *What exists, and how is it connected?* |
| Behaviour (non-interaction) | Use case, activity, state machine | *What does the system do, in what flow, and in what states?* |
| Interaction | Sequence, communication, interaction overview, timing | *Who sends which message to whom, and when?* |

Older UML 1.x books list nine diagrams. In UML 2 the *collaboration* diagram became the **communication** diagram and the *statechart* became the **state machine** diagram (Unit 2, topic 2.3).

## A.1 Class diagram (domain model and design class diagram)

**Meaning.** A class diagram shows **classes**, their **attributes** and **operations**, and the **relationships** between them. It answers: *Which kinds of thing are there, what do they know, what can they do, and how are they connected?* It is **static**. The same notation is used for two different models:

- A **domain model** (analysis, Unit 3) shows **conceptual classes**: real things and ideas of the shop, such as a sale or a product description. It has attributes but **no operations**, no visibility marks and no arrows on associations.
- A **design class diagram (DCD)** (design, Units 4 and 5) shows **software classes**: C# classes. It has typed attributes, **methods**, visibility marks and **navigability** arrows (which class holds a reference to which).

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Class | ![Class](notation/cls_class.png){width=1.55in} | Rectangle with three compartments: name, attributes, operations | A kind of object. Name in bold, centred |
| Abstract class | ![Abstract class](notation/cls_abstract.png){width=1.55in} | Name in *italics*, or `{abstract}` | Cannot have direct instances (`Payment`) |
| Interface | ![Interface](notation/cls_interface.png){width=1.55in} | Class box with «interface» above the name | A contract with operations only (`ITaxCalculatorAdapter`) |
| Attribute | ![Attribute](notation/cls_attribute.png){width=1.55in} | `visibility name : Type [multiplicity] = default` | Data the object holds: `- quantity : Integer` |
| Operation | ![Operation](notation/cls_operation.png){width=1.55in} | `visibility Name(param : Type) : ReturnType` | A service: `+ GetTotal() : Money` |
| Visibility | ![Visibility](notation/cls_visibility.png){width=1.55in} | `+` public, `-` private, `#` protected, `~` package | Who may use the member |
| Static member | ![Static member](notation/cls_static.png){width=1.55in} | Underlined | Belongs to the class, not to each object |
| Derived attribute | ![Derived attribute](notation/cls_derived.png){width=1.55in} | `/` before the name | Computed from others: `/total` |
| Association | ![Association](notation/cls_assoc.png){width=1.55in} | Solid line, optional name with reading direction (▶) | A lasting link: Register *Captures* Sale |
| Multiplicity | ![Multiplicity](notation/cls_mult.png){width=1.55in} | Numbers at a line end: `1`, `0..1`, `*`, `1..*` | How many objects at that end |
| Role name | ![Role name](notation/cls_role.png){width=1.55in} | Word at a line end | The part an object plays: `currentSale` |
| Navigability | ![Navigability](notation/cls_nav.png){width=1.55in} | Open arrowhead at one end (DCD only) | The class at the tail holds a reference to the class at the head |
| Aggregation | ![Aggregation](notation/cls_agg.png){width=1.55in} | Hollow diamond at the whole | Whole with **shared** parts that live on their own |
| Composition | ![Composition](notation/cls_comp.png){width=1.55in} | Filled diamond at the whole | Whole **owns** its parts; parts die with it: Sale ◆— SalesLineItem |
| Generalization | ![Generalization](notation/cls_gen.png){width=1.55in} | Solid line, hollow triangle at the parent | "is a kind of": CashPayment → Payment |
| Realization | ![Realization](notation/cls_real.png){width=1.55in} | Dashed line, hollow triangle at the interface | "implements": SajiloVatAdapter ⇢ ITaxCalculatorAdapter |
| Dependency | ![Dependency](notation/cls_dep.png){width=1.55in} | Dashed line, open arrowhead at the supplier | "uses for a moment": a parameter or local variable |
| Association class | ![Association class](notation/cls_assocclass.png){width=1.55in} | Class box joined by a dashed line to an association | Data that belongs to the link itself |
| Constraint / note | ![Constraint / note](notation/cls_note.png){width=1.55in} | `{text}` in braces; note = box with a folded corner | A rule: `{quantity >= 1}` |

**When to use.** Draw a domain model early in analysis, to learn the shop's vocabulary (Process Sale, first iteration). Draw a DCD during design, after the interaction diagrams, to collect the methods and references the code needs. **When not to:** do not draw a DCD before you know the messages (the methods come from them), and do not put database keys or programming-language types (`decimal`, `List<T>`) into a domain model; simple conceptual types such as `Money` or `Integer` are allowed (Figure 3.7).

**Sagarmatha Mart example.** Figure A.2 is a domain model; Figure A.3 is the matching part of the DCD.

```mermaid
%% caption: Figure A.2 — Domain model for Process Sale (conceptual classes, no operations)
classDiagram
  direction LR
  class Register {
    number
  }
  class Sale {
    dateTime
    /total
  }
  class SalesLineItem {
    quantity
  }
  class ProductDescription {
    itemID
    description
    price
  }
  class Payment {
    amount
  }
  class ProductCatalog
  Register "1" -- "*" Sale : Captures
  Sale "1" *-- "1..*" SalesLineItem : Contains
  SalesLineItem "*" -- "1" ProductDescription : Records-sale-of
  ProductCatalog "1" -- "1..*" ProductDescription : Contains
  Sale "1" -- "0..1" Payment : Paid-by
```

In Figure A.2 there are no operations, no `+`/`-` signs and no arrowheads: the lines are plain associations. Mermaid shows an empty operations compartment; in the exam you may leave it out. Mermaid cannot draw the small ▶ that shows which way to read an association name.

```mermaid
%% caption: Figure A.3 — Design class diagram for Process Sale (software classes with methods and navigability)
classDiagram
  direction LR
  class Register {
    +MakeNewSale()
    +EnterItem(itemID : ItemID, quantity : Integer)
    +EndSale()
    +MakePayment(amount : Money)
  }
  class ProductCatalog {
    +GetProductDescription(itemID : ItemID) ProductDescription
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
  class ProductDescription {
    +itemID : ItemID
    +price : Money
  }
  class Payment {
    <<abstract>>
    +amount : Money
  }
  Register --> "1" ProductCatalog : catalog
  Register --> "0..1" Sale : currentSale
  Sale *-- "1..*" SalesLineItem : lineItems
  SalesLineItem --> "1" ProductDescription : description
  Sale --> "0..1" Payment : payment
  CashPayment --|> Payment
  WalletPayment --|> Payment
```

**Common mistakes**

- Putting operations or foreign keys (`saleID` inside `SalesLineItem`) into a domain model. Use an association instead of a key attribute.
- Drawing composition where the part can live alone. A `ProductDescription` lives on after a sale ends, so SalesLineItem → ProductDescription is a plain association, not composition.
- Writing the diamond at the wrong end. The diamond always sits at the **whole** (`Sale`), never at the part.

**Where in the notes.** Unit 2, topic 2.2 (Figures 2.4 and 2.5: class notation and the six relationships); Unit 3, topics 3.2–3.3 (domain model, Figures 3.7 and 3.8); Unit 3, topic 3.6 (first DCD, Figure 3.17); Unit 4, topic 4.1 (Figure 4.3: concept versus design class); Unit 5, topic 5.2 (Figure 5.4: DCD mapped to C#).

## A.2 Object diagram

**Meaning.** An object diagram shows **objects** (instances of classes), the **values** of their attributes and the **links** between them **at one moment**. It answers: *What does memory look like right now, for this example?* It is **static**: a snapshot, like a photograph.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Object | ![Object](notation/obj_object.png){width=1.55in} | Rectangle with the name **underlined**: <u>sale1043 : Sale</u> | One named object of class Sale |
| Anonymous object | ![Anonymous object](notation/obj_anon.png){width=1.55in} | <u>: Sale</u> | An object whose name does not matter |
| Slot (attribute value) | ![Slot (attribute value)](notation/obj_slot.png){width=1.55in} | `name = value` in the lower compartment | The value at this moment: `quantity = 4` |
| Link | ![Link](notation/obj_link.png){width=1.55in} | Solid line between two objects | An instance of an association |
| Link name / role | ![Link name / role](notation/obj_linkname.png){width=1.55in} | Text on or at the end of the link | Same names as on the class diagram |
| Multiplicity | ![Multiplicity](notation/obj_nomult.png){width=1.55in} | **Not shown** | Every count is known in a snapshot |

**When to use.** To check a class diagram with real data ("Can one sale really have two line items for the same product?"), to explain a tricky structure to a new team member, or to show test data. **When not to:** it does not show behaviour or rules, and one snapshot never proves a class diagram correct for every case.

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.4 — Object diagram: sale 1043 after three items are entered (flowchart approximation)
flowchart LR
  R["reg2 : Register<br/>number = 2"] --- S["sale1043 : Sale<br/>isComplete = false"]
  S --- L1["line1 : SalesLineItem<br/>quantity = 4"]
  S --- L2["line2 : SalesLineItem<br/>quantity = 3"]
  S --- L3["line3 : SalesLineItem<br/>quantity = 2"]
  L1 --- P1["noodles : ProductDescription<br/>itemID = 1001<br/>price = 25"]
  L2 --- P2["soap : ProductDescription<br/>itemID = 1002<br/>price = 60"]
  L3 --- P3["biscuits : ProductDescription<br/>itemID = 1003<br/>price = 45"]
```

In real UML each object name in Figure A.4 is underlined (<u>sale1043 : Sale</u>) and the values sit in a lower compartment separated by a line. Mermaid cannot underline inside boxes. The sale is the one from Unit 3's instance SSD (Figure 3.13): its subtotal is 100 + 180 + 90 = NPR 370. Figure 2.8 shows a sale with the same number earlier, when only noodles and biscuits had been entered; an object diagram always shows one chosen moment.

**Common mistakes**

- Forgetting to underline the name. Without the underline, the box reads as a class.
- Writing multiplicities (`1..*`) on links. A link joins two actual objects.
- Writing types instead of values (`quantity : Integer`). An object diagram shows `quantity = 4`.

**Where in the notes.** Unit 2, topic 2.3 (Figure 2.8); Unit 2, topic 2.2 (common divisions: class and object).

## A.3 Package diagram

**Meaning.** A package diagram shows **packages** (named groups of model elements, like folders) and the **dependencies** between them. It answers: *How is the model divided into parts, and which part uses which?* It is **static**. In C# a package usually becomes a namespace or a project.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Package | ![Package](notation/pkg_package.png){width=1.55in} | Rectangle with a small tab on top-left (a folder); name in the tab or in the body | A group of classes, use cases or other packages |
| Contents | ![Contents](notation/pkg_contents.png){width=1.55in} | Elements drawn inside the folder, or listed | What belongs to the package |
| Nesting | ![Nesting](notation/pkg_nesting.png){width=1.55in} | A package inside another, or a line with a circled ⊕ at the owner | `Domain` contains `Sales` |
| Qualified name | ![Qualified name](notation/pkg_qualified.png){width=1.55in} | `Sales::Sale` | Class Sale inside package Sales |
| Dependency | ![Dependency](notation/pkg_dep.png){width=1.55in} | Dashed arrow with open head, from the user to the used | `Sales` uses `Catalog` |
| «import» | ![«import»](notation/pkg_import.png){width=1.55in} | Dependency labelled «import» | The public names of the target can be used without qualification |
| «access» | ![«access»](notation/pkg_access.png){width=1.55in} | Dependency labelled «access» | Like import, but private to the importing package |
| Element visibility | ![Element visibility](notation/pkg_vis.png){width=1.55in} | `+` public, `-` private before element names | Which elements other packages can see |

**When to use.** To plan layers and modules, to divide work between teams, and to check that dependencies do not form cycles (Sales → Catalog → Sales is a warning sign). It is also the first diagram to recover when you reverse-engineer a large program. **When not to:** for small models of a few classes, a package diagram adds nothing.

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.5 — Package diagram of the POS layers (flowchart approximation)
flowchart TB
  subgraph UI["UI (package)"]
    U1["CashierScreen"]
  end
  subgraph DOM["Domain (package)"]
    subgraph SA["Sales"]
      D1["Register, Sale, SalesLineItem"]
    end
    subgraph CA["Catalog"]
      D2["ProductCatalog, ProductDescription"]
    end
    subgraph PA["Payments"]
      D3["Payment, CashPayment, WalletPayment"]
    end
  end
  subgraph TS["Technical Services (package)"]
    T1["Persistence, TaxAdapters, QuickPayAdapter"]
  end
  UI -. "«import»" .-> SA
  SA -.-> CA
  SA -.-> PA
  PA -.-> TS
  SA -.-> TS
```

In real UML each package in Figure A.5 is a folder shape with a tab; Mermaid draws plain boxes. The dashed arrows are dependencies, pointing from the user to the package it uses. The figure is Unit 4's three layers (Figure 4.4) with the Domain layer split into the modules of Unit 1 (Figure 1.5).

**Common mistakes**

- Drawing class associations between packages. Packages are joined by **dependencies** (dashed arrows), not by solid lines.
- Arrows pointing the wrong way. The arrow goes from the package that *needs* to the package that is *needed*.
- Treating a package as something that runs. A package is only a grouping in the model; a component or artifact is what is built and deployed.

**Where in the notes.** Unit 2, topic 2.2 (grouping things: the package); Unit 1, topic 1.2 (modularity, Figure 1.5); Unit 4, topic 4.1 (layers, Figure 4.4); Unit 5, topic 5.3 (recover the big structure first).

## A.4 Component diagram

**Meaning.** A component diagram shows **components** (modular, replaceable parts of the software that hide their insides) and how they connect through **interfaces**. It answers: *Which parts can be built, replaced or reused separately, and what does each part offer and need?* It is **static**.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Component | ![Component](notation/cmp_component.png){width=1.55in} | Rectangle with «component», or a small icon (box with two tabs) in the corner | A replaceable software part: `Sales`, `TaxAdapters` |
| Provided interface | ![Provided interface](notation/cmp_provided.png){width=1.55in} | **Lollipop**: a line ending in a full circle, labelled with the interface name | A service the component offers |
| Required interface | ![Required interface](notation/cmp_required.png){width=1.55in} | **Socket**: a line ending in a half-circle | A service the component needs from another |
| Assembly connector | ![Assembly connector](notation/cmp_assembly.png){width=1.55in} | Lollipop fitted into a socket (ball-and-socket) | The need of one component is met by the offer of another |
| Port | ![Port](notation/cmp_port.png){width=1.55in} | Small square on the component's edge | A named opening through which interfaces pass |
| Delegation connector | ![Delegation connector](notation/cmp_deleg.png){width=1.55in} | Arrow from a port to an inner part | Passes requests to the part that does the work |
| Dependency | ![Dependency](notation/cmp_dep.png){width=1.55in} | Dashed arrow | One component uses another without a named interface |
| Realization | ![Realization](notation/cmp_real.png){width=1.55in} | Classes drawn inside the component, or listed under «realizations» | Which classes carry out the component |
| Artifact manifestation | ![Artifact manifestation](notation/cmp_manifest.png){width=1.55in} | Dashed arrow «manifest» from an artifact | The `.dll` file that builds the component |

**When to use.** To plan how the system is split into deliverable parts, to show which part can be swapped (another tax module, another wallet company) and to agree interfaces between teams. **When not to:** to show the classes inside one part (use a class diagram), or to show which machine runs what (use a deployment diagram).

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.6 — Component diagram of the POS (approximation: arrows stand for ball-and-socket assembly connectors)
flowchart LR
  UI["«component»<br/>CashierUI"] -- "IProcessSale" --> SALES["«component»<br/>Sales"]
  SALES -- "IProductCatalog" --> CAT["«component»<br/>Catalog"]
  SALES -- "ITaxCalculatorAdapter" --> TAX["«component»<br/>TaxAdapters"]
  SALES -- "IPaymentGateway" --> PAY["«component»<br/>Payments"]
  CAT -- "IProductStore" --> DATA["«component»<br/>Persistence"]
  PAY -. "uses" .-> PAS["Payment Authorization Service<br/>(outside system)"]
```

Mermaid has no lollipops or sockets. In real UML, for the arrow labelled `ITaxCalculatorAdapter`, `TaxAdapters` has a lollipop with that name and `Sales` has a socket that holds it. Read each arrow as "requires, from". Because `Sales` only knows the interface, `TaxAdapters` can be replaced by any component that provides `ITaxCalculatorAdapter`: this is the Adapter pattern at the level of whole parts.

**Common mistakes**

- Drawing classes and calling them components. A component is larger and replaceable; it usually contains several classes.
- Mixing up the lollipop and the socket. The **ball** is *provided* (I have it); the **socket** is *required* (I need it).
- Putting machines (counter PC, server) on a component diagram. Machines are nodes on a deployment diagram.

**Where in the notes.** Unit 4, topic 4.7 (Figure 4.20, component diagrams); Unit 4, topic 4.2 (Adapter); Unit 5, topic 5.1 (component ↔ assembly in C#).

## A.5 Deployment diagram

**Meaning.** A deployment diagram shows **nodes** (hardware devices and execution environments), the **artifacts** (files) deployed on them and the **communication paths** between them. It answers: *What runs where, and how do the machines talk?* It is **static**: it shows the physical set-up, not behaviour.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Node | ![Node](notation/dep_node.png){width=1.55in} | **3-D box** (cube) with a name | A computational resource |
| Device | ![Device](notation/dep_device.png){width=1.55in} | Node with «device» | Physical hardware: `Counter PC`, `Receipt printer` |
| Execution environment | ![Execution environment](notation/dep_execenv.png){width=1.55in} | Node with «executionEnvironment», drawn **inside** its device | Software that hosts software: `.NET runtime`, `Database server` |
| Artifact | ![Artifact](notation/dep_artifact.png){width=1.55in} | Rectangle with «artifact» (and a small document icon) | A physical file: `SagarmathaPos.exe`, `Sales.dll` |
| Deployment | ![Deployment](notation/dep_deploy.png){width=1.55in} | Artifact drawn inside a node, or dashed arrow «deploy» to it | The file is installed there |
| Manifestation | ![Manifestation](notation/dep_manifest.png){width=1.55in} | Dashed arrow «manifest» from artifact to component | This file builds that component |
| Communication path | ![Communication path](notation/dep_path.png){width=1.55in} | Solid line between nodes, often with a protocol: «TCP/IP», «HTTPS», «USB» | The nodes exchange messages |
| Multiplicity | ![Multiplicity](notation/dep_mult.png){width=1.55in} | Number on a node or path end: `5` | How many such nodes (five counter PCs) |
| Deployment specification | ![Deployment specification](notation/dep_spec.png){width=1.55in} | Rectangle «deployment spec» | Settings file for a deployment, such as `appsettings.json` |

**When to use.** When the system runs on more than one machine, to plan hardware, networks and installation; when you must answer questions such as "If the store server fails, can counters still take wallet payments?" **When not to:** for a single-PC program, or to show the logical design (use class and interaction diagrams).

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.7 — Deployment diagram for one branch (approximation: subgraphs stand for 3-D node boxes)
flowchart LR
  subgraph PC["«device» Counter PC ×5"]
    direction TB
    subgraph NET["«executionEnvironment» .NET runtime"]
      A1["«artifact» SagarmathaPos.exe"]
      A2["«artifact» Sales.dll"]
      A3["«artifact» TaxAdapters.dll"]
    end
  end
  PR["«device» Receipt printer ×5"]
  CT["«device» Card terminal ×5"]
  subgraph SRV["«device» Store server"]
    direction TB
    subgraph DB["«executionEnvironment» Database server"]
      A4["«artifact» store database"]
    end
    subgraph WEB["«executionEnvironment» Web server"]
      A5["«artifact» InventoryService.dll"]
    end
  end
  GW["«device» Payment Authorization Service"]
  PC -- "«USB»" --- PR
  PC -- "«USB»" --- CT
  PC -- "«TCP/IP» LAN" --- SRV
  PC -- "«HTTPS» internet" --- GW
```

In real UML each node in Figure A.7 is a 3-D box, with the execution environment drawn as a smaller 3-D box inside its device; artifacts carry a small dog-eared page icon. Communication paths are plain lines with no arrowheads.

**Common mistakes**

- Putting classes or use cases on nodes. Nodes hold **artifacts** (files); classes belong on class diagrams.
- Confusing a device with an execution environment. The counter PC is a device; the .NET runtime that runs on it is an execution environment.
- Forgetting the protocol on paths. «HTTPS» to the Payment Authorization Service and «TCP/IP» on the shop's LAN are part of the answer.

**Where in the notes.** Unit 4, topic 4.7 (Figure 4.21 and the worked example for a new branch).

## A.6 Composite structure diagram

**Meaning.** A composite structure diagram shows the **inside of one class** (or component) at run time: its **parts**, the **ports** through which it talks to the outside, and the **connectors** that join the parts. It answers: *What is this object made of, and how are its parts wired together?* It is **static**. It is one of the rarer diagrams.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Structured class | ![Structured class](notation/cs_structured.png){width=1.55in} | Large rectangle with the class name at the top | The whole whose inside is shown |
| Part | ![Part](notation/cs_part.png){width=1.55in} | Rectangle inside it: `role : Type [multiplicity]` | An object the whole owns (composition) |
| Property (not owned) | ![Property (not owned)](notation/cs_property.png){width=1.55in} | Part drawn with a **dashed** border | An object the whole only refers to |
| Port | ![Port](notation/cs_port.png){width=1.55in} | Small square on the border, with a name | A connection point to the outside |
| Connector | ![Connector](notation/cs_connector.png){width=1.55in} | Solid line between parts or ports | A link through which the parts communicate |
| Interfaces on ports | ![Interfaces on ports](notation/cs_ifports.png){width=1.55in} | Lollipop and socket, as in A.4 | What the port provides and requires |
| Collaboration | ![Collaboration](notation/cs_collab.png){width=1.55in} | Dashed ellipse listing roles | A set of roles working together (used for use-case realizations) |

**When to use.** To design a class built from several parts, such as a device driver or the hardware set-up of a register, or to show the roles in a collaboration. **When not to:** for ordinary business classes; a class diagram with composition is usually enough.

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.8 — Composite structure of a Register (approximation: subgraph = structured class, small boxes = ports)
flowchart LR
  P1["▢ cashierPort"] --- SC
  subgraph REG["Register"]
    SC["scanner : BarcodeScanner [1]"] --- CTRL["controller : RegisterController [1]"]
    CTRL --- PRN["printer : ReceiptPrinter [1]"]
    CTRL --- POLE["pole : CustomerPoleDisplay [0..1]"]
    CTRL --- CS["currentSale : Sale [0..1]"]
  end
  CTRL --- P2["▢ paymentPort"]
  P2 --- PAS["Payment Authorization Service"]
```

In real UML, ports in Figure A.8 are small squares sitting **on** the border of the `Register` box, and `currentSale` would have a dashed border if the register only refers to the sale rather than owning it. The classes `BarcodeScanner` and `RegisterController` are new here; `ReceiptPrinter` and `CustomerPoleDisplay` come from Unit 4.

**Common mistakes**

- Underlining part names. Parts are roles, not specific objects, so they are **not** underlined.
- Drawing parts outside the whole. Parts sit inside the structured class box.

**Where in the notes.** Unit 2, topic 2.3 (the table of fourteen diagrams; marked advanced); Unit 3, topic 3.6 (the collaboration ellipse, Figure 3.14).

## A.7 Profile diagram

**Meaning.** A profile diagram shows a **profile**: a package of **stereotypes** that extend UML for one domain or platform. It answers: *Which new kinds of model element have we added to UML, and what do they extend?* It is **static** and works at the level of the language itself (the *metamodel*). Added in UML 2.2 [verify].

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Profile | ![Profile](notation/pr_profile.png){width=1.55in} | Package (folder) with «profile» | A named set of extensions |
| Metaclass | ![Metaclass](notation/pr_metaclass.png){width=1.55in} | Class box with «metaclass»: `Class`, `Component`, `Node` | The standard UML element being extended |
| Stereotype | ![Stereotype](notation/pr_stereotype.png){width=1.55in} | Class box with «stereotype», may have attributes (tag definitions) | A new kind of element |
| Extension | ![Extension](notation/pr_extension.png){width=1.55in} | Solid line with a **filled** triangle arrowhead, from stereotype to metaclass | "This stereotype extends this metaclass" |
| Tagged value | ![Tagged value](notation/pr_tagged.png){width=1.55in} | Attribute of the stereotype; used as `{name = value}` | Extra data on stereotyped elements |
| Profile application | ![Profile application](notation/pr_apply.png){width=1.55in} | Dashed arrow «apply» from a model package to the profile | The model uses this profile |

**When to use.** When a team or tool needs its own vocabulary on many diagrams, such as «posDevice» for every piece of counter hardware, or when a standard profile is used (for example a profile for database tables). **When not to:** for one-off labels; a plain stereotype written on a box is enough.

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.9 — Profile diagram: a «posDevice» stereotype extends Class (approximation: real extension arrow has a filled triangle)
classDiagram
  direction LR
  class Class {
    <<metaclass>>
  }
  class posDevice {
    <<stereotype>>
    port : String
    vendor : String
  }
  class ReceiptPrinter {
    <<posDevice>>
  }
  class CustomerPoleDisplay {
    <<posDevice>>
  }
  posDevice --|> Class : extension
  ReceiptPrinter ..> posDevice : applies
  CustomerPoleDisplay ..> posDevice : applies
```

Mermaid draws the extension in Figure A.9 with a **hollow** triangle (its generalization arrow); in real UML the extension arrow has a **filled black** triangle. The two dashed "applies" arrows are only teaching aids: in a real model you simply write «posDevice» above the class name, with tagged values such as `{port = USB}`. The stereotype and tags are invented for this example.

**Common mistakes**

- Drawing extension as generalization. Generalization has a hollow triangle; extension has a filled one.
- Thinking a profile changes UML. It only adds; every diagram stays standard UML.

**Where in the notes.** Unit 2, topic 2.2 (extensibility mechanisms: stereotypes, tagged values, constraints); Unit 2, topic 2.3 (table of diagrams).

## A.8 Use case diagram

**Meaning.** A use case diagram shows the **actors** (roles outside the system: people or other systems) and the **use cases** (goals they achieve with the system) inside a **system boundary**. It answers: *Who uses the system, and for what?* It is a behaviour diagram, but it shows **no order and no steps**: those are in the written use case text. It is best thought of as a table of contents for the requirements.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Actor | ![Actor](notation/uc_actor.png){width=1.55in} | **Stick figure** with the name below (or a box with «actor» for a system) | A role outside the system: Cashier, Payment Authorization Service |
| Use case | ![Use case](notation/uc_usecase.png){width=1.55in} | **Oval** with a verb–noun name inside | A goal: Process Sale |
| System boundary (subject) | ![System boundary (subject)](notation/uc_boundary.png){width=1.55in} | Rectangle around the use cases, system name at the top | What is inside our system |
| Association | ![Association](notation/uc_assoc.png){width=1.55in} | Solid line between actor and use case | The actor takes part in the use case |
| «include» | ![«include»](notation/uc_include.png){width=1.55in} | Dashed open arrow **from base to included** | The base always runs the included steps: Process Sale «include» Look Up Product |
| «extend» | ![«extend»](notation/uc_extend.png){width=1.55in} | Dashed open arrow **from extension to base**; an optional condition goes in a note on the arrow | Optional extra steps at an extension point |
| Extension point | ![Extension point](notation/uc_extpoint.png){width=1.55in} | Listed in a compartment of the base oval | Where an extension may plug in: *before payment* |
| Generalization | ![Generalization](notation/uc_gen.png){width=1.55in} | Solid line, hollow triangle at the general actor or use case | "is a kind of": Supervisor → Cashier |

**When to use.** Early in inception and elaboration, to agree the scope with the shop owner, to list the use cases for each iteration and to show which outside systems are involved. **When not to:** to show steps, decisions or screens (use the use case text, an activity diagram or an SSD), or to break a system into functions like a data-flow diagram.

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.10 — Use case diagram for Sagarmatha Mart (flowchart approximation: real actors are stick figures)
flowchart LR
  Cas["Cashier"]
  Sup["Supervisor"]
  Mgr["Store Manager"]
  Sup -- "generalization (hollow triangle at Cashier)" --> Cas
  subgraph POS["Sagarmatha Mart POS"]
    PS(["Process Sale<br/>ext. point: before payment"])
    HR(["Handle Returns<br/>ext. point: before refund"])
    LP(["Look Up Product"])
    LD(["Apply Loyalty Discount"])
    AR(["Approve Large Refund"])
    MI(["Manage Inventory"])
    PS -. "«include»" .-> LP
    HR -. "«include»" .-> LP
    LD -. "«extend» [membership card shown]" .-> PS
    AR -. "«extend» [refund > NPR 5,000]" .-> HR
  end
  Cas --- PS
  Cas --- HR
  Sup --- AR
  Mgr --- MI
  PS --- PAS["Payment Authorization Service"]
```

In real UML, Cashier, Supervisor and Store Manager in Figure A.10 are stick figures, and the Payment Authorization Service is a stick figure or a box marked «actor». Use cases are ovals; the stadium shapes stand for them. The generalization is an unlabelled solid line with a hollow triangle at Cashier. Making *Approve Large Refund* an extension of Handle Returns is one reasonable way to show the Supervisor rule; it is not the only way.

**Common mistakes**

- Drawing arrows between use cases to show order ("Process Sale → Handle Returns"). A use case diagram has no sequence.
- Reversing «extend». The arrow goes **from** the optional extension **to** the base use case.
- Naming use cases with nouns ("Sale") or tiny steps ("Scan barcode"). Use a goal: verb + noun, at the level of one sitting.

**Where in the notes.** Unit 2, topic 2.3 (Figure 2.7); Unit 2, topic 2.4 (include, extend and generalization, Figure 2.11); Unit 3, topic 3.2 (use case text for Process Sale and Handle Returns).

## A.9 Activity diagram

**Meaning.** An activity diagram shows the **flow of actions** in a process: what is done, in what order, under which conditions, in parallel or not, and (with partitions) **by whom**. It answers: *What are the steps of this process, and who does each?* It is **dynamic**. UML explains it with **tokens**: a token moves along the arrows; an action runs when tokens have arrived on all its incoming flows.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Initial node | ![Initial node](notation/act_initial.png){width=1.55in} | Small filled black circle | The flow starts here |
| Activity final | ![Activity final](notation/act_final.png){width=1.55in} | Filled circle inside a ring (bull's-eye) | The **whole** activity ends; all flows stop |
| Flow final | ![Flow final](notation/act_flowfinal.png){width=1.55in} | Circle with an **X** inside | Only **this** flow ends; other flows go on |
| Action | ![Action](notation/act_action.png){width=1.55in} | Rounded rectangle with a verb phrase | One step: "Enter item" |
| Control flow | ![Control flow](notation/act_flow.png){width=1.55in} | Arrow | "then" |
| Decision | ![Decision](notation/act_decision.png){width=1.55in} | Diamond, one flow in, several out, each with a guard `[ ]` | Exactly one outgoing path is taken |
| Merge | ![Merge](notation/act_merge.png){width=1.55in} | Diamond, several flows in, one out | Joins alternative paths; does **not** wait |
| Fork | ![Fork](notation/act_fork.png){width=1.55in} | Thick black bar, one flow in, several out | All outgoing paths start **in parallel** |
| Join | ![Join](notation/act_join.png){width=1.55in} | Thick black bar, several in, one out | **Waits for all** incoming flows |
| Partition (swimlane) | ![Partition (swimlane)](notation/act_partition.png){width=1.55in} | Column or row with a name at the top | Who does the actions inside it |
| Object node | ![Object node](notation/act_object.png){width=1.55in} | Plain rectangle on a flow: `Receipt` | An object passed from one action to the next |
| Send signal | ![Send signal](notation/act_send.png){width=1.55in} | **Convex pentagon** (box with a pointed right side) | Sends a signal: "Request approval" |
| Accept event | ![Accept event](notation/act_accept.png){width=1.55in} | **Concave pentagon** (box with a V cut into the left side) | Waits until a signal arrives: "Approval reply" |
| Time event | ![Time event](notation/act_time.png){width=1.55in} | **Hourglass** | Waits until a time or delay: "every night 10 pm", "30 s" |
| Call activity | ![Call activity](notation/act_call.png){width=1.55in} | Action with a small rake (fork) icon | The step is a whole activity drawn elsewhere |
| Interruptible region | ![Interruptible region](notation/act_interrupt.png){width=1.55in} | Dashed rounded box, with a lightning-bolt edge leaving it | An event (such as Cancel) stops everything inside |
| Exception handler | ![Exception handler](notation/act_exception.png){width=1.55in} | Lightning-bolt arrow from an action to a handler | What to do if the action throws |

**When to use.** For business processes and workflows with several people (Reorder Stock), for the flow of a complex use case, and for an algorithm with parallel parts. **When not to:** when the question is *which object sends which message* (use a sequence diagram) or *which states one object passes through* (use a state machine).

**Sagarmatha Mart example.** Figure A.11 shows payment at the counter, including a card or wallet payment that needs the Payment Authorization Service.

```mermaid
%% caption: Figure A.11 — Activity diagram for paying at the counter, with partitions and signals
flowchart TB
  subgraph CA["Cashier"]
    S(( )):::start --> M1{ }
    M1 --> CH(Choose payment method)
    CH --> D1{ }
    TC(Take cash, enter amount)
    AO(Ask for another method)
  end
  subgraph SY["POS System"]
    RQ["«send signal» Request approval"]
    WR>"Accept: Approval reply"]
    D2{ }
    M2{ } --> RP(Record payment)
    RP --> RC["Receipt"]
    RC --> F@{ shape: fork, label: "fork" }
    PR(Print receipt)
    UI(Update inventory)
    PD(Show thank-you on pole display)
    PD --> FF@{ shape: cross-circ, label: "flow final" }
    J@{ shape: fork, label: "join" }
    J --> E((( ))):::stop
  end
  subgraph PS["Payment Authorization Service"]
    CB(Check balance and approve or decline)
  end
  D1 -- "[cash]" --> TC --> M2
  D1 -- "[card or wallet]" --> RQ --> CB --> WR --> D2
  D2 -- "[approved]" --> M2
  D2 -- "[declined]" --> AO
  AO --> M1
  F --> PR & UI & PD
  PR & UI --> J
  classDef start fill:#000,stroke:#000
  classDef stop fill:#000,stroke:#000,stroke-width:4px
  classDef blk fill:#000,stroke:#000,color:#000
  class F,J blk
```

Read Figure A.11 with tokens. The decision after *Choose payment method* sends the token down one path. A card or wallet payment sends a signal to the Payment Authorization Service and waits (accept event) for its reply. A declined payment goes to *Ask for another method*, and the loop returns through the **merge** at the top: alternative flows never go straight into an action. After the payment is recorded, the object node `Receipt` carries the data forward and the **fork** starts three flows at once. The pole-display flow ends at a **flow final** (circle with X) without stopping the others; the **join** waits for printing and the stock update, and then the whole activity ends at the bull's-eye.

Mermaid limits: the send signal is a plain box labelled «send signal» (real UML: a convex pentagon pointing right); the accept event is Mermaid's flag shape, which is close to the real concave pentagon; the large filled circle at the bottom stands for the bull's-eye of the activity final node. The arrow from *Request approval* to the service's action is also a simplification: a signal is not a control token, so in real UML the service's partition would start with its own accept event.

**What about a 30-second time-out?** Do **not** draw a second arrow from *Request approval* to an hourglass. Two arrows leaving one action start **both** paths (an implicit fork), so the time-out path would still fire after an approval. In real UML you draw a dashed rounded **interruptible region** around *Request approval* and *Accept: Approval reply*. Inside it you put an hourglass "30 s" with no incoming arrow; its outgoing edge is a **lightning-bolt (interrupting) edge** that leaves the region and goes to a merge node, which the `[declined]` flow also enters, placed just before *Ask for another method*. When the time-out fires, every action inside the region stops. Mermaid cannot draw this, so Figure A.11 leaves the time-out out.

**Common mistakes**

- Using a decision where a fork is meant. A decision picks **one** path; a fork starts **all**.
- Bringing a loop straight back into an action. Two flows into one action form an implicit join, which waits forever. Loop back through a merge.
- Guards that overlap or leave gaps: `[amount > 5000]` and `[amount < 5000]` miss exactly 5,000. Use `[amount > 5000]` and `[else]`.

**Where in the notes.** Unit 2, topic 2.3 (Figure 2.10); Unit 3, topic 3.4 (notation table, partitions, Figures 3.9 and 3.10, token semantics); Unit 5, topic 5.4 (exception handler and interruptible region).

## A.10 State machine diagram

**Meaning.** A state machine diagram shows the **life of one object** (or of one use case): the **states** it can be in, the **events** it reacts to, and the **transitions** between states. It answers: *What can happen to this object, and in what order is each event allowed?* It is **dynamic**. Draw it only for **state-dependent** objects: objects that react differently to the same event depending on their history.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Initial pseudostate | ![Initial pseudostate](notation/st_initial.png){width=1.55in} | Small filled circle | Where the life starts |
| Final state | ![Final state](notation/st_final.png){width=1.55in} | Filled circle inside a ring (bull's-eye) | The life in this machine is over |
| State | ![State](notation/st_state.png){width=1.55in} | Rounded rectangle with a name (adjective or "-ing" phrase) | A condition that lasts: `AwaitingPayment` |
| Transition | ![Transition](notation/st_transition.png){width=1.55in} | Arrow labelled `event [guard] / action` | Move when the event occurs and the guard is true; run the action |
| Self-transition | ![Self-transition](notation/st_self.png){width=1.55in} | Arrow from a state back to itself | The event is handled; the state stays the same |
| Internal activities | ![Internal activities](notation/st_internal.png){width=1.55in} | `entry /`, `do /`, `exit /` lines inside the state box | Work on entering, while in, or on leaving |
| Composite state | ![Composite state](notation/st_composite.png){width=1.55in} | State box containing a smaller state machine | Substates that share outgoing transitions |
| Orthogonal regions | ![Orthogonal regions](notation/st_orthogonal.png){width=1.55in} | Composite state split by dashed lines | Parts of the state that are active at the same time |
| Choice | ![Choice](notation/st_choice.png){width=1.55in} | Diamond | Picks an outgoing path by guards, at run time |
| Junction | ![Junction](notation/st_junction.png){width=1.55in} | Small filled dot | Joins or splits transition paths |
| History | ![History](notation/st_history.png){width=1.55in} | Circle with **H** (shallow) or **H\*** (deep) | Return to the substate the object was last in |
| Terminate | ![Terminate](notation/st_terminate.png){width=1.55in} | Large **X** | The object is destroyed |
| Completion transition | ![Completion transition](notation/st_completion.png){width=1.55in} | Arrow with no event | Fires as soon as the state's work is done |

**When to use.** For objects with a clear life cycle (a `Sale`, a `CardPayment`, a return request), for devices (a register, a printer) and for a use case, to show the legal order of system operations. A state machine turns directly into an `enum`, a state field and checks in each method. **When not to:** for state-independent objects such as `ProductDescription`, or to show a workflow between several people (use an activity diagram).

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.12 — State machine diagram for Sale (state names as in Unit 4)
stateDiagram-v2
  [*] --> EnteringItems : MakeNewSale
  EnteringItems --> EnteringItems : EnterItem(itemID, quantity) / add line item
  EnteringItems --> AwaitingPayment : EndSale [items > 0]
  AwaitingPayment --> Paid : MakePayment(amount) [amount >= total] / record payment
  EnteringItems --> Cancelled : Cancel
  AwaitingPayment --> Cancelled : Cancel
  state "AwaitingPayment<br/>――――――――<br/>entry / show total with VAT" as AwaitingPayment
  state "Paid<br/>――――――――<br/>entry / print receipt" as Paid
  Paid --> [*]
  Cancelled --> [*]
```

Figure A.12 is Unit 4's Figure 4.14 with two `entry /` activities added to show where internal activities go. In real UML they go in a lower compartment of the state box, under a line; Mermaid has no compartments, so a row of dashes stands for that line. An event with no arrow from the current state (such as `EnterItem` in `AwaitingPayment`) is not allowed.

**Common mistakes**

- Naming states as actions ("Calculate total"). A state is a condition that lasts; "Calculate total" is an action.
- Writing a guard without an event and expecting it to trigger the transition. `[amount >= total]` is only checked when `MakePayment` arrives.
- Drawing one state machine for several objects. Each diagram is the life of **one** kind of object.

**Where in the notes.** Unit 2, topic 2.3 (Figure 2.9); Unit 4, topic 4.5 (notation, Figures 4.14–4.16, state-transition table, code mapping); Unit 5, topic 5.4 (errors and guards).

## A.11 Sequence diagram (including the system sequence diagram)

**Meaning.** A sequence diagram shows **participants** (objects or actors) in a row along the top and the **messages** they exchange, in **time order from top to bottom**. It answers: *Who sends which message to whom, in what order, to carry out one scenario or one operation?* It is **dynamic**. Two kinds appear in these notes:

- A **system sequence diagram (SSD)** (analysis) shows the actor and the **system as one black box** (`:System`), with the system events of one scenario.
- A **design sequence diagram** (design) opens the box and shows the software objects (`:Register`, `:Sale`) and the messages between them, for one system operation.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Frame `sd` | ![Frame sd](notation/sq_sd.png){width=1.55in} | Rectangle around the diagram, `sd Name` in the corner pentagon | Names the interaction |
| Lifeline head | ![Lifeline head](notation/sq_head.png){width=1.55in} | Rectangle: `name : Class` or `: Class` (stick figure for an actor) | One participant |
| Lifeline | ![Lifeline](notation/sq_lifeline.png){width=1.55in} | Dashed vertical line below the head | The participant over time |
| Activation (execution specification) | ![Activation (execution specification)](notation/sq_activation.png){width=1.55in} | Thin rectangle on the lifeline | The participant is busy running an operation |
| Synchronous message | ![Synchronous message](notation/sq_sync.png){width=1.55in} | Solid line, **filled** arrowhead: `Name(args)` | A call; the sender waits |
| Asynchronous message | ![Asynchronous message](notation/sq_async.png){width=1.55in} | Solid line, **open** (stick) arrowhead | The sender does not wait |
| Reply | ![Reply](notation/sq_reply.png){width=1.55in} | **Dashed** line, usually an open arrowhead (a filled head is also allowed), optional value | Return of control or a value |
| Self message | ![Self message](notation/sq_self.png){width=1.55in} | Arrow from a lifeline back to itself | An object calls its own operation |
| Create message | ![Create message](notation/sq_create.png){width=1.55in} | **Dashed** arrow with open head ending at the **head box** of the new lifeline, which is drawn lower down; often labelled `create(...)` | A new object is made here |
| Destroy | ![Destroy](notation/sq_destroy.png){width=1.55in} | Large **X** at the bottom of a lifeline | The object is destroyed |
| Found message | ![Found message](notation/sq_found.png){width=1.55in} | Arrow starting from a filled dot | Sender unknown or outside the diagram |
| Lost message | ![Lost message](notation/sq_lost.png){width=1.55in} | Arrow ending at a filled dot | Receiver unknown |
| Return value | ![Return value](notation/sq_retval.png){width=1.55in} | `total = GetTotal()` on the message | Stores the result |
| Collection element | ![Collection element](notation/sq_collection.png){width=1.55in} | Lifeline `lineItems[i] : SalesLineItem` | One element of a collection |
| `alt` | ![alt](notation/sq_alt.png){width=1.55in} | Frame split by dashed lines, guard per operand | if–else: at most one operand runs |
| `opt` | ![opt](notation/sq_opt.png){width=1.55in} | Frame with one guarded operand | if (no else) |
| `loop` | ![loop](notation/sq_loop.png){width=1.55in} | Frame with guard or `loop(min, max)` | Repeat |
| `break` | ![break](notation/sq_break.png){width=1.55in} | Frame with guard | Run this, then skip the rest of the enclosing fragment |
| `par` | ![par](notation/sq_par.png){width=1.55in} | Frame split by dashed lines | Operands run in parallel |
| `critical` | ![critical](notation/sq_critical.png){width=1.55in} | Frame | Messages inside are not interleaved with others |
| `ref` | ![ref](notation/sq_ref.png){width=1.55in} | Frame with the name of another diagram | "Insert that interaction here" |

**When to use.** SSDs: in analysis, one per important scenario, to list the system operations. Design sequence diagrams: in design, one per system operation, to decide which object does what (GRASP). They are also used to document existing code (reverse engineering). **When not to:** to show a whole business process with many people and parallel work (activity diagram), or all possible lives of one object (state machine).

**Sagarmatha Mart example.** Figure A.13 is a design sequence diagram for `MakePayment(amount)` with a cash or wallet payment.

```mermaid
%% caption: Figure A.13 — Design sequence diagram for MakePayment, cash or wallet
sequenceDiagram
  participant UI as :CashierScreen
  participant R as :Register
  participant S as :Sale
  participant Q as :QuickPayAdapter
  participant PAS as Payment Authorization Service
  UI->>+R: MakePayment(amount)
  R->>+S: MakePayment(amount)
  alt cash
    create participant C as :CashPayment
    S->>C: create(amount)
  else wallet
    S->>+Q: Pay(amount, phone)
    Q-)PAS: payment request
    PAS--)Q: approved
    Q-->>-S: approved
    create participant W as :WalletPayment
    S->>W: create(amount)
  end
  S->>S: balance = GetBalance()
  S-->>-R: balance
  R-->>-UI: balance
```

Read Figure A.13 from the top. The screen calls `Register`, which forwards to `Sale` (thin activation bars show who is busy). The `alt` frame has two operands: for cash, the sale creates a `CashPayment`; for a wallet, it calls the adapter, which sends an **asynchronous** request (open arrowhead) to the outside service and later receives an asynchronous reply. The lifelines of the new payment objects start lower down, at the moment they are created. Then the sale calls itself (`GetBalance`) and the replies (dashed) return the change.

Mermaid limits: it draws create messages as solid arrows (real UML: dashed with an open head), and it draws replies with a filled head; the open head in the table is the more common style. The guards `[cash]` and `[wallet]` sit at the top of each operand, as in UML. Mermaid has no `ref` frame; Unit 4 uses a note to stand for it. The SSD version of this operation is a single arrow `MakePayment(amount)` from the Cashier to `:System` (Figure 3.11).

**Common mistakes**

- Drawing internal objects (`:Sale`) on an SSD. An SSD has only actors and `:System` (plus outside systems).
- Drawing a reply with a solid line. A reply is a **dashed** line (an open head is the usual style; UML also allows a filled head); a solid line with a filled head is a call.
- Forgetting that time runs **down**. Messages lower on the page happen later; horizontal position has no time meaning.

**Where in the notes.** Unit 1, topic 1.2 (Figure 1.7, object interaction); Unit 3, topic 3.5 (SSDs, Figures 3.11–3.13); Unit 3, topic 3.6 (Figure 3.16, the black box opened); Unit 4, topic 4.6 (notation table, Figure 4.17, and the 'Combined fragments' subsection); Unit 5, topic 5.2 (Figures 5.5–5.7, code from sequence diagrams); Unit 5, topics 5.3–5.4 (Figure 5.11 reverse engineered; Figure 5.14, `break` for an exception).

## A.12 Communication diagram

**Meaning.** A communication diagram shows the **same messages** as a sequence diagram, but the objects are placed **anywhere** on the page, joined by **links**, and the order is given by **sequence numbers**. It answers: *Which objects work together, along which links, and in what (numbered) order?* It is **dynamic**. In UML 1 it was called the *collaboration diagram*.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Object | ![Object](notation/cm_object.png){width=1.55in} | Rectangle `name : Class` (name not underlined in UML 2) | A participant |
| Link | ![Link](notation/cm_link.png){width=1.55in} | Plain solid line between two objects | A path along which messages flow (needs visibility) |
| Message | ![Message](notation/cm_message.png){width=1.55in} | Small arrow **beside** the link, with number and name: `1: MakeLineItem(desc, qty)` | A message along that link |
| First message | ![First message](notation/cm_first.png){width=1.55in} | Often unnumbered, from an actor or the UI | Starts the interaction |
| Sequence number | ![Sequence number](notation/cm_seq.png){width=1.55in} | `1`, `2`, `3` at the top level | Order of messages |
| Nested (decimal) number | ![Nested (decimal) number](notation/cm_nested.png){width=1.55in} | `1.1`, `1.2`, `1.1.1` | Messages sent while handling message 1, then 1.1 |
| Condition | ![Condition](notation/cm_cond.png){width=1.55in} | `1 [found]: MakeLineItem(...)` | Sent only if the guard is true |
| Alternative paths | ![Alternative paths](notation/cm_alt.png){width=1.55in} | `1a [cash]:`, `1b [wallet]:` | Mutually exclusive branches (Larman's convention; the guards make them exclusive, and in UML 2.5 a letter alone means concurrent threads) |
| Iteration | ![Iteration](notation/cm_iter.png){width=1.55in} | `*` after the number: `1 *[i = 1..n]: GetSubtotal()` | Repeated message |
| Parallel iteration | ![Parallel iteration](notation/cm_pariter.png){width=1.55in} | `*` followed by two vertical bars after the number | Repeats that run in parallel |
| Self link | ![Self link](notation/cm_self.png){width=1.55in} | Loop line from an object to itself | Message to self |
| Create | ![Create](notation/cm_create.png){width=1.55in} | Message labelled `create(...)`, optionally new object marked {new} | A new object |

**When to use.** For quick whiteboard design sessions, when space is tight, and when you want to see **who is linked to whom** (which tells you the visibility each object needs). **When not to:** when the time order must be read at a glance, or when you need frames (`alt`, `loop`, `par`); a sequence diagram is clearer for those.

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.14 — Communication diagram for EndSale (approximation: message arrows are drawn on the links)
flowchart LR
  UI[":CashierScreen"] -- "EndSale()" --> R[":Register"]
  R -- "1: BecomeComplete()<br/>2: t = GetTotal()" --> S[":Sale"]
  S -- "2.1 *[each line]: st = GetSubtotal()" --> L[":SalesLineItem"]
  L -- "2.1.1: pr = Price" --> D[":ProductDescription"]
```

Read Figure A.14 by numbers only. `EndSale()` arrives unnumbered. While handling it, `Register` sends **1** (`BecomeComplete`) and then **2** (`GetTotal`) along the same link to `Sale`. While handling 2, `Sale` sends **2.1** to each line item (the `*` marks the repeat); inside each 2.1, the line asks its description for the price (**2.1.1**). In real UML the link is a plain line and each message is a short arrow drawn beside it; Mermaid puts the message on the line itself.

**Common mistakes**

- Reading order from the layout. Position means nothing; only the numbers give order.
- Flat numbering (1, 2, 3, 4) for nested calls. A call made inside message 2 is 2.1, not 3.
- Drawing a message where there is no link. Every message needs a link, and every link needs a way for the sender to see the receiver (visibility, Unit 4 topic 4.3).

**Where in the notes.** Unit 4, topic 4.6 (notation, Figures 4.18 and 4.19, comparison with sequence diagrams); Unit 4, topic 4.3 (links and visibility).

## A.13 Interaction overview diagram

**Meaning.** An interaction overview diagram is an **activity diagram whose nodes are interactions**. Each node is either an inline small sequence diagram (`sd` frame) or a reference to one (`ref` frame). It answers: *How do several interactions fit together into one larger flow?* It is **dynamic**. It is one of the rarer diagrams.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Initial, final, decision, merge, fork, join | ![Initial, final, decision, merge, fork, join](notation/io_controls.png){width=1.55in} | As in an activity diagram (A.9) | Control flow between interactions |
| Interaction use | ![Interaction use](notation/io_ref.png){width=1.55in} | Frame with `ref` and the name of a sequence diagram | "Run that interaction here" |
| Inline interaction | ![Inline interaction](notation/io_inline.png){width=1.55in} | Frame with `sd Name` containing a small sequence diagram | An interaction drawn in place |
| Control flow | ![Control flow](notation/io_flow.png){width=1.55in} | Arrow between frames | Then |
| Guards | ![Guards](notation/io_guards.png){width=1.55in} | `[ ]` on flows leaving a decision | Which interaction comes next |

**When to use.** To give an overview of a long use case made of several system operations, each already drawn as its own sequence diagram. **When not to:** for a single operation (draw the sequence diagram), or when the steps are not interactions (draw a plain activity diagram).

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.15 — Interaction overview of Process Sale (approximation: boxes stand for ref and sd frames)
flowchart TB
  S(( )):::start --> A["ref MakeNewSale"]
  A --> M{ }
  M --> B["ref EnterItem (Figure 4.17)"]
  B --> D{ }
  D -- "[more items]" --> M
  D -- "[no more items]" --> C
  subgraph C["sd EndSale"]
    C1[":Register → :Sale : BecomeComplete()"]
  end
  C --> P{ }
  P -- "[cash]" --> PC["ref MakePayment (cash)"]
  P -- "[card or wallet]" --> PW["ref MakePayment (card or wallet)"]
  PC --> MM{ }
  PW --> MM
  MM --> E((( ))):::stop
  classDef start fill:#000,stroke:#000
  classDef stop fill:#000,stroke:#000,stroke-width:4px
```

In real UML each box in Figure A.15 is a frame with `ref` (or `sd`) in a pentagon in its top-left corner, and the `sd EndSale` frame would contain a small real sequence diagram with lifelines. The diamonds and arrows mean exactly what they mean in an activity diagram.

**Common mistakes**

- Putting single actions ("Scan item") in the nodes. Each node must be an interaction (`ref` or `sd`).
- Repeating whole sequence diagrams inside it. Use `ref` and keep the overview small.

**Where in the notes.** Unit 2, topic 2.3 (table of fourteen diagrams; advanced). It combines Unit 3, topic 3.4 (activity notation) with the `ref` frame (an interaction use) in Unit 4, topic 4.6, 'Combined fragments'.

## A.14 Timing diagram

**Meaning.** A timing diagram shows how the **state of one or more objects changes along a time axis**, with exact times or durations. Time runs **left to right**. It answers: *When exactly does each object change state, and how long may it stay there?* It is **dynamic**. It is mostly used for devices and real-time systems.

**Key notation**

| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Lifeline | ![Lifeline](notation/tm_lifeline.png){width=1.55in} | Horizontal band with the object's name on the left | One object |
| State or condition list | ![State or condition list](notation/tm_states.png){width=1.55in} | State names written on the left, one level each | The possible states |
| State timeline | ![State timeline](notation/tm_timeline.png){width=1.55in} | Line that steps up or down between levels as time passes | Which state the object is in at each moment |
| Value lifeline (compact form) | ![Value lifeline (compact form)](notation/tm_value.png){width=1.55in} | Band with hexagon-like crossings, value written inside | Same, shorter |
| Time axis | ![Time axis](notation/tm_axis.png){width=1.55in} | Scale along the bottom: `0 10 20 30 s` | Time |
| Duration constraint | ![Duration constraint](notation/tm_duration.png){width=1.55in} | `{0..30 s}` with a bracket between two points | How long something may take |
| Time observation | ![Time observation](notation/tm_observation.png){width=1.55in} | `t = now` | Names a moment |
| Time constraint | ![Time constraint](notation/tm_constraint.png){width=1.55in} | `{t .. t + 30 s}` | An event must happen in this window |
| Message | ![Message](notation/tm_message.png){width=1.55in} | Arrow between lifelines | One object triggers a change in another |

**When to use.** When exact timing matters: a card terminal must get a reply within 30 seconds; a scanner must be ready within 2 seconds of switching on. **When not to:** for business logic where only the order matters (use a sequence or state machine diagram).

**Sagarmatha Mart example.**

```mermaid
%% caption: Figure A.16 — Timing of a card payment and the card terminal (approximation: a Gantt chart stands for state timelines)
gantt
  title Card payment over time (seconds)
  dateFormat X
  axisFormat %S s
  section :CardPayment
  Created          : t1, 0, 6s
  Authorizing (max 30 s) : t2, after t1, 8s
  Approved         : t3, after t2, 6s
  section :CardTerminal
  Idle             : t4, 0, 1s
  WaitingForCard   : t5, after t4, 5s
  Processing       : t6, after t5, 8s
  ShowResult       : t7, after t6, 6s
```

A real timing diagram draws each lifeline as a line that steps between state levels (`Created`, `Authorizing`, `Approved`) listed on the left, with arrows for messages between the two lifelines and a duration constraint `{0..30 s}` on the `Authorizing` period. Figure A.16 uses Mermaid's Gantt chart, which shows each state as a bar on the time axis instead. The times are invented for the example; the 30-second limit is the time-out described under Figure A.11.

**Common mistakes**

- Drawing time downwards. In a timing diagram time runs **left to right**.
- Using it for ordinary business flows. If exact times do not matter, a state machine or sequence diagram is better.

**Where in the notes.** Unit 2, topic 2.3 (table of fourteen diagrams; advanced: "card reader timeout after 30 seconds"). The states come from Unit 4's CardPayment state machine (Figure 4.16).

## A.15 Quick summary

| Diagram | Static or dynamic | Question it answers | Main mart example | Taught in |
|---|---|---|---|---|
| Class (domain model) | Static | Which concepts and associations does the shop have? | Sale ◆— SalesLineItem | Unit 3 (3.2–3.3) |
| Class (DCD) | Static | Which software classes, methods and references? | Register → Sale : currentSale | Units 3.6, 4, 5.2 |
| Object | Static | What is in memory now? | sale1043 with three lines | Unit 2 (2.3) |
| Package | Static | How is the model grouped? | UI, Domain, Technical Services | Units 1, 2, 4 |
| Component | Static | Which replaceable parts and interfaces? | Sales requires ITaxCalculatorAdapter | Unit 4 (4.7) |
| Deployment | Static | What runs on which machine? | SagarmathaPos.exe on each counter PC | Unit 4 (4.7) |
| Composite structure | Static | What is inside one class? | Register with scanner, printer, display | Unit 2 (table) |
| Profile | Static | Which stereotypes extend UML? | «posDevice» | Unit 2 (2.2, table) |
| Use case | Dynamic (no order) | Who uses the system for what? | Cashier — Process Sale | Unit 2 (2.3–2.4), Unit 3 |
| Activity | Dynamic | What are the steps and who does them? | Reorder Stock, paying at the counter | Unit 3 (3.4) |
| State machine | Dynamic | Which states does one object pass through? | Sale: EnteringItems → AwaitingPayment → Paid | Unit 4 (4.5) |
| Sequence / SSD | Dynamic | Who sends which message, in time order? | EnterItem; SSD for Process Sale | Units 3 (3.5–3.6), 4 (4.6), 5 |
| Communication | Dynamic | Which objects are linked, numbered messages? | EndSale with 1, 2, 2.1, 2.1.1 | Unit 4 (4.6) |
| Interaction overview | Dynamic | How do interactions fit into a flow? | Process Sale as ref frames | Unit 2 (table) |
| Timing | Dynamic | When exactly does each state change? | CardPayment within 30 s | Unit 2 (table) |

## A.16 Self-check: draw it from memory

**Q1.** Draw the `Sales` component that needs a tax service and the `TaxAdapters` component that offers it, joined correctly.

*Answer.* Two rectangles marked «component». `TaxAdapters` has a **lollipop** (a line ending in a full circle) labelled `ITaxCalculatorAdapter`: the provided interface. `Sales` has a **socket** (a line ending in a half-circle): the required interface. The ball sits inside the socket; this is the assembly connector (A.4).

**Q2.** Draw a flow final node and an activity final node, and say when each is used.

*Answer.* Flow final: a circle with an **X** inside; only that one flow ends, other flows go on (the pole-display flow in Figure A.11). Activity final: a filled circle inside a ring (bull's-eye); the whole activity ends and every other flow stops (A.9).

**Q3.** In a communication diagram, message 2 is `t = GetTotal()` sent to `:Sale`. Write the label of the message `:Sale` sends to each of its line items to get the subtotal.

*Answer.* `2.1 *[each line]: st = GetSubtotal()`. The `2.1` shows it is nested inside message 2; the `*` shows it repeats (Figure A.14).

**Q4.** Which arrow joins a stereotype to the metaclass it extends in a profile diagram, and how is it different from generalization?

*Answer.* The **extension** arrow: a solid line with a **filled** (black) triangle at the metaclass. Generalization also uses a solid line, but its triangle is **hollow** (A.7).
