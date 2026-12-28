# Unit 3: Object Oriented Analysis

## Learning objectives
By the end of this unit you will be able to:

1. Define a model, classify models by type, and explain why software teams build them. *(Understand)*
2. Identify the conceptual classes in a use-case text, using the category list and noun-phrase identification, and decide when a description class is needed. *(Apply)*
3. Refine a domain model with associations, multiplicities, attributes, generalization and composition, following Larman's guidelines. *(Apply)*
4. Find and correct common errors in a domain model, such as software classes, operations and foreign-key attributes. *(Evaluate)*
5. Draw a UML activity diagram with partitions, decisions, forks and joins for a business process. *(Apply)*
6. Draw a system sequence diagram for a use-case scenario and name its system operations at the level of intent. *(Apply)*
7. Explain how a use case is realized, tracing it from the use case to sequence diagrams and to the classes of a class diagram. *(Analyze)*
8. Build a complete analysis model (domain model, activity diagram and SSD) for a small new system. *(Create)*

## Before you start
- What OOA is and how it differs from OOD and OOP, and the Sagarmatha Mart POS case study with its classes (Unit 1).
- Use cases, actors and the use case diagram, and the basic UML notation for classes, associations, generalization and sequence diagrams (Unit 2).
- The phases of the Unified Process (inception, elaboration, construction, transition) and the idea of iterations (Unit 2).
- Entities, attributes, relationships and keys in an ER diagram (DBMS course).

::: check
1. Name the four phases of the Unified Process. In which phase does most of the domain modeling for the core use cases happen?
2. In a use case diagram, what is an actor? Give two actors of the Sagarmatha Mart POS.
3. A UML class box usually has three compartments. What goes in each?
:::

## The big picture
A project team now sits with Sagarmatha Mart's owner, cashiers and store manager (Unit 1), armed with UML (Unit 2). They hear words like "bill", "item", "scheme price", "counter", "eSewa" and "return slip". Before anyone designs a class or writes C#, the team must turn this talk into a clear, shared picture of the problem. That is **object-oriented analysis (OOA)**: describing the problem domain and what the system must do, without deciding yet how the software will do it.

This unit follows the order a team works in: what a model is (3.1); the **domain model** of the shop's concepts (3.2), refined with associations, attributes and kinds (3.3); the **activity diagram** for business processes (3.4); the **system sequence diagram** for what enters and leaves the system (3.5); and **use-case realization**, which links analysis to design (3.6). We follow Craig Larman's approach, because the case study is his.

```mermaid
%% caption: Figure 3.1 — Concept map of Unit 3
flowchart LR
  UC[Use cases, Unit 2] --> DM[3.2 Domain model]
  DM --> RF[3.3 Associations, attributes, kinds]
  UC --> AD[3.4 Activity diagrams]
  UC --> SSD[3.5 System sequence diagrams]
  RF --> R[3.6 Use-case realization]
  SSD --> R
  R --> OOD[Unit 4 design]
  M[3.1 What is a model] -.-> DM
  M -.-> AD
  M -.-> SSD
```

Figure 3.1 shows the flow. Use cases (from Unit 2) are the input. The domain model, activity diagrams and SSDs are analysis models built from them. Use-case realization joins analysis to the design work of Unit 4.

## 3.1 Introduction to model building (defining model, types of model, importance of model building)
A family in Bhaktapur wants to build a four-story house. Nobody starts by laying bricks. The engineer first draws a floor plan, a front view, a wiring plan and a plumbing plan. Each drawing shows one side of the same house and leaves out the rest. Why do builders spend weeks on paper before spending lakhs of rupees on cement? Software teams ask the same question, and the answer is the idea of a **model**.

::: definition
A **model** is a simplification of reality: a description of a system, made for a purpose, that keeps the details that matter for that purpose and leaves out the rest.

**Model building (modeling)** is the activity of creating models to understand, communicate, specify or document a system, before or while it is built.
:::

In plain words: a model is a useful picture or description of something, simpler than the thing itself. A map of Kathmandu is a model of the city. It leaves out the color of every house, but it is exactly what you need to find Asan Tole. In Unit 1 you met **abstraction**, keeping only what matters for a purpose. A model is abstraction written down.

### Defining a model
Every model has a **subject** (the thing it describes: the shop, the POS software), a **purpose** (the question it answers: "which concepts does the shop deal with?") and a **notation** (UML, text, a table, a formula, a mock-up). A model is good when it answers its question correctly with the least detail.

### Types of model
Models can be grouped in several ways. You need to know three groupings.

**1. By the aspect of the system they show.** James Rumbaugh's Object Modeling Technique (OMT), one of the methods that UML grew from, used three models of every system: the object, dynamic and functional models. The same three aspects still organize UML diagrams. In OMT the functional model was drawn with data-flow diagrams; in UML that role is taken mainly by use cases.

| Type | Question it answers | Shows | UML / OOA examples |
|---|---|---|---|
| **Structural (static) model** | What things exist and how are they related? | Concepts or classes, attributes, relationships; things that do not change with time | Domain model, class diagram, object diagram |
| **Behavioral (dynamic) model** | What happens, in what order, and how do things change? | Events, messages, states, flows of activity over time | Activity diagram, sequence diagram (including SSD), state diagram |
| **Functional model (in UML: use case model)** | What does the system do for its users? | Functions or goals from the user's point of view | Use case diagram and use case text |

**2. By level of abstraction (how close to the code).** The same idea, "sale", can be modeled at three levels:

- A **conceptual (analysis) model** describes the *real world*: the sale at the counter. No software. The domain model is one.
- A **design (specification) model** describes *software objects* and their responsibilities, independent of one language: a `Sale` class with an operation `GetTotal()`. Unit 4 builds this.
- An **implementation model** describes the actual *code and its parts*: the C# class `Sale` in `Sale.cs`, compiled into an assembly. Unit 5 works here.

**3. By form.** A model can be a **physical** model (a scale model of a building, a paper mock-up of a screen), a **graphical** model (a diagram), a **textual** model (a use case written as numbered steps) or a **mathematical** model (VAT = 13% of the subtotal). OOAD mostly uses graphical and textual models.

```mermaid
%% caption: Figure 3.2 — Three ways to classify models
flowchart TB
  M[Models] --> A[By aspect]
  M --> L[By abstraction level]
  M --> F[By form]
  A --> A1[Structural: domain model, class diagram]
  A --> A2[Behavioral: activity, sequence, state]
  A --> A3[Functional: use cases]
  L --> L1[Conceptual: real world]
  L --> L2[Design: software objects]
  L --> L3[Implementation: code]
  F --> F1[Physical, graphical, textual, mathematical]
```

The three groupings in Figure 3.2 are independent. A domain model, for example, is *structural*, *conceptual* and *graphical* at the same time.

### Models in the Unified Process
In the Unified Process (Unit 2) models are **artifacts** (work products). This unit builds the **domain model** and **activity diagrams** (business modeling discipline) and the **system sequence diagrams** and **glossary** of the use-case model (requirements); each elaboration iteration adds a little to each.

### Why build models? The importance of modeling
*The Unified Modeling Language User Guide* (Booch, Rumbaugh and Jacobson) gives the main reason in one line: we build models so that we can better understand the system we are developing. It names four aims. Models help us to:

1. **Visualize** a system as it is or as we want it to be. A picture of twelve classes is easier to grasp than twelve pages of text.
2. **Specify** the structure or behavior of a system precisely, so there is less room for misunderstanding.
3. **Construct** the system: a model is a template that guides coding (Units 4 and 5).
4. **Document** the decisions made, for new team members and for maintenance years later.

The same book gives four principles of modeling. Each is a lesson for this unit:

| Principle | What it means for Sagarmatha Mart |
|---|---|
| The choice of what models to create has a great influence on how a problem is attacked and how a solution is shaped. | Model the shop by its concepts (sales, products) and you get an OO solution; model it by its data tables and you get a database-centered one. |
| Every model may be expressed at different levels of precision. | The owner needs a rough picture; the programmer needs exact multiplicities. |
| The best models are connected to reality. | Names in the domain model are the shop's real words ("Sale", not "Transaction_Record_T"). |
| No single model is sufficient. | You need a domain model *and* activity diagrams *and* SSDs, each showing one side. |

Models also help to **manage complexity** (look at one aspect at a time), give the shop and the developers a **shared vocabulary**, and **find errors early**: a missing concept found on a whiteboard costs minutes, but found after the database is built it costs weeks.

::: {.example title="Choosing models for Sagarmatha Mart"}
The project team has one week of the first elaboration iteration, for the use case Process Sale. The owner asks: "What will you give me?" Decide which models to build and why.

1. **List the questions the team must answer.** (a) Which concepts does a sale involve, and how are they related? (b) How does the whole checkout process run, including people outside the software? (c) Exactly what does the cashier tell the system, and what does the system answer?
2. **Match each question to a model type.** (a) is about *things and relationships*: a structural, conceptual model, so a **domain model**. (b) is about a *process with several people*: a behavioral model, so an **activity diagram** with partitions. (c) is about *events crossing the system boundary*: a behavioral model, so a **system sequence diagram**.
3. **Choose the level of abstraction.** This is analysis, so all three are conceptual: no software classes, no screens, no database tables yet.
4. **Choose the precision.** For the owner, a whiteboard version is enough. For the programmers, add multiplicities and the names of system operations.
5. **Check.** Three questions, three models: no single model is sufficient.
:::

::: misconception
**"A model is just a diagram."** Diagrams are the usual notation, so this is tempting. But a use case written as text is a model, and a diagram with no clear purpose is not a useful model. The *purpose* and the *simplification* make it a model.

**"A good model shows everything."** The opposite is true. A model that shows every detail is as hard to understand as the real system. A good model leaves out everything that does not help answer its question.
:::

::: keyidea
A model is a purposeful simplification of reality; you build several small models, each showing one aspect, to understand and communicate a system before and while you build it.
:::

::: check
1. A domain model is described as "structural, conceptual and graphical". Explain what each of the three words says about it.
2. The owner of a pharmacy says: "Just show me one big diagram with everything in it." Using one principle of modeling, explain why the team should refuse.
3. Classify each as a structural, behavioral or functional model: (a) a diagram of the order in which a cashier and a bank exchange messages, (b) the list of goals "Process Sale, Handle Returns, Manage Inventory", (c) a diagram showing that a sale contains line items.
:::

## 3.2 Domain models (finding conceptual classes and description of classes, finding conceptual class)
A new cashier joins Sagarmatha Mart. On the first day they hear: "Scan the item, check the description comes up, end the sale, take the payment, give the receipt." To work well they must learn the shop's vocabulary: what is a *sale*, an *item*, a *line item*, a *product description*? The development team must learn exactly the same vocabulary, or the software will use the shop's words wrongly. How do you capture this vocabulary in a form both groups can read?

::: definition
A **domain model** is a visual representation of the **conceptual classes** (real-situation objects) in a domain, and of their associations and attributes. In UML it is drawn as a class diagram with **no operations**. Larman calls it a *visual dictionary* of the domain.

A **conceptual class** is an idea, thing or object in the problem domain. It has a **symbol** (the word or picture that names it), an **intension** (its definition) and an **extension** (the set of real examples it describes).
:::

In plain words: the domain model is a picture of the *words* and *things* of the business, and how they connect. It is not a picture of software. A `Sale` box in a domain model means a real sale at the counter, not a C# class.

For the conceptual class Sale: the *symbol* is the word "Sale"; the *intension* is "a business event in which a customer buys goods at a register at a date and time"; the *extension* is all the real sales, such as sale number 1043 at counter 2 this morning.

### What a domain model contains, and what it does not
A domain model shows **conceptual classes** (Sale, Register), **associations** between them (a Sale is *paid by* a Payment) and **attributes** (a Sale has a date and time). It does **not** show **software artifacts** (a window, a database, a `SaleController` class) unless the domain is itself about software, or **operations** such as `GetTotal()`: responsibilities are given to software objects in design (Unit 4).

Why keep software out? Because analysis studies the *problem*. If the domain model already contains `SaleDAO` and `ReceiptForm`, the team has jumped to design and may never ask the owner what a sale really is.

### Why build a domain model? The representational gap
In design (Unit 4) the team will create software classes. Where do their names and ideas come from? From the domain model. If the shop says "sale" and the domain model has `Sale`, the design can also have a software class `Sale`. Larman calls this a **low representational gap (LRG)**: a small distance between how people think about the domain and how the software is organized, so a reader who knows the shop already knows the main classes.

```mermaid
%% caption: Figure 3.3 — The domain model inspires the names of software classes
flowchart LR
  subgraph D[Domain model: real world]
    direction TB
    DS[Sale concept]
  end
  subgraph S[Design model: software]
    direction TB
    SS[Sale class with methods]
  end
  subgraph C[Code]
    direction TB
    CS[C# class Sale]
  end
  D -- inspires --> S -- written as --> C
```

### Finding conceptual classes
Larman gives three strategies. Teams use all three together.

1. **Reuse or modify existing models.** Retail, banking, hotels and many other domains have published domain models. A team that has built a POS before starts from its old model. This is the best source when it exists.
2. **Use a category list.** Go through a list of common kinds of concepts and ask "does our domain have one of these?".
3. **Identify noun phrases.** Read the use case text and pick out the nouns and noun phrases as candidates. This is also called *linguistic analysis*.

### Strategy 2: the conceptual class category list
The categories below are adapted from Larman's list for a business information system. The examples are from Sagarmatha Mart.

