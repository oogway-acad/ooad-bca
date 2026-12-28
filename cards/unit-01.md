# Unit 1: Introduction — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 1.1 OOA, OOD and OOP | 60 min | Easy | "OOAD = drawing UML" | Add cash payment to the design |
| 1.2a Object and class | 25 min | Medium | identity vs equal state (`a == b`) | Predict Q7's output and explain |
| 1.2b Abstraction and encapsulation | 40 min | Hard | "encapsulation = getters and setters" | Q10: encapsulation with C# |
| 1.2c Modularity and hierarchy | 50 min | Medium | `SalesLineItem` inheriting from `Sale` | Q14 canteen case |
| 1.2d Polymorphism, interface and implementation | 40 min | Medium | abstraction vs interface | Add a gift voucher payment |
| 1.2e Object interaction | 25 min | Easy | one big object doing everything | Trace Process Sale as messages |

**Needs from before:** classes, objects, inheritance and `private` in C++/Java; what a requirement is (Software Engineering). **Sets up:** Unit 2 (UML notation for Figures 1.6 and 1.7, the Unified Process), Unit 3 (OOA), Unit 4 (OOD), Unit 5 (code and exceptions).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.1 OOA, OOD and OOP

*60 min · Session 1 · Easy*

::: keyidea
OOA finds the objects in the *problem*, OOD invents software objects and gives them responsibilities, and OOP writes those objects in code. Analysis is "doing the right thing"; design is "doing the thing right".
:::

**Open with.** Tell the Sagarmatha Mart story and the six Process Sale steps. Ask: "Who should calculate the total with VAT? The register? The printer?" Take three answers without judging them.

**Board example.** "From one requirement to code": 4 noodles at NPR 25, 1 cooking oil at NPR 290. OOA: register, sale, product, lines. OOD: the object with the information does the job, so `Sale` gets `GetTotal()`. Students check by hand (390.00 + 50.70 = 440.70) before you show Program 1.1. Then draw both halves of Figure 1.3 (steps vs things) and the comparison table.

**Ask the class.**

1. "A diagram shows `Register` sends `MakeLineItem(desc, 4)` to `Sale`. OOA, OOD, OOP or requirements?" → **OOD**. OOA means "any POS picture is analysis"; OOP means "brackets mean code".
2. "Output of OOA: a C# class `Register` or a written Process Sale story?" → **the story (use case)**. The class is OOP.
3. "Why is an OO POS easier to change when a payment method is added?" → **a new class; the code using payments does not change**. A structured POS edits every `if`/`else` on payment type.

::: misconception
"OOAD means drawing UML." Do the example on paper with no diagram at all: they can still decide `Sale` computes the total. The decision is the OOAD; the diagram only records it.
:::

**Check before moving on.** "Name the main output of OOA and of OOD." (use cases and domain model; class and interaction diagrams)

**Assign.**

- **Easy:** Practice Q1, Q8 (outline only).
- **Core:** Try box "Add cash payment to the design": which object works out the change, and write `CashPayment` for Program 1.1. *Rubric: right object with reason (2), asks the sale for its total (1), change NPR 59.30 (1).*
- **Stretch:** Practice Q9: compare structured and OO, with a judgement of when each fits.

**Use.** Notes 1.1, Figures 1.2 and 1.3, Program 1.1 · Exam: Q1, Q8, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2a Object and class

*25 min · Session 2 · Medium*

::: keyidea
An object has **state, behavior and identity**. Two objects with equal data are still two objects. A class is the description; each object is an instance of it.
:::

**Open with.** Two identical Wai Wai packets on a shelf: the same contents, but two packets. Writing your name on one does not mark the other.

**Board example.** Sale number 1043 at counter 2: state "3 line items, not yet paid", behavior "add a line item", identity keeps it *that* sale. Then the class vs object table (template vs instance; source code vs `new` at run time; one vs any number). Show Program 1.2: `a == b` is `False`, `a == c` is `True`, prices 50 and 45.

**Ask the class.**

1. ConcepTest 2: `d` is a new Biscuits at 45; `e = d;` then `e = new ProductDescription(...)`; `e.Price = 50m;` print `d.Price` → **45**. "50" means they missed that line 3 makes `e` refer to a new object; "False" mixes printing with comparing.
2. "Two objects have identical data. Are they the same object?" → **No; identity decides**. "Yes" is the equal-state error.
3. "Does a class have state?" → **No, only the kinds of data**. Objects hold actual values.

::: misconception
"`a == b` is `True` because the data is the same." C# `==` on classes compares references by default, like Java. Keep Program 1.1 on a side board; Programs 1.2, 1.3, 1.5 and 1.6 reuse its classes.
:::

**Check before moving on.** "Give the class and one object for a college library." (`Book`; the copy with accession number 2231)