| Conceptual class category | Sagarmatha Mart examples |
|---|---|
| Business transactions (usually most important: they involve money) | Sale, Payment |
| Transaction line items | SalesLineItem |
| Product or service related to a transaction or line item | Item |
| Where is the transaction recorded? | Register |
| Roles of people or organizations related to the transaction; actors in the use case | Cashier, Customer, Store |
| Place of transaction; place of service | Store |
| Noteworthy events, often with a time or place we need to remember | Sale, Payment |
| Physical objects | Item, Register |
| Descriptions of things | ProductDescription |
| Catalogs | ProductCatalog |
| Containers of things (physical or information) | Store, ProductCatalog |
| Things in a container | Item, ProductDescription |
| Other collaborating systems | PaymentAuthorizationService (the bank or wallet company), AccountingSystem, InventorySystem |
| Records of finance, work, contracts, legal matters | Receipt, Ledger |
| Financial instruments | Cash, Card |
| Schedules, manuals, documents regularly referred to | DailyPriceChangeList |

A class may fit several categories (Sale is both a transaction and a noteworthy event); that is fine.

### Strategy 3: noun-phrase identification
Noun phrases are taken from the **use case text**, so first a few terms that the rest of this unit uses.

::: definition
**Use case text** is the written story of a use case. It may be **brief** (one short paragraph of the usual path), **casual** (a few informal paragraphs covering several paths) or **fully dressed** (every step and variation in detail, in sections such as preconditions, main success scenario and extensions).

A **scenario** (use case instance) is one particular path through a use case. The **main success scenario** is the typical "happy path" in which everything goes right. **Alternative scenarios** (extensions) are the other paths, such as payment by card or an unknown item ID.
:::

Here is the main success scenario of Process Sale, as a fully dressed use case writes it. Candidate noun phrases are in **bold**.

1. **Customer** arrives at the **POS checkout** with **goods** to purchase.
2. **Cashier** starts a new **sale**.
3. Cashier enters the **item identifier**.
4. System records the **sale line item** and presents the **item description**, **price** and running **total**. Cashier repeats steps 3–4 until all items are entered.
5. System presents the total with **taxes** calculated.
6. Cashier tells Customer the total, and asks for **payment**.
7. Customer pays and System handles the payment.
8. System logs the completed sale and sends sale and payment information to the external **accounting system** and **inventory system**.
9. System presents the **receipt**.
10. Customer leaves with the receipt and goods.

Now decide, for each candidate, whether it is a conceptual class, an attribute of some class, a synonym, or out of scope.

| Noun phrase | Decision | Reason |
|---|---|---|
| Customer | Conceptual class | A role of a person in the transaction. |
| POS checkout | Conceptual class **Register** | Synonym: the shop's staff call the checkout counter the register. Choose one name. |
| goods | Conceptual class **Item** | Physical objects being bought. "Goods" and "item" mean the same thing here. |
| Cashier | Conceptual class | A role (also an actor). |
| sale | Conceptual class **Sale** | A business transaction and a noteworthy event. |
| item identifier | Attribute (itemID) | A simple code, a number or text in the real world. |
| sale line item | Conceptual class **SalesLineItem** | A transaction line item: "Biscuits × 2". |
| item description | Conceptual class **ProductDescription** (and an attribute *description* of it) | The information about a kind of product. See "Description classes" below. |
| price | Attribute (of ProductDescription) | A money amount. |
| total | Attribute (of Sale, derived) | Can be calculated from the line items. |
| taxes | Not a class (calculated) | VAT is 13% of the subtotal; nothing to remember separately in iteration 1. |
| payment | Conceptual class **Payment** | A business transaction. |
| accounting system | Conceptual class (external system) **AccountingSystem** | Another collaborating system. |
| inventory system | Conceptual class (external system) **InventorySystem** | Another collaborating system. |
| receipt | Usually **left out** in iteration 1 | A report of information already in Sale and Payment. Add it later if, for example, Handle Returns needs the receipt as proof. |

The category list adds two classes the text never names: **Store** (place of the transaction) and **ProductCatalog** (where descriptions are kept, needed to look up an item ID).

::: {.interactive file="noun-phrase-finder.html"}
Before you open the page, cover the table above and decide for yourself: are *item identifier*, *price* and *receipt* conceptual classes, attributes or out of scope? Then click each noun phrase in the Process Sale text, mark it, and press **Check**. Which of your decisions differ from the key, and what reason does the page give?
:::

Noun-phrase identification is quick but **mechanical**: words are ambiguous ("item" may mean a tin of oil or a line on the bill), synonyms hide duplicates (checkout, register, counter), some nouns are attributes (price), and some concepts are never named (Store). Use it together with the category list.

### Attribute or conceptual class?
The most common mistake is making a real concept into an attribute. Larman's rule of thumb: if you do not think of X as a number or text in the real world, X is probably a conceptual class, not an attribute.

A *price* is a number: attribute. A *store* is a building with staff and registers, not a number or text: conceptual class. So a Sale should be associated with a Store, not have an attribute `store : Text`.

### Description classes
Consider the shop's products. Sagarmatha Mart sells many tins of the same cooking oil. Should the price and the description sit in each physical tin (the `Item`)?

::: definition
A **description class** contains information that describes something else. For example, **ProductDescription** records the price, picture and text description of a *kind* of product, whereas **Item** represents one physical thing on the shelf.
:::

Suppose there is no `ProductDescription`, and each `Item` has `description`, `price` and `itemID`. Then:

1. Every tin of oil repeats the same description and price: **redundant data**, and a price change must be made on hundreds of objects.
2. When the last tin is sold, its `Item` disappears, and with it the only record of the price. The cashier scans a new delivery tomorrow and the system no longer knows what "1004" is: **information is lost**.

```mermaid
%% caption: Figure 3.4 — Without and with a description class
classDiagram
  direction LR
  class ItemWithoutDescription {
    description : Text
    price : Money
    serialNumber : Text
    itemID : ItemID
  }
  class ProductDescription {
    description : Text
    price : Money
    itemID : ItemID
  }
  class Item {
    serialNumber : Text
  }
  ProductDescription "1" -- "*" Item : Describes
```

At the top of Figure 3.4, every item carries all the data. At the bottom, one `ProductDescription` holds the shared information and *describes* many `Item`s. When the shelf is empty, the description stays.

Larman gives three situations where you need a description class:

- There must be information about an item or service, **independent of whether any instances exist now** (the price of oil when none is in stock).
- Deleting the instances would **lose information** that must be kept.
- It **reduces redundant** or duplicated information.

The same idea appears in many domains. A bus company in Pokhara has a `RouteDescription` ("Pokhara–Kathmandu, 7 hours, NPR 1200") and many `BusTrip`s on that route on different days. A college has a `CourseDescription` (BCA371CO, 3 credits) and many `CourseOffering`s, one per semester.

### Drawing the first domain model
Putting the strategies together, the first-iteration domain model for Process Sale contains the classes in Figure 3.5. At this step we draw only the class boxes; 3.3 adds associations and attributes.

```mermaid
%% caption: Figure 3.5 — Conceptual classes for Process Sale and where each was found
flowchart LR
  subgraph T[Named in the use case text]
    direction TB
    T1[Customer] ~~~ T2[Cashier] ~~~ T3[Register] ~~~ T4[Item]
    T5[Sale] ~~~ T6[SalesLineItem] ~~~ T7[ProductDescription] ~~~ T8[Payment]
  end
  subgraph K[Added from the category list]
    direction TB
    K1[Store] ~~~ K2[ProductCatalog]
  end
  T ~~~ K
```

Figure 3.5 lists the ten conceptual classes of the first iteration. Eight come from the noun phrases; Store and ProductCatalog come from the category list. (The external AccountingSystem and InventorySystem are also concepts. We leave them out of the first domain model to keep it small, because Process Sale only sends them data; they appear again in the SSD of 3.5.)

::: {.example title="Finding conceptual classes for Manage Inventory"}
Sagarmatha Mart adds a use case. *"The store manager checks the stock of each product against its reorder level. For each product that is low, the manager adds an order line to a purchase order for the supplier who supplies that product. The manager sends the purchase order. When the delivery arrives, the manager records the goods received, and the system increases the stock."*

1. **Pick the noun phrases.** store manager, stock, product, reorder level, order line, purchase order, supplier, delivery, goods received, system.
2. **Remove the system itself and pure numbers.** "System" is the POS we are building, not a concept in the domain model. *Stock* (quantity on hand) and *reorder level* are numbers, so they are attributes.
3. **Merge synonyms.** "Product" here means the kind of product, so it is **ProductDescription**, which already exists. "Delivery" and "goods received" are the same event; call it **GoodsReceipt**.
4. **Apply the category list.** PurchaseOrder: transaction; OrderLine: line item; Supplier: organization role; GoodsReceipt: noteworthy event; StoreManager: person role.
5. **Ask the attribute test.** Is a supplier "just a number or text" in the real world? No, it is a company with a name, an address and products. So **Supplier** is a conceptual class, not an attribute `supplierName` of ProductDescription.
6. **Result.** New conceptual classes: StoreManager, Supplier, PurchaseOrder, OrderLine, GoodsReceipt and **StockRecord** (a record of the stock of one product in one store; category: records of work). The stock is per product per store, so `quantityOnHand` and `reorderLevel` belong to StockRecord, not to ProductDescription or Store.
:::

::: {.try title="Conceptual classes for Handle Returns"}
*"A customer comes to the register with goods to return and the receipt. The cashier starts a return and enters the sale number from the receipt. The system finds the original sale. For each returned item the cashier enters the item ID and quantity, and the system shows the refund amount. The cashier ends the return; the system shows the total refund with VAT. If the total refund is above NPR 5,000, a supervisor must approve it. The cashier gives the refund in cash (refunds are always cash) and the system prints a return slip."*

1. Noun phrases (done): customer, register, goods, receipt, cashier, return, sale number, original sale, item ID, quantity, refund amount, total refund, VAT, supervisor, cash, return slip.
2. Existing classes (done): Customer, Register, Item, Cashier, Sale.
3. Your turn: which noun phrases are attributes, and of which class?
4. Your turn: name the new conceptual classes, and say which category of the list each belongs to. Should *receipt* now be a conceptual class? Why?
:::

::: misconception
**"The domain model is a design class diagram, so I can add methods like `CalculateTotal()`."** Both use class boxes, so they look the same. But the domain model is about the *real world*; deciding which object calculates the total is a design decision (Unit 4). A domain model has no operations.

**"Every noun in the use case is a class."** Many nouns are attributes (price, quantity) or synonyms (checkout, register), and some classes are never named (Store). Noun-phrase identification gives *candidates*, not answers.

:::

::: keyidea
A domain model is a visual dictionary of the real-world concepts of a domain: find them with existing models, the category list and noun phrases, and use a description class when information about a kind of thing must outlive the things themselves.
:::

::: check
1. A student adds a class `ReceiptPrinterDriver` and an operation `PrintReceipt()` to the Sagarmatha Mart domain model. Identify two errors and explain each.
2. A cinema in Kathmandu shows the film "Kabaddi" in many shows each week. Which is the description class, and what would go wrong without it?
3. Why might noun-phrase identification miss the conceptual class Store in the Process Sale text, and which strategy catches it?
4. For a mobile recharge app, state the main success scenario in one line, and name two alternative scenarios.
:::

## 3.3 Domain model refinement (finding associations, finding attributes, finding class relationships)
Figure 3.5 is a list of ten boxes. It cannot answer the shop's real questions: which sale was this payment for? Which register captured sale 1043? How many line items can a sale have? A domain model becomes useful when you add the **associations**, **attributes** and **kinds** that connect its classes. This is domain model refinement.

::: definition
An **association** is a relationship between conceptual classes that indicates a meaningful and interesting connection between their instances, which the business needs to remember.

**Multiplicity** is the number of instances of one class that can be associated with one instance of another class, at a particular moment.

An **attribute** is a logical data value of an object, such as a date, a quantity or a price.
:::

In plain words: an association is a line between two boxes meaning "these are connected, and we must remember the connection"; multiplicity says "how many"; an attribute is a simple value that belongs to one object.

### Finding associations
Do not draw a line between every pair of boxes. Larman's guideline is to include an association when **knowledge of the relationship needs to be preserved for some duration** ("need-to-know" associations). That a payment pays for a particular sale must be remembered: if the customer comes back with a complaint, the shop must find the payment for that sale. That the cashier once *looked at* the product catalog need not be remembered.

To find candidates, use the **common associations list** (adapted from Larman):

| Category | Sagarmatha Mart example |
|---|---|
| A is a transaction related to another transaction B | Payment – Sale |
| A is a line item of a transaction B | SalesLineItem – Sale |
| A is a product or service for a transaction (or line item) B | ProductDescription – SalesLineItem |
| A is a role related to a transaction B | Customer – Sale |
| A is a physical or logical part of B | Drawer – Register |
| A is physically or logically contained in B | Register – Store, ProductDescription – ProductCatalog |
| A is a description for B | ProductDescription – Item |
| A is known, logged, recorded, reported or captured in B | Sale – Register |
| A is a member of B | Cashier – Store |
| A is an organizational subunit of B | Department – Store |
| A uses, manages or owns B | Cashier – Register |
| A is next to B | SalesLineItem – SalesLineItem |

### Association notation
In UML an association is a plain line between two classes. Its parts are:

- **Name**: a verb phrase, written *ClassName–VerbPhrase–ClassName* so it reads as a sentence: "Sale *Paid-by* Payment", "Register *Captures* Sale". Larman writes names with hyphens and capitals, such as *Records-sale-of*.
- **Reading direction**: a small filled triangle beside the name, pointing the way to read it. Without it, read left to right or top to bottom.
- **Multiplicity** at each end (below).
- Optional **role names** at each end, saying what part a class plays, such as *buyer* or *seller*.

In a domain model an association is **not** a data flow, a foreign key or a software pointer. It only says "this connection is real and must be remembered". So domain models have **no arrowheads** (navigability is a design decision, Unit 4).

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Name and reading direction | ![Name and reading direction](notation/cls_assoc.png){width=1.55in} | Multiplicity | ![Multiplicity](notation/cls_mult.png){width=1.55in} |
| Role name | ![Role name](notation/cls_role.png){width=1.55in} |   |   |

### Multiplicity
| Notation | Meaning | Example (at one moment) |
|---|---|---|
| `1` | exactly one | each SalesLineItem is in exactly one Sale |
| `0..1` | zero or one | a Sale has zero or one Payment |
| `*` or `0..*` | zero or more | a ProductDescription describes zero or more Items |
| `1..*` | one or more | a Store houses one or more Registers |
| `1..40` | between 1 and 40 | a bus trip carries 1 to 40 passengers |
| `5` | exactly five | a futsal team on the court has exactly 5 players |

Multiplicity is read *across* the association: the number written beside class B tells how many B objects one A object can be linked to.

Larman stresses **"at a particular moment"**. A used car may be sold to many owners over twenty years, but at any one moment it has exactly one owner, so Car–Owner is `1` at the owner end. For Sagarmatha Mart: a sale is *paid by* a payment, but while the cashier is still scanning, the payment does not exist yet. So at that moment the sale has zero payments, and these notes write `0..1`. Larman's book draws Sale–Payment as 1–1, describing a completed sale; either is accepted if the business rule is stated.

Multiplicity also depends on the **business rules** of this domain. If the shop later allows one sale to be paid partly by cash and partly by eSewa, Sale–Payment becomes `1..*`. The domain model records the shop's rules, not universal truths.

### Finding attributes
Include an attribute when the requirements (use cases) suggest or imply a need to **remember** a value. The receipt shows the date and time of the sale, so Sale has `dateTime`. The cashier enters a quantity, so SalesLineItem has `quantity`.

The UML attribute notation is `visibility name : type multiplicity = default {property}`. In a domain model you usually write only `name : type`, and often only the name. A **derived attribute**, one that can be calculated from others, has a slash before its name: `/total : Money` is calculated from the line items.

**Guideline 1: attributes should be simple data types.** Most attribute types should be what you think of as "primitive" values: Boolean, Date (or DateTime), Number, Character, String (Text), Time. Also common are small **data types** whose value is all that matters: Address, Color, PhoneNumber, ItemID, Money.

**Guideline 2: relate conceptual classes with associations, not with attributes.** Do not put a reference to another concept inside a class as an attribute. In particular, do not add **foreign keys**.

```mermaid
%% caption: Figure 3.6 — Wrong: a foreign-key attribute; right: an association
classDiagram
  direction LR
  class CashierWrong {
    name : Text
    currentRegisterNumber : Integer
  }
  class Cashier {
    name : Text
  }
  class Register {
    number : Integer
  }
  Cashier "0..1" -- "0..1" Register : Works-on
```

At the top of Figure 3.6 (the class marked "Wrong"), `currentRegisterNumber` is a foreign key, a database idea from your DBMS course. It hides a real relationship inside a number. At the bottom, the relationship is shown as what it is: an association *Works-on*. The domain model is not a database schema; how to store the link is decided much later.

**Guideline 3: use a data type for a value with parts, rules or units.** A phone number has parts; an item ID has a check digit to validate; money has a currency (NPR 45, not just 45). So `price : Money` is better than `price : Number`. Data types are usually shown as attribute types (`price : Money`); a separate box is allowed but adds clutter.

### The Process Sale domain model
Applying the association list, multiplicity and attribute guidelines gives Figure 3.7.

```mermaid
%% caption: Figure 3.7 — Domain model for Process Sale, first iteration
classDiagram
  class Store {
    name : Text
    address : Address
  }
  class Register {
    number : Integer
  }
  class Sale {
    dateTime : DateTime
    /total : Money
  }
  class SalesLineItem {
    quantity : Integer
  }
  class ProductDescription {
    itemID : ItemID
    description : Text
    price : Money
  }
  class Payment {
    amount : Money
  }
  class Cashier {
    name : Text
  }
  Store "1" -- "1..*" Register : Houses
  Store "1" -- "1" ProductCatalog : Uses
  Store "1" -- "*" Item : Stocks
  ProductCatalog "1" -- "1..*" ProductDescription : Contains
  ProductDescription "1" -- "*" Item : Describes
  Register "1" -- "*" Sale : Captures
  Sale "1" *-- "1..*" SalesLineItem : Contains
  SalesLineItem "*" -- "1" ProductDescription : Records-sale-of
  Sale "1" -- "0..1" Payment : Paid-by
  Customer "1" -- "*" Sale : Initiates
  Cashier "0..1" -- "0..1" Register : Works-on
```

The empty bottom compartment of each box is where operations would go; in a domain model it stays empty. Mermaid cannot draw the reading-direction triangle. Read each association name in the direction of this table:

| Association, read as a sentence | Multiplicity, and why |
|---|---|
| Store *Houses* Register | 1 store has 1..* registers; each register is in exactly 1 store. |
| Store *Uses* ProductCatalog | 1 to 1: one price list for the whole store. |
| Store *Stocks* Item | 1 store has * items on its shelves (zero when empty). |
| ProductCatalog *Contains* ProductDescription | the catalog contains 1..* descriptions; each description is in 1 catalog. |
| ProductDescription *Describes* Item | 1 description describes * items; each item has exactly 1 description. |
| Register *Captures* Sale | a register has captured * sales (completed sales are kept); each sale was captured on exactly 1 register. |
| Sale *Contains* SalesLineItem | 1 sale contains 1..* line items; each line item is in exactly 1 sale. Filled diamond: composition (below). |
| SalesLineItem *Records-sale-of* ProductDescription | each line item is for exactly 1 kind of product; a description can appear on * line items. |
| Sale *Paid-by* Payment | 0..1 payment, because a sale in progress is not paid yet; each payment pays exactly 1 sale. |
| Customer *Initiates* Sale | one customer may make * sales; each sale is initiated by exactly 1 customer. |
| Cashier *Works-on* Register | 0..1 each way: a closed register has no cashier; an off-duty cashier has no register. |

Look at what is **not** there. `Sale` has no attribute `registerNumber`, because the association *Captures* already records that link. `SalesLineItem` has no `price`, because the price is found through *Records-sale-of*. No class has an operation. And Sale–SalesLineItem says `1..*`, following Larman: a recorded sale always has at least one line. You could argue for `0..*` to cover the second after the cashier starts a new sale and before the first scan. Either is acceptable if you can explain it; what matters is that the multiplicity follows a stated business rule.

::: {.example title="Refining the Manage Inventory classes"}
Use the classes found in the 3.2 example (StoreManager, Supplier, PurchaseOrder, OrderLine, GoodsReceipt, ProductDescription, Store). Add associations, multiplicities and attributes.

1. **Transactions and line items first.** A PurchaseOrder is a transaction; an OrderLine is its line item. Association: PurchaseOrder *Contains* OrderLine, `1` to `1..*`. A purchase order with no lines is not sent, so `1..*`.
2. **Line item to product.** Each OrderLine orders exactly one kind of product: OrderLine *Orders* ProductDescription, `*` to `1`. A product appears on many order lines over time, and all are kept, so `*`.
3. **Roles.** PurchaseOrder *Sent-to* Supplier: each order goes to `1` supplier; a supplier receives `*` orders. StoreManager *Approves* PurchaseOrder: `1` manager approves each order.
4. **Related transaction.** GoodsReceipt *Received-for* PurchaseOrder. A big order may come in two deliveries, so each order has `0..*` receipts (zero before the first delivery); each receipt is for exactly `1` order.
5. **Attributes.** PurchaseOrder: `orderDate : Date`; OrderLine: `quantity : Integer`; GoodsReceipt: `dateReceived : Date`; Supplier: `name : Text`, `phone : PhoneNumber`. StockRecord, found in 3.2, has `quantityOnHand : Integer` and `reorderLevel : Integer`, and is linked to ProductDescription (`*` to `1`) and to Store (`*` to `1`).
6. **Check for foreign keys.** PurchaseOrder has no `supplierID`: the association *Sent-to* does that job.
:::

### Finding class relationships: generalization
Unit 1 called the "is-a" hierarchy *generalization*, and Unit 2 gave its UML symbol (a hollow triangle pointing to the general class). In a domain model, generalization says that the set of instances of one conceptual class is a subset of another.

::: definition
**Conceptual superclass and subclass.** A conceptual superclass is more general than its subclasses; the subclasses are kinds of it. In a domain model this is drawn with UML **generalization**.

The **100% rule**: 100% of the conceptual superclass's definition (its attributes and associations) must apply to the subclass.

The **Is-a rule**: all the members of the subclass set must be members of the superclass set. You must be able to say "a *subclass* is a *superclass*".
:::

A subclass that passes both rules is a valid conceptual subclass. Sagarmatha Mart accepts cash, card and mobile-wallet payments:

- Every kind of payment has an `amount` and *pays* exactly one Sale (100% rule).
- A cash payment *is a* payment; a card payment *is a* payment (Is-a rule).

When is it **worth** creating subclasses? Larman gives four motivations. Create a conceptual subclass when the subclass:

1. has **additional attributes** of interest (cash has `amountTendered`, to work out the change);
2. has **additional associations** of interest (a card payment is *paid with* a Card; a wallet payment is *paid from* a WalletAccount);
3. is **operated on, handled, reacted to or manipulated differently** in a noteworthy way (a card payment needs authorization by the bank; cash does not);
4. represents an **animate thing** (an animal, a robot) that **behaves differently** from the superclass or other subclasses.

If none of these applies, do not create the subclass. A "regular customer" and a "first-time customer" behave the same at the checkout and have the same attributes and associations, so the POS domain model does not split Customer.

**Abstract conceptual classes.** If every member of the superclass must also be a member of one of its subclasses, the superclass is **abstract**. There is no payment that is "just a payment": it is always cash, card or wallet. So Payment is abstract. In UML, an abstract class name is written in *italics*; Mermaid shows it with the label `<<abstract>>`.

```mermaid
%% caption: Figure 3.8 — Generalization of Payment in the domain model
classDiagram
  class Payment {
    <<abstract>>
    amount : Money
  }
  class CashPayment {
    amountTendered : Money
  }
  class CardPayment
  class WalletPayment
  class Card {
    lastFourDigits : Text
  }
  class WalletAccount {
    mobileNumber : PhoneNumber
  }
  Payment <|-- CashPayment
  Payment <|-- CardPayment
  Payment <|-- WalletPayment
  Sale "1" -- "0..1" Payment : Paid-by
  CardPayment "*" -- "1" Card : Paid-with
  WalletPayment "*" -- "1" WalletAccount : Paid-from
```

The association *Paid-by* is drawn once, to Payment, and every subclass inherits it (100% rule). Each subclass is there for a reason from the motivation list: CashPayment has an extra attribute, the other two have extra associations, and all three are handled differently.

### Finding class relationships: composition and aggregation
Unit 1 met the "part-of" hierarchy. UML has two whole–part symbols:

::: definition
**Aggregation** (hollow diamond at the whole) is a loose, vague whole–part association.

**Composition** (filled diamond at the whole), also called composite aggregation, is a strong whole–part association in which (1) a part belongs to only one composite at a time, (2) the part always belongs to a composite, and (3) the composite is responsible for creating and deleting its parts. If the whole is destroyed, the parts are destroyed too.
:::

A SalesLineItem cannot exist without its Sale, belongs to only one Sale, and is created as part of that Sale: so Sale–SalesLineItem is composition (Figure 3.7). A Register is in a Store, but if a branch closes the registers are moved to another branch, not destroyed: so Store–Register is a plain association.

Larman's advice is practical. Aggregation in UML has no clear meaning distinct from a plain association, so **do not bother to use aggregation**; use **composition** where it clearly applies, and **if in doubt, leave it out**. Signs that composition applies: the lifetime of the part is bound to the whole; there is an obvious physical or logical assembly; and some properties of the composite spread to the parts (deleting the sale deletes its lines).

### Other relationships you may need
- **Association class**: when the association itself has attributes. A Cashier's *salary* and *start date* belong to their **Employment** at a Store, a class attached to the association line by a dashed line.
- **Reflexive association**: a class associated with itself, such as Store *Is-branch-of* Store.
- **Qualified association**: a ProductCatalog finds exactly one description for a given `itemID`; a small qualifier box `itemID` on the catalog end shows this.

### Domain model, design class diagram and ER diagram
| Criterion | Domain model (OOA) | Design class diagram (OOD) | ER diagram (DBMS) |
|---|---|---|---|
| Describes | Real-world concepts | Software classes | Database tables |
| Operations | Never | Yes: methods | No |
| Navigability arrows | No | Yes | No |
| Foreign keys | Never: use associations | No: references or collections | Yes |
| Attribute types | Simple data types: Money, DateTime | Language types: `decimal`, `DateTime` | SQL types: `DECIMAL(10,2)` |
| Who reads it | Users and developers | Developers | Database designers |

::: {.try title="Refine the Handle Returns concepts"}
Continue from the 3.2 try. The new classes are Return, ReturnLineItem and Refund; Sale, ProductDescription, Register and Cashier already exist.

1. (Done) Return *Contains* ReturnLineItem: composition, `1` to `1..*`, because a return line cannot exist without its return.
2. (Done) ReturnLineItem *Records-return-of* ProductDescription: `*` to `1`.
3. Your turn: how is a Return linked to the original Sale? Give the association name and both multiplicities, and justify them. (Can one sale have two returns, on different days?)
4. Your turn: link Refund to Return, and say whether Refund should be generalized like Payment.
5. Your turn: give each new class at least one attribute, and say where *the total refund* belongs.
:::

::: misconception
**"Associations are foreign keys, so I'll add `saleID` to Payment as well."** Your DBMS course trained you to link tables with keys, so this is tempting. In a domain model the association line *is* the link; a key attribute duplicates it and drags database design into analysis.

**"Multiplicity is about how many over all time."** It is about how many *at one moment*. A car has had many owners over the years but has one owner now. State the business rule behind each number (for Sale–Payment, `0..1` for a sale in progress, `1` for a completed sale).