**Assign.**

- **Easy:** Practice Q2, Q3.
- **Core:** Practice Q7: predict the four lines and explain each. *Rubric: True, True (1), 50, 50 (1), identity explained (1).*
- **Stretch:** Write a 4-line program where two names refer to one `Sale` and one change shows through both; explain it with "identity".

**Use.** Notes 1.2 Object and Class, Program 1.2, class vs object table · Exam: Q2, Q3, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2b Abstraction and encapsulation

*40 min · Session 2 · Hard*

::: keyidea
Abstraction *chooses* what the outside sees, for a given purpose. Encapsulation *hides and protects* the rest, so the object can keep its own rules (invariants).
:::

**Open with.** A toothpaste tube has color, weight, flavor, supplier, expiry date. The checkout keeps only item ID, description and price; the warehouse keeps quantity in stock and reorder level (Figure 1.4).

**Board example.** Program 1.3: `lineItems` is `private`; `AddLineItem` checks two rules (quantity at least 1; nothing added after the sale is complete). Class predicts the three output lines first: two "Rejected", then "Line items: 1, subtotal NPR 180.00". Uncommenting `sale.lineItems.Clear()` gives compile error CS0122.

**Ask the class.**

1. "Abstraction or encapsulation: `StockItem` keeps only the reorder level?" → **abstraction**. "Encapsulation" means hiding and choosing have blurred.
2. "`lineItems` is private?" → **encapsulation**.
3. "A `Sale` has a public `List<SalesLineItem> Items { get; set; }`. Can I set quantity −4?" → **Yes, so nothing is protected**. Getters and setters alone are not encapsulation.

::: misconception
"Encapsulation = a private field with a public getter and setter for each." A public setter lets anyone change anything. Encapsulation offers *meaningful operations* (`AddLineItem`, `Complete`) that keep the rules.
:::

**In-class activity (15 min, projected interactive).** Run 1001 × 4, 1002 × 3, 1003 × 2, `EndSale()`. Stop before each step: class predicts total (NPR 418.10) and change from NPR 500 (NPR 81.90). Reset, untick **Encapsulation**, set line 1's quantity to −4 with direct access. "What is the total now? Which two rules are broken?"

**Check before moving on.** "Name the two invariants `Sale` guards in Program 1.3." (quantity at least 1; no items after completion)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Practice Q10. *Rubric: definition (1), benefit/invariants (1), C# with private field and check (2), what it prevents (1).*
- **Stretch:** Practice Q12: judge the teammate's `Sale` and propose a better design.

**Use.** Notes 1.2 Abstraction and Encapsulation, Figure 1.4, Program 1.3 · Interactive: Process Sale: objects at work · Exam: Q6, Q10, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2c Modularity and hierarchy

*50 min · Sessions 3–4 · Medium*

::: keyidea
A good module is **cohesive** (one job) and **loosely coupled** (few dependencies). Hierarchy orders abstractions: **is-a** (generalization, inheritance) and **part-of** (aggregation).
:::

**Open with.** Figure 1.5: Sales, Catalog, Payments, Inventory. "The Payments team adds a new wallet. Do they touch Catalog?" No, so a large team works in parallel. In C#, a module is a namespace or an assembly.

**Board example.** Figure 1.6, read aloud: hollow triangle "is a kind of" (`CashPayment`, `CardPayment`, `WalletPayment` → `Payment`); filled diamond "is made of" (`Sale` and `SalesLineItem`, composition); plain arrow "refers to" (`SalesLineItem` → `ProductDescription`, an association, not a hierarchy).

**Ask the class.**

1. ConcepTest 3: "Which pair is part-of?" A `CashPayment`/`Payment` · B `SalesLineItem`/`Sale` · C `SalesLineItem`/`ProductDescription` · D `Register`/Store's address → **B**. A confuses kind-of with part-of; C misses that the plain arrow only refers.
2. "Write one is-a and one part-of pair from the POS." → **`CardPayment` is a `Payment`; `SalesLineItem` part of `Sale`**.

::: misconception
`SalesLineItem` made to inherit from `Sale`. Use the sentence test: "A line item is a kind of sale" sounds wrong, so it is not inheritance. "A line item is part of a sale" sounds right: aggregation/composition.
:::

**In-class activity (25 min, groups of 3-4).** Canteen case (Q14): underline nouns alone (5); agree five classes with "knows/does" and one is-a and one part-of with Figure 1.6 symbols (10); `Payment`/`CashPayment`/`WalletPayment` sketch and where encapsulation protects the order (5); two groups present, class checks "really part-of, or just a reference?" (5).

**Check before moving on.** "What makes a module good?" (cohesive, loosely coupled)

**Assign.**