**"Use the hollow diamond whenever something is part of something."** Aggregation adds almost nothing to a plain association. Use composition only when the part's life truly depends on the whole; otherwise use a plain association.
:::

::: keyidea
Refine a domain model by adding only the associations the business must remember (with names and at-a-moment multiplicities), attributes that are simple data values (never foreign keys), and generalization or composition only when the 100% and Is-a rules or the whole–part rules truly hold.
:::

::: check
1. A student's domain model gives `SalesLineItem` the attributes `quantity`, `itemID` and `saleNumber`. Which two attributes break a guideline, and what should replace them?
2. A college gives each student exactly one ID card at a time, but over four years a student may lose it and get new ones. What multiplicity do you write at the ID card end of Student–IDCard, and why?
3. Should Sagarmatha Mart's domain model have subclasses `CashCustomer` and `CardCustomer` of Customer? Apply the motivation list to decide.
:::

## 3.4 UML activity diagrams and modeling
Every night at Sagarmatha Mart, the inventory system lists products below their reorder level. The store manager checks the list, the supplier delivers, the stock is updated, and accounts pays the bill. Some steps happen in sequence, some at the same time, some only under a condition, and four parties are involved. How can you draw this so that the owner and the developers both see who waits for whom?

::: definition
A UML **activity diagram** shows the sequential and parallel activities in a process: what is done, in what order, under what conditions, and by whom. It is used to model **business processes**, **workflows**, the flow of a **use case**, data flows and complex algorithms.

An **action** is a single step in an activity. An **activity** is the whole behavior being modeled, made of actions connected by flows.
:::

In plain words: an activity diagram is a flowchart with extra powers. It can show steps that run **at the same time**, and **who** does each step.