- **Easy:** Practice Q11 (outline the two kinds).
- **Core:** Practice Q14 in full. *Rubric: five classes (2.5), is-a and part-of (2), encapsulation and polymorphism with C# (3), OOA/OOD/OOP (2.5).*
- **Stretch:** Redesign the Q12 `Sale` into cohesive classes and say what changes when Khalti is added.

**Use.** Notes 1.2 Modularity and Hierarchy, Figures 1.5 and 1.6 · Exam: Q11, Q13, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2d Polymorphism, interface and implementation

*40 min · Sessions 3–4 · Medium*

::: keyidea
Polymorphism: the same message makes objects of different classes respond in their own ways. Interface is the outside view (*what*); implementation is the inside view (*how*). Users depend only on the interface.
:::

**Open with.** At the end of a sale the register tells the payment "authorize yourself". Cash works out change; card asks the Payment Authorization Service; wallet sends a request to the phone.

**Board example.** Program 1.4: ask "Which `Authorize()` runs?" before showing output (change NPR 81.90 for cash). Dynamic binding picks the override at run time. Contrast with an `if`/`else` chain on type. Then Program 1.5: `Sale` knows only `ITaxCalculator`; 2 × 150 gives NPR 339.00 with `VatCalculator`, NPR 300.00 with `NoTaxCalculator`.

**Ask the class.**

1. ConcepTest 4: "VAT becomes 15%. Which code changes?" → **only `VatCalculator`**. `Sale.GetTotal()` means they think the user holds the rule; `ITaxCalculator` confuses what with how; "every class" is the structured ripple.
2. "QR payment is added. Which lines of Program 1.4 change?" → **a new `QrPayment : Payment` class and the list; the loop does not**.
3. "Is `ITaxCalculator` an abstraction, an interface or both?" → **both**. Abstraction is a thinking step; a C# `interface` records that choice.

::: misconception
"Abstraction and interface are the same word." Abstraction decides what matters for a purpose; `interface` is one language tool for writing that decision down.
:::

**Check before moving on.** "First payment becomes `new CashPayment(400m, 418.10m)`. First line printed?" (`Cash: NPR 400.00 is less than NPR 418.10, refused`)

**Assign.**

- **Easy:** Practice Q4, Q5.
- **Core:** Try box "Add a gift voucher": write `GiftVoucherPayment`, and say which lines outside it change. *Rubric: correct subclass and `base` call (1), `Authorize()` output exact (1), only the list changes (1), loop and `Payment` unchanged (1).*
- **Stretch:** Add a third implementation of `ITaxCalculator` to Program 1.5 (for example a flat NPR 10 per sale) and show that `Sale` does not change.

**Use.** Notes 1.2 Polymorphism and Interface and implementation, Programs 1.4 and 1.5 · Exam: Q4, Q5, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2e Object interaction

*25 min · Sessions 3–4 · Easy*

::: keyidea
Objects get work done by sending **messages** to each other; a message is a request to run an operation (in C#, a method call). No single big object does Process Sale.
:::

**Open with.** "Does the register know prices?" No. So who must it ask? Let students guess before drawing. Then say: a message is just a method call, and a sequence diagram is a picture of those calls in time order. Unit 2 teaches the full notation; today we only read arrows.

**Board example.** Trace Figure 1.7: Cashier → `EnterItem(1001, 4)` → Register; Register → `GetProductDescription(1001)` → ProductCatalog; Register → `MakeLineItem(desc, 4)` → Sale; Sale creates `SalesLineItem`. Then Program 1.6 (4 noodles, 3 soaps, 2 biscuits): students name the message at each step. Subtotal 370.00, VAT 48.10, total 418.10, change 81.90.

**Ask the class.**

1. "Who creates the `SalesLineItem`?" → **`Sale`**. "Register" means they missed the part-of link.
2. "Which object knows the price of item 1001?" → **`ProductCatalog`** (through the `ProductDescription`). "Register" means they expect one object to know everything.
3. "In a sequence diagram, which way does time run?" → **downwards**.

::: misconception
"One `Register` class should do everything." Show that each object does a small job it is suited for: the catalog finds products, the sale adds up its lines, the register only passes requests on. The sale's list stays private even here (encapsulation).
:::

**Check before moving on.** "Name the two messages the register sends for one `EnterItem`." (`GetProductDescription` to the catalog; `MakeLineItem` to the sale)

**Assign.**

- **Easy:** Draw Figure 1.7 from memory for item 1002 × 3.
- **Core:** Practice Q13, object-interaction and polymorphism paragraphs. *Rubric: definition (1), POS example with real messages (1.5), each object's job named (1).*
- **Stretch:** Write the full Q13 answer (all six concepts) in 500 words.

**Use.** Notes 1.2 Object interaction, Figure 1.7, Program 1.6 · Exam: Q13.