### Notation
| Element | Symbol | Drawn as | Meaning |
|-------------------|---------------------------|---------------------------|---------------------------|
| Initial node | ![Initial node](notation/act_initial.png){width=1.55in} | small filled black circle | where the flow starts |
| Action | ![Action](notation/act_action.png){width=1.55in} | rounded rectangle with a verb phrase | one step: "Scan item" |
| Control flow | ![Control flow](notation/act_flow.png){width=1.55in} | arrow | "then": the next step starts when this one ends |
| Decision node | ![Decision node](notation/act_decision.png){width=1.55in} | diamond with one flow in and several out, each with a **guard** in square brackets, such as `[more items]` | exactly one outgoing flow is taken, the one whose guard is true |
| Merge node | ![Merge node](notation/act_merge.png){width=1.55in} | diamond with several flows in and one out | joins alternative paths back together; does not wait |
| Fork | ![Fork](notation/act_fork.png){width=1.55in} | thick black bar, one flow in, several out | the flows that leave it run **in parallel** |
| Join | ![Join](notation/act_join.png){width=1.55in} | thick black bar, several flows in, one out | waits until **all** incoming flows have arrived, then continues |
| Activity final | ![Activity final](notation/act_final.png){width=1.55in} | filled circle inside a ring (bull's-eye) | the whole activity ends |
| Flow final | ![Flow final](notation/act_flowfinal.png){width=1.55in} | circle with an X | only this one flow ends; others go on |
| Object node | ![Object node](notation/act_object.png){width=1.55in} | plain rectangle on a flow, such as `Purchase order` | an object produced by one action and used by the next |
| Partition (swimlane) | ![Partition (swimlane)](notation/act_partition.png){width=1.55in} | a column or row with a name at the top | all actions in it are done by that person, role or system |
| Time event | ![Time event](notation/act_time.png){width=1.55in} | hourglass | the flow starts or waits at a time ("every night at 10 pm") |
| Call activity (rake) | ![Call activity (rake)](notation/act_call.png){width=1.55in} | rake symbol inside an action | the action is a whole activity drawn in another diagram |

UML 2 explains the meaning with **tokens**. Imagine a coin moving along the arrows. An action runs when a token has arrived on each of its incoming flows; that is why alternative paths must meet at a merge node first. A decision sends the token down one path. A fork makes a copy of the token for each outgoing flow, so several actions run at once. A join waits until a token has arrived on *every* incoming flow, then sends one token on.

### Partitions
**Partitions** (swimlanes) divide the diagram into columns, one per person, role, department or system, and show *who is responsible* for each action. Business-process diagrams almost always use them, because the key business questions are "who does this?" and "who hands work to whom?".

### Process Sale as an activity diagram
Figure 3.9 shows the whole Process Sale business process, including steps the software does not do (bagging goods).

```mermaid
%% caption: Figure 3.9 — Activity diagram for Process Sale with partitions
flowchart TB
  subgraph CU[Customer]
    S(( )):::start --> A1(Arrive with goods)
    A9(Pay by cash, card or wallet)
    A13(Leave with goods and receipt) --> E((( ))):::stop
  end
  subgraph CA[Cashier]
    A2(Start new sale) --> M{ } --> A3(Enter item)
    D{ }
    A6(End sale)
    A10(Bag the goods)
  end
  subgraph SY[POS System]
    A4(Record line item, show price and running total)
    A7(Show total with VAT)
    A8(Record payment) --> F[fork]:::bar
    A11(Print receipt)
    A12(Update inventory)
    J[join]:::bar
  end
  A1 --> A2
  A3 --> A4 --> D
  D -- "[more items]" --> M
  D -- "[no more items]" --> A6
  A6 --> A7 --> A9 --> A8
  F --> A10 & A11 & A12
  A10 & A11 & A12 --> J
  J --> A13
  classDef start fill:#000,stroke:#000
  classDef stop fill:#000,stroke:#000,stroke-width:4px
  classDef bar fill:#000,stroke:#000,color:#fff
```

Mermaid cannot draw every UML symbol, so in Figure 3.9 the black boxes labelled *fork* and *join* stand for the thick black bars. The empty diamond before "Enter item" is a **merge** node (two flows in, one out) and the one after "Record line item" is the **decision** node; the small filled circle is the initial node and the large filled circle is the activity final node (a bull's-eye in UML).

Read it with the token idea. The token starts with the customer; the cashier starts a sale and enters an item; the system records it. At the decision, `[more items]` sends the token back through the merge node to "Enter item", once per product; `[no more items]` lets the cashier end the sale. The decision sits in the Cashier partition because only the cashier knows whether more goods are on the counter. After the payment is recorded, the fork copies the token three times: the cashier bags the goods *while* the system prints the receipt and updates the inventory, in any order. The join waits for all three; only then does the customer leave. The partitions answer "who": the cashier never prints the receipt; the system never bags goods.

### Guidelines for activity modeling
- Keep **one level of abstraction** per diagram; show the detail of a big action ("Handle card payment") in another diagram, marked with the rake.
- **Name actions as verb phrases** from the reader's world: "Approve order", not "Set flag = 1".
- Make the **guards of each decision complete and non-overlapping**: `[approved]` and `[rejected]`, or `[stock < reorder level]` and `[else]`.
- Use activity diagrams where they add value: **many people, parallel work or complex conditions**. In the UP they are used mostly in business modeling.

::: {.example title="Activity diagram for Reorder Stock"}
Draw the Sagarmatha Mart reorder process from the hook: *"Every night at 10 pm the inventory system checks stock. If no product is below its reorder level, nothing happens. Otherwise it prepares a reorder list. The store manager reviews the list; if they reject it, they edit it and review it again. When it is approved, the system sends a purchase order to the supplier. The supplier delivers the goods. Then, at the same time, the inventory system updates the stock and the accounts section pays the supplier's invoice. The process ends when both are done."*

1. **Find the partitions** (who acts): Inventory System, Store Manager, Supplier, Accounts. Four columns.
2. **Find the start.** It starts at a time, so use a **time event** (hourglass) "Every night 10 pm" after the initial node.
3. **List the actions in order**, as verb phrases: Check stock levels; Prepare reorder list; Review list; Edit list; Send purchase order; Deliver goods; Update stock; Pay invoice.
4. **Find the decisions.** "If no product is below": a decision with guards `[none low]` (to the final node) and `[some low]`. "If they reject it": a decision with `[rejected]` (to Edit list, which flows back to Review list) and `[approved]`.
5. **Find the parallel work.** "At the same time": a **fork** after Deliver goods, to Update stock and Pay invoice, and a **join** before the end.
6. **Find object nodes.** The purchase order passes from the system to the supplier, so put an object node "Purchase order" on that flow.
7. **Check** that every decision has complete guards and every path reaches a final node. The result is Figure 3.10.
:::

```mermaid
%% caption: Figure 3.10 — Activity diagram for Reorder Stock
flowchart TB
  subgraph IS[Inventory System]
    S(( )):::start --> T[/Every night 10 pm\]
    T --> C(Check stock levels) --> D1{ }
    P(Prepare reorder list)
    SP(Send purchase order) --> PO[Purchase order]
    U(Update stock)
  end
  subgraph SM[Store Manager]
    M2{ } --> R(Review list) --> D2{ }
    ED(Edit list)
  end
  subgraph SU[Supplier]
    DG(Deliver goods) --> F[fork]:::bar
  end
  subgraph AC[Accounts]
    PI(Pay invoice)
  end
  D1 -- "[none low]" --> E1((( ))):::stop
  D1 -- "[some low]" --> P --> M2
  D2 -- "[rejected]" --> ED --> M2
  D2 -- "[approved]" --> SP
  PO --> DG
  F --> U & PI
  U & PI --> J[join]:::bar --> E2((( ))):::stop
  classDef start fill:#000,stroke:#000
  classDef stop fill:#000,stroke:#000,stroke-width:4px
  classDef bar fill:#000,stroke:#000,color:#fff
```

In Figure 3.10 the trapezium stands for the hourglass time-event symbol and the plain rectangle "Purchase order" is an object node. The loop from "Edit list" re-enters through a merge node before "Review list". In UML 2, two flows entering an action directly mean an implicit join: the action would wait for both. Always merge alternative flows with a merge node first.

### Activity diagram, flowchart and sequence diagram
| Criterion | Activity diagram | Traditional flowchart | Sequence diagram |
|---|---|---|---|
| Shows | Flow of actions in a process | Flow of steps in a program | Messages between participants over time |
| Parallel work | Yes: fork and join | No | Limited (`par` fragment) |
| Who does each step | Yes: partitions | No | Yes: one lifeline per participant |
| Typical use in OOAD | Business processes, complex use cases | Algorithms (pre-UML) | Scenarios: SSDs (3.5), design interactions (Unit 4) |
| Emphasis | *What* happens and in what order | Control logic | *Who talks to whom* |

::: {.try title="Activity diagram for Handle Returns"}
Use the Handle Returns text from the 3.2 try, with its rule that a refund above NPR 5,000 needs a Supervisor's approval (if the Supervisor refuses, the return is cancelled).

1. (Done) Partitions: Customer, Cashier, Supervisor, POS System.
2. (Done) First actions: Customer *Bring goods and receipt* → Cashier *Start return* → Cashier *Enter sale number* → System *Find original sale*.
3. Your turn: add the loop for entering returned items. Which symbol must the loop pass through before it re-enters "Enter returned item", and why?
4. Your turn: after the system shows the total refund, add the NPR 5,000 decision with complete guards, and the Supervisor's approval.
5. Your turn: after the refund is recorded, the system prints the return slip *and* adds the items back to stock. Which symbols do you use, and why not a decision?
:::

::: misconception
**"An activity diagram is just a flowchart, so partitions are optional decoration."** For a business process, partitions carry the most important information: who is responsible. A process diagram without them hides every hand-over between people.

**"A fork is a decision with two answers."** A decision chooses *one* path. A fork starts *all* its paths at once, and the join waits for all of them.

**"A loop can point straight back into an action."** Two flows entering one action form an implicit join, so the loop would wait forever. Bring the loop back through a merge node.

:::

::: keyidea
An activity diagram shows the flow of actions in a process, with decisions for alternatives, forks and joins for parallel work, and partitions for who is responsible.
:::

::: check
1. In Figure 3.9, what would change in the meaning if the fork and join were replaced by a decision and a merge?
2. A student draws a decision with the guards `[amount > 1000]` and `[amount < 1000]`. What is wrong, and how do you fix it?
3. Which would you choose to show how an online order at a Nepali e-commerce site moves between the customer, the warehouse and the delivery rider: an activity diagram or a sequence diagram? Justify your choice.
:::

## 3.5 System sequence diagrams
The domain model says *what concepts* the shop has; the activity diagram says *how the process flows*. The programmers still need a sharper answer: **exactly what does the POS software receive from outside, in what order and with what data, and what does it send back?** These requests are what the design in Unit 4 must handle.

::: definition
A **system sequence diagram (SSD)** is a picture that shows, for **one particular scenario** of a use case, the events that external actors generate, their order, and any events between systems. The system is treated as a **black box**: one lifeline, with nothing shown inside.

A **system event** is an external input event that an actor sends to the system. A **system operation** is the operation the system executes in response to a system event; it has the same name and parameters.
:::

In plain words: an SSD is a sequence diagram (Unit 2) with only two kinds of participant: the actors, and the system as one closed box. It lists the requests that cross the system boundary, in time order, with their replies.

### Why "black box"?
In analysis you decide *what* the system must do, not *how*, so internal objects such as `Sale` stay out of the picture. Larman's idea: software reacts to external events from actors, to timer events and to faults. The SSD lists the external events of one scenario; each later becomes the starting point of a design (3.6).

### Notation
- The **actor** (a stick figure, here `Cashier`) and the system (a box named `:System`) each have a **lifeline**, a dashed vertical line. Time runs downward.
- A **system event** is a solid arrow from the actor to `:System`, labelled with the operation name and parameters: `EnterItem(itemID, quantity)`.
- A **return** (the system's reply) is a dashed arrow back, labelled with the data returned: `description, total`. Returns are optional; show them when the reply matters.
- A **loop frame** (a box labelled `loop` with a guard such as `[more items]`) encloses events that repeat.
- An **external system** (a bank, an accounting system) gets its own lifeline when the system sends it requests.

| Notation | Symbol | Notation | Symbol |
|--------------------|------------------------------|--------------------|------------------------------|
| Actor and system lifelines | ![Actor and system lifelines](notation/ssd_lifelines.png){width=1.55in} | System event | ![System event](notation/ssd_event.png){width=1.55in} |
| Return | ![Return](notation/ssd_return.png){width=1.55in} | Loop frame | ![Loop frame](notation/sq_loop.png){width=1.55in} |
| External system | ![External system](notation/ssd_external.png){width=1.55in} |   |   |

UML diagrams in this course write operations in PascalCase, the same as the C# methods (`EnterItem`); Larman's book writes them in camelCase (`enterItem`).

### The SSD for Process Sale
Start from the main success scenario (3.2). Go through it step by step and ask for each step: *does an actor send something to the system here?* If yes, it is a system event.

| Use case step | System event? | SSD message |
|---|---|---|
| 1. Customer arrives with goods | No: nothing reaches the system | — |
| 2. Cashier starts a new sale | Yes | `MakeNewSale()` |
| 3. Cashier enters item identifier | Yes, with data | `EnterItem(itemID, quantity)` |
| 4. System records line item, presents description, price, running total | Reply | `description, total` (return) |
| (repeat 3–4) | Loop | `loop [more items]` frame |
| 5. (Cashier says all items are entered.) System presents total with taxes | Yes, plus reply | `EndSale()`, return `total with taxes` |
| 6. Cashier tells customer the total, asks for payment | No: talk between people | — |
| 7. Customer pays, cashier enters the cash tendered | Yes | `MakePayment(amount)` |
| 8–9. System logs the sale, sends data to accounting and inventory, presents receipt | Reply | `change due, receipt` |
| 10. Customer leaves | No | — |

```mermaid
%% caption: Figure 3.11 — SSD for the Process Sale main success scenario
sequenceDiagram
  actor Cashier
  participant S as :System
  Cashier->>S: MakeNewSale()
  loop more items
    Cashier->>S: EnterItem(itemID, quantity)
    S-->>Cashier: description, total
  end
  Cashier->>S: EndSale()
  S-->>Cashier: total with taxes
  Cashier->>S: MakePayment(amount)
  S-->>Cashier: change due, receipt
```

Figure 3.11 has four system events: `MakeNewSale`, `EnterItem`, `EndSale` and `MakePayment`. These are the four **system operations** the POS must support for this scenario. The `loop` frame's guard is `[more items]`. Unit 1’s Program 1.6 already used these same four names.

### Naming system events: intent, not device
Name system events at the level of **intent**, not in terms of the physical input device or the user interface. The cashier may scan a barcode, type a number, or tap a picture on a touch screen. All three mean the same thing: *enter an item*. So the event is `EnterItem(itemID, quantity)`, not `ScanBarcode()` or `PressEnterKey()`. Good names start with a verb: `MakeNewSale`, not `NewSale` or `SaleStart`.

Why does it matter? If the shop later replaces the barcode scanners with an RFID reader, the system operation `EnterItem` and every design built on it stay the same.

### SSDs, use cases and the glossary
- **One SSD per scenario.** Draw an SSD for the main success scenario of each use case in the iteration, and for frequent or complex alternative scenarios.
- **The SSD comes from the use case text**: the use case is the story; the SSD lists its system events.
- **Parameters go in the glossary**: it defines terms such as `itemID` (a 4-digit store code) and `receipt`.
- **The SSD is input to design.** Each system operation starts one design interaction diagram (3.6). Larman also writes an **operation contract** for important operations: the state of the domain objects afterwards (after `EnterItem`, a `SalesLineItem` exists, linked to the current `Sale` and a `ProductDescription`, with its `quantity` set).

### SSDs with an external system
When the customer pays by card, the POS must ask the **Payment Authorization Service** (the bank or wallet company, an actor in Unit 2's use case diagram) for approval. The SSD shows it as a second black box, `:PaymentAuthorizationService`, because it is outside our system.

```mermaid
%% caption: Figure 3.12 — SSD for an alternative scenario: card payment
sequenceDiagram
  actor Cashier
  participant S as :System
  participant B as :PaymentAuthorizationService
  Note over Cashier,S: MakeNewSale, EnterItem and EndSale as in Figure 3.11
  Cashier->>S: MakeCardPayment(amount, card)
  S->>B: RequestApproval(card, amount)
  B-->>S: approval reply
  S-->>Cashier: approval status, receipt
```

In Figure 3.12 the Payment Authorization Service appears because our system talks to it. Its insides are hidden too.

::: {.example title="An instance SSD with real values"}
Figure 3.11 is a **generic** SSD: it uses parameter names. For testing and for checking your understanding, draw an **instance** SSD with real values. Use the sale from Unit 1, Program 1.6: 4 instant noodles (item 1001, NPR 25), 3 bathing soaps (item 1002, NPR 60), 2 biscuits (item 1003, NPR 45), paid with NPR 500 cash.

1. **Start the sale.** `MakeNewSale()`. The system replies with nothing visible except an empty sale on the screen, so we draw no return.
2. **First item.** `EnterItem(1001, 4)`. Line subtotal 4 × 25 = 100.00. Reply: `Instant noodles, NPR 25.00, total 100.00`.
3. **Second item.** `EnterItem(1002, 3)`. Line subtotal 3 × 60 = 180.00; running total 100.00 + 180.00 = 280.00. Reply: `Bathing soap, NPR 60.00, total 280.00`.
4. **Third item.** `EnterItem(1003, 2)`. Line subtotal 2 × 45 = 90.00; running total 280.00 + 90.00 = 370.00. Reply: `Biscuits, NPR 45.00, total 370.00`. These three messages are the three passes through the loop.
5. **End the sale.** `EndSale()`. VAT is 13% of 370.00 = 48.10, so the reply is `total with taxes 418.10`.
6. **Pay.** `MakePayment(500)`. Change due = 500.00 − 418.10 = 81.90. Reply: `change due 81.90, receipt`.
7. **Check against Unit 1.** Program 1.6 printed the same total (418.10) and change (81.90): an instance SSD doubles as a test of the system.
:::

```mermaid
%% caption: Figure 3.13 — Instance SSD for the sale in the worked example
sequenceDiagram
  actor Cashier
  participant S as :System
  Cashier->>S: MakeNewSale()
  Cashier->>S: EnterItem(1001, 4)
  S-->>Cashier: Instant noodles, NPR 25.00, total 100.00
  Cashier->>S: EnterItem(1002, 3)
  S-->>Cashier: Bathing soap, NPR 60.00, total 280.00
  Cashier->>S: EnterItem(1003, 2)
  S-->>Cashier: Biscuits, NPR 45.00, total 370.00
  Cashier->>S: EndSale()
  S-->>Cashier: total with taxes 418.10
  Cashier->>S: MakePayment(500)
  S-->>Cashier: change due 81.90, receipt
```

::: {.interactive file="ssd-builder.html"}
In part A, mark each Process Sale step as a system event, a system reply or "not in the SSD", and pick a name for each event; press **Check** and fix any red step. In part B, predict the four replies for items `1003 x 2, 1005 x 1` paid with NPR 500 before you press **Run all**. Then try paying NPR 250 and explain the reply.
:::

::: {.try title="SSD for Handle Returns"}
Use the Handle Returns text from the 3.2 try. The customer returns 2 biscuits (item 1003, NPR 45) from the sale above, which was sale number 1043.

1. (Done) First event: `MakeNewReturn(saleID)`; reply: the original sale's lines.
2. (Done) Loop: `EnterReturnItem(itemID, quantity)`; reply: description, refund so far.
3. Your turn: write the remaining system events and replies, including how the Supervisor approves a refund above NPR 5,000, and draw the generic SSD.
4. Your turn: draw the instance SSD for returning the 2 biscuits, with the refund before and after VAT.
5. Your turn: a student names the first event `ScanReceiptBarcode()`. What guideline does this break?
:::

::: misconception
**"The SSD shows the objects inside the system."** It is easy to draw `:Sale` and `:ProductCatalog` because you know they exist. But that is design. An SSD has one box for the whole system.

**"One SSD for the whole system."** An SSD shows *one scenario* of *one* use case. Process Sale with cash and Process Sale with a card are two scenarios.

:::

::: keyidea
A system sequence diagram treats the system as a black box and lists, for one scenario, the system events actors send to it in order; each system event is a system operation that the design must provide.
:::

::: check
1. From this step of a library use case, write the system event: "The librarian scans the member's card and then scans each book's barcode."
2. Why is "Cashier tells Customer the total" not in the SSD of Figure 3.11?
3. Explain why an SSD for Process Sale shows the Payment Authorization Service but not the `ProductCatalog`.
:::

## 3.6 Realization of use case (relationship between sequence diagrams and use cases; relationship between class diagram and use cases)
You now have a use case (Process Sale), a domain model and an SSD. In Unit 4 the team will design classes and messages. How can anyone check that the design really does what the use case asks? If the owner asks "where in the software is Process Sale?", "somewhere in the code" is not an answer. Use-case realization is.

::: definition
A **use-case realization** describes how a particular use case is realized (carried out) within the design model, in terms of collaborating objects. It is made of interaction diagrams (usually sequence diagrams) that show the objects and messages for each scenario, and the class diagrams that show the classes those objects belong to.

In UML, a realization of a use case is drawn as a **collaboration**: a dashed ellipse, connected to the use case by a **realization** arrow (a dashed line with a hollow triangle).
:::

In plain words: a use case says *what* the user gets; its realization shows *which objects, sending which messages,* make it happen. The use case is the requirement; the realization is the matching piece of design.

```mermaid
%% caption: Figure 3.14 — A use case and its realization
flowchart LR
  UC([Process Sale]) 
  R([Process Sale realization]):::collab
  R -. realizes .-> UC
  R --> SD[Sequence diagrams: one per system operation]
  R --> CD[Design class diagram]
  classDef collab stroke-dasharray: 6 4
```

Mermaid cannot draw the hollow triangle, so in Figure 3.14 the dashed arrow labelled *realizes* stands for the UML realization arrow, and the dashed ellipse is the collaboration.

### From use case to design: the chain
Use-case realization is the bridge between the analysis models of this unit and the design of Unit 4:

```mermaid
%% caption: Figure 3.15 — How analysis models feed a use-case realization
flowchart TB
  U[Use case text: Process Sale] --> S[SSD: system events]
  S --> O[System operations]
  O --> C[Operation contracts, optional]
  O --> I[Design sequence diagram per system operation]
  DM[Domain model] -- class names, attributes --> I
  C --> I
  I --> DCD[Design class diagram]
  I --> Code[Code, Unit 5]
  DCD --> Code
```

The use case text gives the SSD; each system event is a system operation (optionally with a contract); each system operation gets a design sequence diagram whose first message arrives at one software object (for Process Sale, the `Register`). The domain model supplies class names and attributes, and the classes and methods in the sequence diagrams are collected in a **design class diagram (DCD)**.

### Relationship between sequence diagrams and use cases
A use case is a set of scenarios. Each scenario has an SSD. Each system event in the SSD becomes one design sequence diagram. So the relationship is:

| Use case | Scenario | SSD (black box) | Design sequence diagrams (inside) |
|---|---|---|---|
| Process Sale | Main success scenario (cash) | Figure 3.11 | `MakeNewSale`, `EnterItem`, `EndSale`, `MakePayment` |
| Process Sale | Pay by card | Figure 3.12 | adds `MakeCardPayment` |
| Handle Returns | Main success scenario | 3.5 try | `MakeNewReturn`, `EnterReturnItem`, ... |

Take the system event `EnterItem(itemID, quantity)` from Figure 3.11. In design, the black box is opened. Some software object must receive this event: Unit 4 will justify choosing `Register` (the GRASP *Controller* pattern). The `Register` then asks the catalog and tells the sale, exactly as in Unit 1's Figure 1.7.

```mermaid
%% caption: Figure 3.16 — The black box opened: design sequence diagram for EnterItem
sequenceDiagram
  actor Cashier
  participant R as :Register
  participant C as :ProductCatalog
  participant S as :Sale
  participant L as :SalesLineItem
  Cashier->>R: EnterItem(itemID, quantity)
  R->>C: GetProductDescription(itemID)
  C-->>R: desc
  R->>S: MakeLineItem(desc, quantity)
  S->>L: create(desc, quantity)
```

Compare Figure 3.16 with Figure 3.11. The *first* message is the same system event, now arriving at `:Register` instead of `:System`. Everything after it is new: it is the inside of the black box. So the sequence diagrams of a realization *trace back* to the use case: every message chain starts from a system event, and every system event comes from a step of the use case text. If a step has no sequence diagram, the design is incomplete; if a sequence diagram starts from no system event, it is doing something nobody asked for.

### Relationship between class diagram and use cases
A design class diagram (DCD) shows the software classes, with attributes, **methods** and **navigability** (which class holds a reference to which). Where do they come from in a realization?

- **Classes** are the participants of the sequence diagrams. `Register`, `ProductCatalog`, `Sale` and `SalesLineItem` appear in Figure 3.16, so they appear in the DCD.
- **Methods** come from messages. A message `MakeLineItem` sent *to* `:Sale` means class `Sale` needs a method `MakeLineItem`.
- **Attributes** come mostly from the **domain model** (Sale's `dateTime`, ProductDescription's `price`), translated to software types.
- **Navigability** comes from who sends messages to whom. `Register` sends messages to `ProductCatalog`, so `Register` needs a reference to it: an arrow from `Register` to `ProductCatalog`.

```mermaid
%% caption: Figure 3.17 — Part of the design class diagram from the Process Sale realization
classDiagram
  direction LR
  class Register {
    +EnterItem(itemID, quantity)
    +MakeNewSale()
    +EndSale()
    +MakePayment(amount)
  }
  class ProductCatalog {
    +GetProductDescription(itemID) ProductDescription
  }
  class Sale {
    -dateTime : DateTime
    +MakeLineItem(desc, quantity)
    +GetTotal() Money
  }
  class SalesLineItem {
    -quantity : int
    +GetSubtotal() Money
  }
  class ProductDescription {
    -itemID : ItemID
    -description : string
    -price : Money
  }
  Register --> ProductCatalog : catalog
  Register --> Sale : currentSale
  Sale *-- "1..*" SalesLineItem : lineItems
  SalesLineItem --> ProductDescription : description
  ProductCatalog --> "1..*" ProductDescription : descriptions
```

Compare Figure 3.17 with the domain model of Figure 3.7:

| Criterion | Domain model (Figure 3.7) | Design class diagram (Figure 3.17) |
|---|---|---|
| Boxes mean | Real-world concepts | Software classes |
| Operations | None | Methods, from messages in the sequence diagrams |
| Lines | Associations with names, no arrows | Navigable associations (arrows) with role names |
| Which classes | All concepts the business needs | Only the classes needed to realize the use cases of this iteration |
| Example difference | Customer, Cashier, Item are shown | Customer, Cashier, Item are absent: no system operation needs them yet |

The relationship between class diagrams and use cases is **traceability**: every class and method in the DCD exists because some use case needs it. A **traceability matrix** records this:

| Class | Process Sale | Handle Returns | Manage Inventory |
|---|---|---|---|
| Register | ✓ | ✓ | |
| Sale | ✓ | ✓ (original sale) | |
| SalesLineItem | ✓ | ✓ | |
| ProductCatalog | ✓ | ✓ | ✓ |
| ProductDescription | ✓ | ✓ | ✓ |
| Payment | ✓ | | |
| Return, Refund | | ✓ | |
| PurchaseOrder, Supplier | | | ✓ |

If Process Sale changes, the matrix shows which classes to check; a class with no tick is not needed.

::: {.example title="Realizing the EnterItem system operation"}
Trace one step of Process Sale from the use case to the class diagram.

1. **Use case step.** "Cashier enters the item identifier. System records the sale line item and presents the item description, price and running total."
2. **SSD.** System event `EnterItem(itemID, quantity)` with return `description, total` (Figure 3.11).
3. **Operation contract.** After `EnterItem`: a `SalesLineItem` instance was created; it was associated with the current `Sale` and with the `ProductDescription` whose `itemID` matches; its `quantity` was set. Every word here (SalesLineItem, Sale, ProductDescription, itemID, quantity) comes from the domain model, Figure 3.7.
4. **Design sequence diagram.** `Register` receives `EnterItem`. The description must be found from the item ID, and the catalog contains the descriptions, so `Register` asks `ProductCatalog` with `GetProductDescription(itemID)`. The sale contains the line items, so `Register` tells `Sale` to `MakeLineItem(desc, quantity)`, and `Sale` creates the `SalesLineItem` (Figure 3.16). Unit 4 explains *why* these responsibilities go there (GRASP).
5. **Design class diagram.** From the messages: `Register.EnterItem`, `ProductCatalog.GetProductDescription`, `Sale.MakeLineItem`. From the domain model: `SalesLineItem.quantity`, `ProductDescription.price`. From who calls whom: arrows Register → ProductCatalog and Register → Sale; and SalesLineItem → ProductDescription, because the line item keeps the description it was created with, to get the price for its subtotal (Figure 3.17).
6. **Trace back.** Every element added in steps 4–5 can be traced to step 1. Nothing was added that the use case does not need.
:::

::: {.try title="Realize EndSale"}
1. (Done) Use case step: "System presents the total with taxes calculated." SSD: `EndSale()`, return `total with taxes`.
2. (Done) Contract: the current `Sale` is marked complete (its attribute `isComplete` becomes true).
3. Your turn: which object receives `EndSale` first? Which other object must it send a message to, and why?
4. Your turn: which methods and attributes does this add to the design class diagram? Which of them come from the domain model?
5. Your turn: for the sale in the 3.5 example, what value does the return carry?
:::

::: misconception
**"Use-case realization means writing the code for the use case."** Realization is a design model: sequence and class diagrams. Code comes later (Unit 5), translated from it.

**"The design class diagram is the domain model with methods added."** The DCD is *inspired* by the domain model, but it contains only the classes the realized use cases need, adds software-only classes when necessary, and has navigability arrows. Customer is in the domain model but not in the first DCD.

:::

::: keyidea
A use-case realization shows how objects carry out a use case: each system event from the SSD becomes a design sequence diagram, and the classes and messages in those diagrams become the classes and methods of the design class diagram, all traceable back to the use case.
:::

::: check
1. A design sequence diagram begins with the message `ApplyDiscount(code)` to `:Register`, but no SSD contains `ApplyDiscount`. What does this tell you, and what should the team do?
2. In Figure 3.17, why does `Sale` have a method `MakeLineItem` but no method `GetProductDescription`?
3. Explain the difference between the SSD message `EnterItem(itemID, quantity)` to `:System` and the same message to `:Register` in Figure 3.16.
:::

## Connections
This unit used the notation of **Unit 2** (class, activity and sequence diagrams, use cases) to do the analysis that **Unit 1** described in one paragraph. The domain model applied Unit 1's abstraction (keep only what the business must remember) and hierarchy (generalization and composition). The UP of Unit 2 decides *when*: domain models, SSDs and activity diagrams are built a little at a time in each elaboration iteration, only for the use cases chosen for that iteration.

**Unit 4** opens the black box. It takes each system operation from the SSDs, uses the domain model for class names, and assigns responsibilities with GRASP patterns (Creator, Information Expert, Controller), producing the design sequence diagrams and design class diagrams of a use-case realization. **Unit 5** turns those into C#.

Your DBMS course will feel close to the domain model: conceptual classes look like entities, and associations like relationships. The difference is purpose: a domain model describes the real world for understanding, with no keys; an ER diagram designs storage. In Software Engineering this semester, the same models are part of requirements analysis.

## Summary
- A model is a purposeful simplification of reality, classified by aspect (structural, behavioral, functional), level (conceptual, design, implementation) and form; we build several to visualize, specify, construct and document a system.
- A domain model is a visual dictionary of conceptual classes, their associations and attributes, drawn as a UML class diagram with no operations and no software classes.
- Find conceptual classes by reusing existing models, by the category list, and by noun-phrase identification; something that is not a number or text in the real world is a class, not an attribute.
- A description class (ProductDescription) holds information about a kind of thing that must exist even when no instances (Items) exist.
- Add only "need-to-remember" associations, named as verb phrases, with multiplicities that hold at a particular moment; attributes are simple data types, never foreign keys.
- Generalization in a domain model must pass the 100% and Is-a rules and have a motivation; use composition only when the part's life depends on the whole, and avoid plain aggregation.
- An activity diagram shows a process with actions, decisions, forks and joins, and partitions for who is responsible.
- A system sequence diagram shows, for one scenario, the system events actors send to the system as a black box; system events are named by intent and become system operations.
- A use-case realization shows how objects carry out a use case: each system event becomes a design sequence diagram, and the classes and messages in them become the design class diagram, traceable to the use case.

## Key terms
| Term | Meaning |
|---|---|
| Model | A simplification of reality made for a purpose. |
| Model building (modeling) | Creating models to understand, communicate, specify or document a system. |
| Domain model | A visual representation of the conceptual classes of a domain, with associations and attributes, and no operations. |
| Conceptual class | An idea, thing or object in the problem domain, with a symbol, an intension and an extension. |
| Description class | A class holding information that describes a kind of thing, such as ProductDescription. |
| Association | A meaningful relationship between conceptual classes that the business needs to remember. |
| Multiplicity | How many instances of one class can be linked to one instance of another, at a particular moment. |
| Attribute | A logical data value of an object, of a simple data type. |
| 100% rule | All of a superclass's attributes and associations must apply to each subclass. |
| Is-a rule | Every member of a subclass must be a member of its superclass. |
| Aggregation | A vague whole–part association (hollow diamond). |
| Composition | A strong whole–part association in which the part belongs to one whole and lives and dies with it (filled diamond). |
| Activity diagram | A UML diagram of the sequential and parallel actions in a process. |
| Action | A single step in an activity. |
| Partition (swimlane) | A region of an activity diagram holding the actions done by one person, role or system. |
| System sequence diagram (SSD) | A diagram of the events actors send to the system, treated as a black box, for one scenario. |
| System event | An external input event that an actor sends to the system. |
| System operation | The operation the system executes in response to a system event. |
| Use-case realization | A description of how a use case is carried out in the design model by collaborating objects. |

## Practice questions

### Short answer
**Q1.** Define a model. Give two reasons why software teams build models. *[2 marks · Remember]*

**Q2.** What is a conceptual class? State the symbol, intension and extension of the conceptual class Payment. *[2 marks · Understand]*

**Q3.** What is a description class? Why does a supermarket POS need ProductDescription as well as Item? *[2 marks · Understand]*

**Q4.** Write the multiplicities for the association "Register *Captures* Sale" and explain what "at a particular moment" means for them. *[2 marks · Apply]*

**Q5.** Differentiate between a decision node and a fork in an activity diagram. *[2 marks · Understand]*

**Q6.** What is a system event? Name two system events of the Process Sale use case. *[2 marks · Remember]*

**Q7.** A domain model shows class `Payment` with attributes `amount : Money`, `saleID : Integer` and an operation `Authorize()`. Judge the model and correct it. *[2 marks · Evaluate]*

### Medium answer
**Q8.** What is a model? Explain the types of model with examples, and the importance of model building. *[5 marks · Understand]*

**Q9.** Explain the strategies for finding conceptual classes. Apply noun-phrase identification to: "A member borrows a book copy from the library. The librarian records the loan with a due date. Each book has a title, an author and an ISBN." *[5 marks · Apply]*

**Q10.** Explain generalization in a domain model. State the 100% rule and the Is-a rule, and apply them to the payments of a supermarket. *[5 marks · Apply]* *(links Unit 1)*

**Q11.** Draw a system sequence diagram for the main success scenario "Withdraw Cash" at an ATM, and explain how you named the system events. *[5 marks · Apply]*

**Q12.** Explain the relationship between sequence diagrams and use cases in a use-case realization, with an example. *[5 marks · Analyze]* *(links Unit 2)*

### Long answer
**Q13.** *(Case)* A bus company runs daily buses between Kathmandu and Pokhara and wants an online booking system. A passenger chooses a route and a date, picks a seat on that day's trip, pays by mobile wallet, and gets an e-ticket. The same route runs every day with the same fare and departure time. (a) Identify the conceptual classes, naming the category of each. (b) Draw a domain model with associations, multiplicities and attributes, including a description class. (c) Draw the SSD for the main success scenario of "Book Ticket". *[10 marks · Create]* *(links Unit 2)*

**Q14.** Draw an activity diagram with partitions for this college admission process: the applicant submits a form; the admission office checks eligibility; ineligible applicants are informed and the process ends; eligible applicants take an entrance test; those who pass pay the fee to accounts while the admission office prepares their ID card at the same time; then the applicant is enrolled. Explain each notation you use. *[10 marks · Apply]*

**Q15.** What is use-case realization? Using the Process Sale use case, explain the relationship between sequence diagrams and use cases and between class diagrams and use cases, and compare the domain model with the design class diagram. *[10 marks · Analyze]* *(links Unit 2)*

## Answers

### Before you start
1. Inception, elaboration, construction and transition. Most of the domain modeling for the core use cases (such as Process Sale) is done in the early iterations of **elaboration**, a little in each iteration.
2. An actor is anything with behavior outside the system that interacts with it: a person, an organization or another computer system. Actors of the POS include the Cashier, the Store Manager and the external Payment Authorization Service (the bank or wallet company).
3. The top compartment holds the class name, the middle one its attributes, and the bottom one its operations.

### 3.1 Introduction to model building (defining model, types of model, importance of model building)
1. *Structural*: it shows things (concepts) and their relationships, not behavior over time. *Conceptual*: it describes the real-world domain, not software. *Graphical*: it is written as a diagram (a UML class diagram without operations).
2. The principle "no single model is sufficient": a real system has several aspects (concepts, processes, inputs and outputs), and each needs its own model. One diagram with everything would also break the idea of a model as a simplification: it would be as hard to understand as the system itself.
3. (a) Behavioral (messages over time). (b) Functional (use cases: what the system does for users). (c) Structural (things and a relationship).

### 3.2 Domain models (finding conceptual classes and description of classes, finding conceptual class)
1. `ReceiptPrinterDriver` is a software artifact, not a concept of the shop; domain models show real-world concepts only. `PrintReceipt()` is an operation; domain models have no operations, because giving responsibilities to objects is a design decision (Unit 4).
2. The film ("Kabaddi", with its title, length, language and rating) is the description class, for example `FilmDescription`; each `Show` (a date, time and hall) is an instance it describes. Without it, every show repeats the same film data, and when no shows are scheduled the cinema loses the film's details.
3. The text never uses the word "store": the sale simply happens there. The category list, through "place of transaction", prompts the analyst to add Store.
4. Main success scenario: the user enters a phone number and an amount, pays from the wallet, and the balance is recharged. Alternative scenarios: the wallet balance is too low; the phone number is invalid (also acceptable: the operator's system is down).

**Your turn:** Attributes: *sale number* is an attribute (`saleID`) of Sale; *item ID* is `itemID` of ProductDescription; *quantity* is an attribute of the return line; *refund amount* is a derived attribute of the return line; *total refund* is a derived attribute of the return; *VAT* is calculated, not a class; *cash* is the form of the refund, not a class of its own here. New conceptual classes: **Return** (a business transaction and a noteworthy event), **ReturnLineItem** (a transaction line item), **Refund** (a business transaction: money paid back) and **Supervisor** (a role of a person, who approves refunds above NPR 5,000). The return slip is a report of information already in Return and Refund, so leave it out, like the sale receipt. The *receipt* is now worth reconsidering: in Handle Returns it is the customer's **proof of purchase**, a record of finance, so a team may add **Receipt** associated with Sale. Leaving it out is also acceptable if the sale number on it is all the system uses; either answer needs this reason.

### 3.3 Domain model refinement (finding associations, finding attributes, finding class relationships)
1. `itemID` and `saleNumber` break the guideline "relate conceptual classes with associations, not attributes": both are foreign keys. Replace `itemID` with the association SalesLineItem *Records-sale-of* ProductDescription, and `saleNumber` with the composition Sale *Contains* SalesLineItem. Only `quantity` stays.
2. `1`. Multiplicity counts the links at one moment, and at any moment a student holds exactly one valid ID card. The lost old cards are not linked any more.
3. No. They have no extra attributes or associations, are not handled differently as customers, and do not behave differently. Also, the same customer pays cash today and by card tomorrow, so "a cash customer" is not a lasting kind of customer. The kind of payment is already modeled by the Payment subclasses.

**Your turn:**

3. Return *Is-for* Sale. Each Return is for exactly `1` original sale. A sale has `0..*` returns: usually none, but a customer may return biscuits on Monday and oil on Thursday from the same sale.
4. Return *Paid-by* Refund, `1` to `0..1`: while the cashier is still entering items, no refund exists yet. Each refund is for exactly 1 return. Refunds at Sagarmatha Mart are always paid in cash, so no kind of refund has extra attributes or associations or is handled differently: there is no motivation for subclasses, and Refund is not generalized. The approval rule adds one association: Supervisor *Approves* Refund, `0..1` at the supervisor end (only refunds above NPR 5,000 are approved) and `*` at the refund end.
5. Return: `dateTime : DateTime` and `/totalRefund : Money`; ReturnLineItem: `quantity : Integer`; Refund: `amount : Money`. The total refund belongs to **Return**, as a derived attribute, because it is calculated from the return lines plus VAT.

### 3.4 UML activity diagrams and modeling
1. A decision chooses only *one* outgoing flow. The meaning would become "the cashier bags the goods *or* the system prints the receipt *or* it updates the inventory", so two of the three would never happen. The merge would also not wait. With a fork and a join, all three happen, in parallel, and the customer leaves only after all three are done.
2. The guards are not complete: if the amount is exactly 1000, neither guard is true and the flow is stuck. Fix: `[amount >= 1000]` and `[amount < 1000]` (or `[else]`).
3. An activity diagram with partitions for the customer, the warehouse and the rider. The question is about a *process* across several parties, with hand-overs and possibly parallel work (packing while the payment is confirmed). A sequence diagram focuses on messages between participants and shows conditions and parallel work less clearly.

**Your turn:** The completed diagram:

```mermaid
%% caption: Answer — Activity diagram for Handle Returns
flowchart TB
  subgraph CU[Customer]
    S(( )):::start --> A1(Bring goods and receipt)
    A12(Leave with refund) --> E2((( ))):::stop
  end
  subgraph CA[Cashier]
    A2(Start return) --> A3(Enter sale number)
    M1{ } --> A5(Enter returned item)
    D2{ }
    A7(End return)
    M2{ } --> A9(Give cash refund)
  end
  subgraph SV[Supervisor]
    AP(Review refund) --> D3{ }
  end
  subgraph SY[POS System]
    A4(Find original sale)
    A6(Show refund amount)
    A8(Show total refund with VAT) --> D1{ }
    X(Cancel return) --> E1((( ))):::stop
    A10(Record refund) --> F[fork]:::bar
    P(Print return slip)
    U(Add items to stock)
    J[join]:::bar
  end
  A1 --> A2
  A3 --> A4 --> M1
  A5 --> A6 --> D2
  D2 -- "[more items]" --> M1
  D2 -- "[no more items]" --> A7 --> A8
  D1 -- "[total above NPR 5,000]" --> AP
  D1 -- "[NPR 5,000 or less]" --> M2
  D3 -- "[approved]" --> M2
  D3 -- "[refused]" --> X
  A9 --> A10
  F --> P & U
  P & U --> J --> A12
  classDef start fill:#000,stroke:#000
  classDef stop fill:#000,stroke:#000,stroke-width:4px
  classDef bar fill:#000,stroke:#000,color:#fff
```

The item loop is a decision `[more items]` that goes back through a **merge** node (M1) before "Enter returned item"; without the merge, the action would have two incoming flows, an implicit join that waits forever. The NPR 5,000 rule is a decision with the complete guards `[total above NPR 5,000]` and `[NPR 5,000 or less]`; the Supervisor's own decision has `[approved]` and `[refused]`. Both paths that lead to paying meet at a second merge node (M2). Printing the slip and restocking both happen, in any order, so they need a **fork** and a **join**; a decision would choose only one of them.

### 3.5 System sequence diagrams
1. `EnterMember(memberID)`, then, in a loop, `EnterBook(copyID)`. Names state the intent; scanning is only the input device.
2. It is a conversation between two people. Nothing crosses the system boundary, so it is not a system event.
3. The Payment Authorization Service is an **external** system that our system sends requests to, so it is outside the black box and gets its own lifeline. `ProductCatalog` is an object **inside** the system; the SSD treats the system as a black box and hides it.

**Your turn:** Remaining events: `EndReturn()`, reply `total refund with VAT`; `MakeRefund(amount)`, reply `return slip`. Generic SSD:

```mermaid
%% caption: Answer — SSD for Handle Returns
sequenceDiagram
  actor Cashier
  actor Supervisor
  participant S as :System
  Cashier->>S: MakeNewReturn(saleID)
  S-->>Cashier: original sale lines
  loop more items
    Cashier->>S: EnterReturnItem(itemID, quantity)
    S-->>Cashier: description, refund so far
  end
  Cashier->>S: EndReturn()
  S-->>Cashier: total refund with VAT
  opt total refund above NPR 5,000
    Supervisor->>S: ApproveRefund(supervisorID)
  end
  Cashier->>S: MakeRefund(amount)
  S-->>Cashier: return slip
```

Instance SSD for 2 biscuits from sale 1043: `MakeNewReturn(1043)` → the sale's lines; `EnterReturnItem(1003, 2)` → `Biscuits, NPR 45.00, refund 90.00` (2 × 45); `EndReturn()` → `total refund with VAT 101.70` (VAT 13% of 90.00 = 11.70); `MakeRefund(101.70)` → return slip. The refund is below NPR 5,000, so the `opt` frame for the Supervisor's approval is skipped. `ScanReceiptBarcode()` names the input device, not the intent; if the receipt number is typed in instead, the name is wrong. Use `MakeNewReturn(saleID)`.

### 3.6 Realization of use case (relationship between sequence diagrams and use cases; relationship between class diagram and use cases)
1. The design does something that no system event, and so no use case step, asks for: it cannot be traced to a requirement. The team should ask the owner. If discounts are really needed, add them to the use case text and the SSD (and the glossary), then keep the design. If not, remove `ApplyDiscount`.
2. Methods come from the messages an object *receives*. `:Sale` receives `MakeLineItem` (Figure 3.16), so `Sale` has that method. `GetProductDescription` is sent to `:ProductCatalog`, which contains the descriptions, so the method belongs to `ProductCatalog`.
3. To `:System` (SSD, analysis) it only says that the system as a whole must respond to this event; the inside is hidden. To `:Register` (design) it says which software object receives the event; the rest of the diagram shows how `Register` gets the work done by other objects.

**Your turn:**

3. `Register` receives `EndSale`, as it receives the other system events of Process Sale. It must send a message to `Sale` (for example `BecomeComplete()`, then `GetTotal()`), because the sale knows its line items and its own state.
4. Methods: `Register.EndSale()`, `Sale.BecomeComplete()`, `Sale.GetTotal()` (which uses `SalesLineItem.GetSubtotal()`). Attribute: `Sale.isComplete : Boolean`. The derived total comes from the domain model (`/total`). `isComplete` was found through the contract; it is missing from Figure 3.7, and should be added to the domain model as well. Contracts often reveal attributes like this.
5. NPR 418.10: subtotal 370.00 plus VAT 48.10.

### Practice questions
**Q1.** A model is a simplification of reality, made for a purpose: it keeps the details that matter for that purpose and leaves out the rest. Teams build models to visualize a system and so understand it, to specify its structure and behavior precisely, to guide its construction, and to document decisions. Models also help to manage complexity and find errors early, when they are cheap to fix.

**Q2.** A conceptual class is an idea, thing or object in the problem domain. For Payment, the *symbol* is the word "Payment"; the *intension* is its definition, "money given by a customer to settle a sale"; the *extension* is the set of all real payments, such as the NPR 500 cash paid for sale 1043.

**Q3.** A description class holds information that describes a kind of thing, separate from the things themselves. A POS needs ProductDescription (item ID, description, price) separate from Item (one physical tin) so that the price is not repeated in every tin, can be changed in one place, and is not lost when the last tin is sold and no Item instance remains.

**Q4.** Register `1` — *Captures* — `*` Sale. Each sale was captured on exactly one register; one register has captured zero or more sales, all of which are kept. "At a particular moment" means we count the links that exist at one time, not over the system's whole life: a sale is never on two registers at once.

**Q5.** A decision node (diamond) has one incoming flow and several outgoing flows with guards; exactly one outgoing flow, the one whose guard is true, is taken. A fork (thick bar) has one incoming flow and several outgoing flows, and all of them are taken at the same time, so the actions after it run in parallel; a join later waits for all of them.

**Q6.** A system event is an external input event that an actor sends to the system, shown in a system sequence diagram as an arrow from the actor to the system. The system executes a system operation of the same name in response. Process Sale has the system events `MakeNewSale()`, `EnterItem(itemID, quantity)`, `EndSale()` and `MakePayment(amount)`.

**Q7.** The model has two errors. `saleID` is a foreign-key attribute; it should be replaced by the association Sale *Paid-by* Payment. `Authorize()` is an operation; domain models have no operations, because assigning responsibilities is design. The corrected class is Payment with only `amount : Money`, linked to Sale by an association.

**Q8.** Marking points:

- Definition of a model as a purposeful simplification of reality. (1)
- Types by aspect (structural, behavioral, functional) with examples. (1.5)
- Types by level (conceptual, design, implementation) or by form, with examples. (1)
- Importance: visualize, specify, construct, document, plus complexity and early errors. (1.5)

Model answer: A model is a simplification of reality made for a purpose. It keeps the details that matter for its purpose and leaves out the rest, like a map of Kathmandu that shows roads but not the color of every house.

Models can be classified in three ways. **By aspect**: a *structural (static)* model shows things and their relationships, such as a domain model or class diagram; a *behavioral (dynamic)* model shows what happens over time, such as an activity diagram or a system sequence diagram; a *functional* model shows what the system does for its users, such as use cases. **By level of abstraction**: a *conceptual* model describes the real world (the domain model of a supermarket); a *design* model describes software objects (a `Sale` class with methods); an *implementation* model describes the code itself. **By form**: models can be physical (a paper mock-up of a screen), graphical (UML diagrams), textual (use case steps) or mathematical (VAT = 13% of the subtotal).

Model building is important because models help us to **visualize** a system and understand it, to **specify** its structure and behavior precisely, to guide its **construction**, and to **document** decisions for later. They help manage **complexity**, since each model shows one aspect. They give users and developers a **shared vocabulary**. They let errors be found **early**, on paper, when changes are cheap. Because no single model is sufficient, a team builds several small models, each connected to reality.

**Q9.** Marking points:

- Three strategies: reuse existing models, category list, noun phrases. (1.5)
- Weakness of noun phrases (attributes, synonyms, unnamed concepts). (1)
- Correct candidate list from the text. (1)
- Correct classification: classes, attributes, description class. (1.5)

Model answer: Larman gives three strategies for finding conceptual classes. First, **reuse or modify existing models**: many domains, such as libraries and retail, have published domain models. Second, use a **conceptual class category list**: ask whether the domain has business transactions, line items, roles of people, places, physical objects, descriptions, catalogs, containers, other systems and records. Third, **identify noun phrases** in the use case text and treat them as candidates. Noun phrases are only candidates: some are attributes, some are synonyms, and some concepts are never named, so the category list is used as a check.

Applying noun-phrase identification to the text gives the candidates: member, book copy, library, librarian, loan, due date, book, title, author, ISBN.

- **Member** and **Librarian**: conceptual classes (roles of people).
- **Library**: conceptual class (place of service, container of book copies).
- **Loan**: conceptual class (a business transaction and a noteworthy event).
- **Book copy**: conceptual class (a physical object), call it `BookCopy`.
- **Book**: a **description class**, `BookDescription`. The title, author and ISBN are the same for every copy and must be kept even when all copies are lost.
- **Due date**: attribute of Loan (a date). **Title**, **author** and **ISBN**: attributes of BookDescription (text). Author could become a class later if the library must remember more about authors.

**Q10.** Marking points:

- Generalization defined as a superclass–subclass ("is a kind of") relationship between conceptual classes. (1)
- 100% rule stated correctly. (1)
- Is-a rule stated correctly. (1)
- Applied to Payment, with motivation for subclasses and abstract superclass. (2)

Model answer: Generalization in a domain model is the relationship between a more general conceptual class (the superclass) and more specific ones (subclasses), where the set of subclass instances is a subset of the superclass instances. Unit 1 called this the "is-a" hierarchy. In UML it is drawn with a hollow triangle pointing to the superclass.

The **100% rule**: 100% of the superclass's definition, meaning all its attributes and associations, must apply to each subclass. The **Is-a rule**: every member of the subclass set must be a member of the superclass set, so you can say "a *subclass* is a *superclass*".

In a supermarket, Payment has the attribute `amount` and the association *Paid-by* with Sale. CashPayment, CardPayment and WalletPayment are its subclasses. The 100% rule holds: every cash, card or wallet payment has an amount and pays exactly one sale. The Is-a rule holds: a cash payment is a payment. The subclasses are worth creating because each has a motivation: CashPayment has an extra attribute `amountTendered`; CardPayment has an extra association *Paid-with* Card; WalletPayment has *Paid-from* WalletAccount; and each is handled differently (a card needs bank authorization). Since every payment must be one of these kinds, Payment is an **abstract** conceptual class, written in italics. A subclass such as `LargePayment` would pass both rules but has no motivation, so it should not be created.

**Q11.** Marking points:

- Correct SSD notation: actor, `:System` black box, lifelines, time downward. (1)
- Correct system events in order, with parameters. (1.5)
- External bank system shown, with returns. (1)
- Explanation of naming by intent, verb first. (1.5)

Model answer: The scenario: the customer inserts a card and enters a PIN; chooses "withdraw" and an amount; the ATM checks with the bank, gives the cash and the card back.

```mermaid
%% caption: Answer Q11 — SSD for Withdraw Cash
sequenceDiagram
  actor Customer
  participant A as :ATMSystem
  participant B as :BankSystem
  Customer->>A: StartSession(cardNumber)
  A-->>Customer: ask for PIN
  Customer->>A: EnterPIN(pin)
  A->>B: VerifyPIN(cardNumber, pin)
  B-->>A: valid
  A-->>Customer: menu
  Customer->>A: WithdrawCash(amount)
  A->>B: AuthorizeWithdrawal(cardNumber, amount)
  B-->>A: approved
  A-->>Customer: cash, card, slip
```

The SSD treats the ATM system as a black box: no internal objects appear. The bank's system is external, so it has its own lifeline, and the messages to it are shown. Each system event is an arrow from the actor to the system; replies are dashed arrows.

The system events are named at the level of **intent**, not the input device. Inserting the card is `StartSession(cardNumber)`, not `InsertCard()`, because the session could also start with a contactless tap. Pressing number keys and "OK" is `WithdrawCash(amount)`, not `PressOkButton()`. Each name starts with a verb and carries the data the system needs as parameters. These names become the system operations that the design of the ATM must provide.

**Q12.** Marking points:

- Use-case realization defined. (1)
- A use case has scenarios; each scenario has an SSD of system events. (1)
- Each system event becomes one design sequence diagram starting with that message to a software object. (1.5)
- Example traced from use case to SSD to sequence diagram. (1)
- Traceability: every diagram traces back to a use case step. (0.5)

Model answer: A use-case realization describes how a use case is carried out in the design model by collaborating objects. It is made of interaction diagrams (usually sequence diagrams) and the class diagrams of the classes involved.

The link between sequence diagrams and use cases works in steps. A use case, such as Process Sale, is a set of scenarios, each one path through it. For each important scenario, analysis draws a **system sequence diagram**: a sequence diagram with the system as one black box, showing the system events that actors send. For Process Sale these are `MakeNewSale`, `EnterItem`, `EndSale` and `MakePayment`. In design, the black box is opened: for **each system event** the designer draws one **design sequence diagram**. Its first message is the same system event, now arriving at a software object, the `Register`, which sends further messages to other objects.

For example, the use case step "Cashier enters the item identifier; system records the sale line item and shows the description, price and total" becomes the SSD message `EnterItem(itemID, quantity)`. Its design sequence diagram shows `Register` sending `GetProductDescription(itemID)` to `ProductCatalog` and `MakeLineItem(desc, quantity)` to `Sale`, which creates a `SalesLineItem`.

So there are two kinds of sequence diagrams for one use case: the SSD (one per scenario, black box, analysis) and the design sequence diagrams (one per system operation, white box, design). Every design sequence diagram traces back to a system event and so to a step of the use case. A use case step with no diagram means the design is incomplete; a diagram with no use case step means unrequested work.

**Q13.** Marking points:

- (a) At least eight conceptual classes with correct categories, including a description class. (3)
- (b) Domain model: correct associations with names, sensible multiplicities, simple attributes, no foreign keys or operations. (4)
- (c) SSD: black box, system events named by intent, external wallet system. (3)

Model answer: **(a) Conceptual classes.** Passenger (role of a person); BusCompany (organization, place of service); **RouteDescription** (description of things: from, to, fare, departure time, the same every day); Trip (noteworthy event: one bus run on one date); Bus (physical object); Seat (thing in a container: the bus); Booking (business transaction); Payment (business transaction); ETicket (record of a contract); PaymentAuthorizationService (other collaborating system: the wallet company). RouteDescription is the description class: the fare and departure time must be known even on days when no trip has been created yet, and repeating them in every Trip would be redundant.

**(b) Domain model.**

```mermaid
%% caption: Answer Q13 — Domain model for bus ticket booking
classDiagram
  class BusCompany {
    name : Text
  }
  class RouteDescription {
    fromCity : Text
    toCity : Text
    fare : Money
    departureTime : Time
  }
  class Trip {
    date : Date
  }
  class Bus {
    busNumber : Text
  }
  class Seat {
    seatNumber : Text
  }
  class Booking {
    dateTime : DateTime
  }
  class Payment {
    amount : Money
  }
  class Passenger {
    name : Text
    phone : PhoneNumber
  }
  BusCompany "1" -- "1..*" RouteDescription : Runs
  RouteDescription "1" -- "*" Trip : Describes
  Trip "*" -- "1" Bus : Uses
  Bus "1" *-- "1..*" Seat : Has
  Passenger "1" -- "*" Booking : Makes
  Booking "*" -- "1" Trip : Is-for
  Booking "*" -- "1" Seat : Reserves
  Booking "1" -- "0..1" Payment : Paid-by
  Booking "1" -- "0..1" ETicket : Confirmed-by
```

The multiplicities hold at one moment. A route describes many trips (one per day); each trip uses one bus. A bus is composed of its seats (they are removed with the bus). A booking is for exactly one trip and one seat; a seat has many bookings over different trips, all kept. A booking has `0..1` payment and e-ticket, because both are missing until the passenger pays. No attribute such as `tripID` or `seatNumber` appears in Booking: associations do that job. The fare is not repeated in Trip; it is reached through *Describes*.

**(c) SSD for Book Ticket.**

```mermaid
%% caption: Answer Q13 — SSD for Book Ticket
sequenceDiagram
  actor Passenger
  participant S as :BookingSystem
  participant W as :PaymentAuthorizationService
  Passenger->>S: SearchTrips(fromCity, toCity, date)
  S-->>Passenger: trips, free seats, fare
  Passenger->>S: SelectSeat(tripID, seatNumber)
  S-->>Passenger: booking summary, amount
  Passenger->>S: MakeWalletPayment(walletID, amount)
  S->>W: RequestPayment(walletID, amount)
  W-->>S: payment confirmed
  S-->>Passenger: e-ticket
```

The booking system is a black box; the Payment Authorization Service (the wallet company) is an external system, so it has its own lifeline. Events are named by intent: `SelectSeat`, not `ClickSeatIcon`. Parameters are data values the passenger supplies: `tripID` is the trip's code, defined in the glossary (unlike the domain model, where the link is an association, an SSD passes identifiers as data). The use case Book Ticket comes from the use case model of Unit 2; this SSD shows its main success scenario only.

**Q14.** Marking points:

- Partitions for Applicant, Admission Office and Accounts. (1.5)
- Initial and final nodes, actions as verb phrases, control flows. (1.5)
- Two decisions with complete guards, including the early end. (2)
- Fork and join for the parallel fee payment and ID card. (2)
- Explanation of each notation used. (3)

Model answer:

```mermaid
%% caption: Answer Q14 — Activity diagram for college admission
flowchart TB
  subgraph AP[Applicant]
    S(( )):::start --> A1(Submit form)
    A4(Take entrance test)
    A6(Pay fee)
  end
  subgraph AO[Admission Office]
    A2(Check eligibility) --> D1{ }
    A3(Inform applicant) --> E1((( ))):::stop
    A5(Mark test) --> D2{ }
    A7(Prepare ID card)
    A9(Enroll applicant) --> E2((( ))):::stop
    A10(Inform result) --> E3((( ))):::stop
  end
  subgraph AC[Accounts]
    A8(Record fee)
  end
  A1 --> A2
  D1 -- "[not eligible]" --> A3
  D1 -- "[eligible]" --> A4 --> A5
  D2 -- "[failed]" --> A10
  D2 -- "[passed]" --> F[fork]:::bar
  F --> A6 --> A8
  F --> A7
  A8 & A7 --> J[join]:::bar --> A9
  classDef start fill:#000,stroke:#000
  classDef stop fill:#000,stroke:#000,stroke-width:4px
  classDef bar fill:#000,stroke:#000,color:#fff
```

The diagram has three **partitions** (swimlanes), Applicant, Admission Office and Accounts. Each action sits in the partition of whoever does it, so every hand-over of work is visible (the applicant submits, the office checks).

The **initial node** (small filled circle) marks the start. Each **action** is a rounded rectangle named with a verb phrase, such as "Check eligibility". **Control flows** (arrows) show that the next action starts when the previous one ends.

The first **decision** (diamond) after "Check eligibility" has the guards `[eligible]` and `[not eligible]`. They are complete and do not overlap, so exactly one path is taken. The not-eligible path informs the applicant and reaches an **activity final node** (bull's-eye), ending the process early. The second decision, after marking the test, has `[passed]` and `[failed]`; the failed path informs the applicant and ends.

For passed applicants, a **fork** (thick bar) starts two flows at the same time: the applicant pays the fee, which accounts records, while the admission office prepares the ID card. The fork copies the flow, unlike a decision, which chooses one path. A **join** (thick bar) waits until *both* the fee is recorded and the card is ready; only then is the applicant enrolled, and the activity ends.

In Mermaid the fork and join are drawn as black boxes and the final node as a large filled circle; on paper, draw thick bars and bull's-eyes. The diagram shows *what* happens and *who* does it, which is why an activity diagram, rather than a sequence diagram, suits this business process.

**Q15.** Marking points:

- Definition of use-case realization, with UML collaboration notation. (1.5)
- The chain: use case → SSD → system operations → design sequence diagrams. (2)
- Relationship between sequence diagrams and use cases, with the EnterItem example. (2)
- Relationship between class diagrams and use cases: classes, methods, attributes, navigability, traceability. (2.5)
- Comparison of domain model and design class diagram. (2)

Model answer: A **use-case realization** describes how a particular use case is carried out within the design model by collaborating objects. It consists of interaction diagrams, usually sequence diagrams, for its scenarios, and the class diagrams of the classes they use. In UML it can be drawn as a collaboration (a dashed ellipse) linked to the use case by a realization arrow.

The realization is built from the analysis models. The use case text of Process Sale gives a system sequence diagram, which treats the system as a black box and lists the system events: `MakeNewSale`, `EnterItem(itemID, quantity)`, `EndSale` and `MakePayment(amount)`. Each system event is a system operation. For each system operation the designer draws a design sequence diagram, using the domain model for names.

**Sequence diagrams and use cases.** The use case has scenarios; each scenario has one SSD; each system event in it gets one design sequence diagram. For `EnterItem`, the design diagram starts with `EnterItem(itemID, quantity)` arriving at `:Register`. The register sends `GetProductDescription(itemID)` to `:ProductCatalog`, gets the description back, and sends `MakeLineItem(desc, quantity)` to `:Sale`, which creates a `:SalesLineItem`. So every message chain in the realization starts at a system event, and every system event comes from a step of the use case. This makes the design traceable: a step without a diagram means missing design; a diagram without a step means unrequested work.

**Class diagrams and use cases.** The design class diagram collects what the sequence diagrams need. Its **classes** are their participants (Register, ProductCatalog, Sale, SalesLineItem, ProductDescription). Its **methods** come from the messages each class receives: `Sale` receives `MakeLineItem`, so it has that method. Its **attributes** come mainly from the domain model (Sale's `dateTime`, ProductDescription's `price`). Its **navigability arrows** come from who sends messages to whom: Register sends to ProductCatalog, so it holds a reference to it. Because every class and method exists for some use case, a traceability matrix can show which classes serve Process Sale, Handle Returns or Manage Inventory, and which classes to check when a use case changes.

**Domain model versus design class diagram.**

| Criterion | Domain model | Design class diagram |
|---|---|---|
| Describes | Real-world concepts | Software classes |
| Operations | None | Methods from messages |
| Lines | Named associations, no arrows | Navigable associations with role names |
| Scope | All concepts the business needs | Classes needed by the realized use cases |
| Example | Customer, Cashier, Item present | Customer, Cashier, Item absent in iteration 1 |

The domain model inspires the design class diagram, giving a low representational gap: the software class `Sale` has the same name and meaning as the real sale. But the design class diagram is not just the domain model with methods added: it is shaped by the use-case realizations.

## Further reading
- Craig Larman, *Applying UML and Patterns: An Introduction to Object-Oriented Analysis and Design and Iterative Development*, 3rd edition. Domain models (conceptual classes, the category list, description classes, associations, attributes), domain model refinement (generalization, composition), system sequence diagrams, operation contracts, activity diagrams and use-case realizations, all on the NextGen POS case on which Sagarmatha Mart is based.
- Grady Booch, James Rumbaugh, Ivar Jacobson, *The Unified Modeling Language User Guide*. Why we model, the principles of modeling, and the UML notation for activity diagrams and collaborations.
- Grady Booch, Robert A. Maksimchuk, Michael W. Engle et al., *Object-Oriented Analysis and Design with Applications*, 3rd edition. The role of models in analysis and the classification of models.
- Perdita Stevens, Rob Pooley, *Using UML: Software Engineering with Objects and Components*, 2nd edition. Finding classes from noun phrases, class models, and activity diagrams explained gently.
