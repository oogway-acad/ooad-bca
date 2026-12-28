# Unit 4: Object Oriented Design — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 4.1 What design adds | 60 min | Easy | "design = drawing the class diagram" | Q2: knowing vs doing |
| 4.2a Creator and Information Expert | 70 min | Medium | reciting the rule without the "because" | Q7: Creator in full |
| 4.2b Low Coupling, Controller, High Cohesion | 110 min | Hard | choosing between two designs that both work | Q10: redesign the bad `Register` |
| 4.2c Adapter, Factory, Factory Method | 60 min | Hard | Larman's Factory vs GoF Factory Method | Q9: payment gateway adapter |
| 4.2d Singleton | 25 min | Medium | "just a global with a nice name" | Program 4.3 traced line by line |
| 4.2e Observer | 45 min | Medium | `Sale` calling the screen directly | Q6: move `RemovePropertyListener` |
| 4.3 Designing for visibility | 40 min | Medium | visibility read as `public`/`private` | Q3 and Check Q3 |
| 4.4 CRC cards | 55 min | Easy | one responsibility = one method | CRC cards for Handle Returns |
| 4.5 State diagrams | 100 min | Hard | guard vs event; states named as actions | ReturnRequest state diagram |
| 4.6 Sequence and communication diagrams | 95 min | Hard | `alt` for every `if`; order by layout | Q11: EndSale with fragments |
| 4.7 Component and deployment diagrams | 60 min | Medium | component vs artifact vs node | Q14: both diagrams for the POS |

**Needs from before:** Unit 1 (encapsulation, polymorphism, interfaces), Unit 2 (UML notation, state machine sketch Figure 2.9), Unit 3 (SSD system operations, domain model, Figures 3.16–3.17). **Sets up:** Unit 5 (design to C# and back; exceptions and the `break` fragment).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.1 What design adds

*60 min · Session 1 · Easy*

::: keyidea
OOD is assigning **responsibilities** (knowing and doing) to software objects and designing the messages between them. Analysis found what exists; design decides who knows and does what.
:::

**Open with.** The cashier scans biscuits. Code must find the price, create a line, update the total. "Which class gets each job?" Analysis cannot answer; design must.

**Board example.** "Listing the responsibilities of EnterItem" (1003 × 3, NPR 45): the class lists the seven jobs before you reveal them (receive the request, find the description, create the line, link it, know the subtotal NPR 135, know the running total, present the result). Keep them on a side board for Session 3. Then Figure 4.4: UI, domain, technical services; each layer calls only the one below.

**Ask the class.**

1. "Knowing or doing: `Register` coordinates the end of a sale?" → **doing**. "Knowing" means they think coordination is information.
2. "Why must the UI not compute the total?" → **business logic leaks into the UI; a kiosk or mobile app would have to repeat it**.
3. "A class diagram has methods that appear in no interaction diagram. What might be wrong?" → **nobody decided who calls them**; methods come from messages.

::: misconception
"Design means drawing the class diagram." Its methods come from deciding *who does what*, which happens in interaction diagrams. Draw those first, or at the same time. And design adds classes the shop never had (`ServicesFactory`).
:::

**Check before moving on.** "Name one knowing and one doing job of `Sale`." (knows its line items; creates a `SalesLineItem`)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** For `EndSale`, list every knowing and doing responsibility, as in the EnterItem example. *Rubric: at least two knowing (1), at least two doing (1), each correctly classified (1).*
- **Stretch:** Write the OOA vs OOD table from memory and add one typical mistake for each column.

**Use.** Notes 4.1, Figures 4.2–4.4, OOA vs OOD table · Exam: Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2a Creator and Information Expert

*70 min · Sessions 2 and 4 · Medium*

::: keyidea
**Creator:** B creates A if B contains, records, closely uses, or has the initializing data for A (prefer *contains*). **Expert:** give a job to the class that has the information. Spread-out information means spread-out responsibility.
:::

**Open with.** A pattern is a named problem–solution pair with contraindications. Its name passes a whole design idea in a few words: "make `Sale` the creator".

**Board example.** Figure 4.5: `Register` asks `Sale` to `MakeLineItem`; `Sale` creates the line (rule 1, contains); `Register` creates `Sale` (rule 2, records). Then Figure 4.6 and the expert table: `Sale` knows the total, `SalesLineItem` the subtotal, `ProductDescription` the price.

**Ask the class.**

1. ConcepTest 1: "Who knows the subtotal of 3 biscuits × NPR 45?" → **`SalesLineItem`** (knows quantity and description). "`Sale`" is "the big object does the sums"; "`Register`" is a bloated controller.
2. "Who is the expert for the grand total, and why?" → **`Sale`: it knows its line items**.
3. "Should `Sale` save itself to the database because it has the data?" → **No**: Expert's contraindication; it would mix SQL with business logic.

::: misconception
Reciting "Sale creates SalesLineItem" without a reason. Insist on the exam sentence: "X gets job J by pattern P, because …". Marks in Q7 go to the "because". Creator is about software relationships, not who creates it in real life.
:::

**Check before moving on.** "Name two Creator rules." (contains; records; closely uses; has the initializing data)

**Assign.**

- **Easy:** Practice Q1; Try box "Who knows the number of items?" (answer: 6).
- **Core:** Practice Q7. *Rubric: problem (1), solution with four rules (2), POS example (1), contraindication: Factory (1).*
- **Stretch:** Assign three of the seven EnterItem jobs using Creator and Expert only, with one "because" each.

**Use.** Notes 4.2 Creator, Information Expert, Figures 4.5–4.6 · Exam: Q1, Q7, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2b Low Coupling, Controller, High Cohesion

*110 min · Sessions 3–4 · Hard*

::: keyidea
**Controller:** the first object beyond the UI that receives a system operation and *delegates*. **Low Coupling** and **High Cohesion** are judges: when two designs both work, prefer fewer dependencies and focused classes.
:::

**Open with.** `MakePayment(amount)` arrives at `Register`. Who creates the `Payment`? Draw both designs of Figure 4.7; the class counts the classes coupled to `Payment`: **two** in Design 1, **one** in Design 2.

**Board example.** Figure 4.8: the button calls `register.EnterItem(1003, 3)`. Facade controller (`Register`, few operations) vs use-case controller (`ProcessSaleHandler`, many). Cohesion degree table. Then Program 4.1: class predicts total and change first: **NPR 819.25, NPR 180.75**.

**Ask the class.**

1. "Why is Design 2 better?" → **only `Sale` knows `Payment`; `Register` stays a coordinator** (Low Coupling and High Cohesion). Both pass Creator; Low Coupling breaks the tie.
2. "Is coupling to `List<T>` bad?" → **No: stable elements are fine**; worry about unstable ones like an outside tax system.
3. "Name the two kinds of controller." → **facade and use-case (session)**.

::: misconception
"The controller should do the work, since it receives the request." That is a bloated controller: cure it with more controllers and delegation to experts. "Low coupling means no coupling": objects must collaborate.
:::

**In-class activity (12 min, projected interactive).** First four questions as a class; vote by hand before each choice. For "Who creates the Payment in MakePayment?" count coupled classes first. In the tutorial students finish all eight, aiming for 7/8 at first try.

**Check before moving on.** "Which pattern: who receives `EndSale`?" (Controller: `Register`)

**Assign.**

- **Easy:** Practice Q8, outline.
- **Core:** Practice Q10 (the bad `Register`). *Rubric: low cohesion (1), high coupling (1), patterns broken (2), better design (1).*
- **Stretch:** Practice Q12.

**Use.** Notes 4.2 Low Coupling, Controller, High Cohesion, Figures 4.7–4.8, Program 4.1 · Interactive: GRASP: who should be responsible? · Exam: Q8, Q10, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2c Adapter, Factory, Factory Method

*60 min · Sessions 5, 6 and 8 · Hard*

::: keyidea
**Adapter:** wrap each outside component in a class that implements *our* interface. **Factory:** a fabricated object decides which class to create. **Factory Method (GoF):** a *subclass* decides, by overriding.
:::

**Open with.** The shop buys a tax product; next year it may switch. One works in paisa, another returns price *with* VAT. "How does `Sale` survive the switch unchanged?"

**Board example.** Figure 4.9 and Program 4.2: both adapters give **NPR 94.25** on NPR 725.00. Ask why `SajiloVatAdapter` needs `Math.Round` before showing output (`double`: 819.2499999999999). Then `ServicesFactory` reads `TaxCalculator = SajiloVat`. Then Program 4.4 and the comparison table. Write on the board for the unit: "Factory = another object decides. Factory Method = a subclass decides."

**Ask the class.**

1. ConcepTest 2: "In Program 4.4, what decides that `CashCheckout` creates a `CashPayment`?" → **`CashCheckout` overrides `CreatePayment`**. "A setting read by `ServicesFactory`" confuses it with Larman's Factory.
2. "Name target, adapter and adaptee in Program 4.2." → **`ITaxCalculatorAdapter`; `HimalTaxProAdapter`/`SajiloVatAdapter`; `HimalTaxPro`/`SajiloVat`**.
3. "Two wallet companies. Which pattern, how many new classes?" → **Adapter, two adapters** (a factory creates the right one).

::: misconception
"Patterns everywhere." Ask: "Would you write an adapter for the shop's own `Sale` class?" No variation, no adapter. Every pattern adds classes; use it only when its problem is present.
:::

**Check before moving on.** "One difference between Factory and Factory Method." (delegation to another object vs inheritance)

**Assign.**

- **Easy:** Try box "A third tax product": write `TaxSathiAdapter` and its output line.
- **Core:** Practice Q9. *Rubric: problem (1), solution (1), class diagram (1), C# (1), benefit (1).*
- **Stretch:** Add `CardCheckout` to Program 4.4 and state its output line.

**Use.** Notes 4.2 Adapter, Factory, Factory versus GoF Factory Method, Figure 4.9, Programs 4.2 and 4.4 · Exam: Q9, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2d Singleton

*25 min · Session 5 · Medium*

::: keyidea
A **Singleton** keeps its only instance itself: a **private constructor** and a **static `Instance`** give every caller the same object. Use it rarely, for things that truly must be one.
:::

**Open with.** Many classes in different layers need the `ServicesFactory`. Pass it as a parameter everywhere? Clumsy. We want exactly one, reachable from anywhere.

**Board example.** Program 4.3. The class predicts the four output lines first: `Same factory object: True`, `Adapter in use: SajiloVat adapter`, `Same adapter object: True` (the `??=` creates once, then reuses), `Tax on NPR 725.00 = NPR 94.25`. Remove the `//` before `new ServicesFactory()` to show error CS0122. Larman marks a singleton with a small `1` in the box corner.

**Ask the class.**

1. "Why is the `ServicesFactory` constructor private?" → **so no other class can make a second one**. "For security" means they mix it up with hiding data.
2. "What does `??=` do in Program 4.3?" → **creates the adapter on the first call, returns the stored one afterwards**.
3. "Is a Singleton just a global variable?" → **It shares the dangers, but also guarantees one instance and controls creation**.

::: misconception
"Singleton is a convenient way to avoid passing parameters." Its costs: hidden dependencies grow, and unit tests cannot easily swap in a test version. Good uses: a factory, the one receipt printer connection.
:::

**Check before moving on.** "Which two things in the code make a class a Singleton?" (a private constructor; a static `Instance` that returns the one object)

**Assign.**

- **Easy:** Explain each output line of Program 4.3 in one sentence.
- **Core:** Make `Store` a Singleton (as Program 4.6 does) and say which kind of visibility other classes get to it. *Rubric: private constructor (1), static `Instance` (1), global visibility named (1).*
- **Stretch:** Name one POS class that should *not* be a Singleton and explain why, using a contraindication.

**Use.** Notes 4.2 Singleton, Program 4.3, GoF side-by-side table · Exam: Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2e Observer

*45 min · Session 6 · Medium*

::: keyidea
**Observer** (Publish-Subscribe): the publisher keeps a list of subscribers behind an interface and notifies them all on a change, **never naming their classes**. Messages flow domain → UI; the dependency points UI → domain.
:::

**Open with.** The cashier screen and the customer pole display both show the total; next month a loyalty panel. If `Sale` calls `screen.Show(total)`, every new display means editing `Sale`.

**Board example.** Figures 4.10–4.11, then Program 4.5. Trace: 3 biscuits → **152.55** on both; 2 toothpastes → **491.55** on both; pole unsubscribes; cooking oil → **819.25** on the screen only. `Sale` did not change when the pole left.

**Ask the class.**

1. "Why does `Sale` not change when a loyalty panel is added?" → **it knows only `IPropertyListener`**.
2. "`Sale` calls `cashierScreen.ShowTotal(total)`. Problem and fix?" → **domain coupled to UI; use Observer**.
3. "Name the publisher, the subscriber interface and one subscriber in Program 4.5." → **`Sale`, `IPropertyListener`, `CashierScreen`**.

::: misconception
"Observer means the publisher calls the screen." If `Sale`'s code contains the name of a UI class, it is not Observer. Contraindications: never-removed subscribers leak memory; do not rely on notification order.
:::

**In-class activity (15 min, projected interactive).** Subscribe screen and pole, add 3 biscuits and 2 toothpastes; stop before each step and ask what each display shows. Unsubscribe the pole, subscribe the loyalty panel, add 1 cooking oil: predict all three first. Finish with "Replay Program 4.5".

**Check before moving on.** "In C#, which language feature builds Observer in?" (`event`, with `+=` and `-=`)

**Assign.**

- **Easy:** Practice Q6 (3 lines; last line `[Cashier screen] Total: NPR 819.25`).
- **Core:** Add a `LoyaltyPanel : IPropertyListener` to Program 4.5 that prints points (1 per NPR 100 of total). *Rubric: implements the interface (1), subscribes (1), `Sale` unchanged (1).*
- **Stretch:** Practice Q13 part (c): SMS and e-mail notifiers.

**Use.** Notes 4.2 Observer, Figures 4.10–4.11, Program 4.5 · Interactive: Observer: sale total and its displays · Exam: Q6, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.3 Designing for visibility

*40 min · Sessions 7–8 · Medium*

::: keyidea
For A to send a message to B, A needs a **reference** to B: by **attribute** (long-lived), **parameter** or **local** variable (short-lived), or **global** access (rare, usually a Singleton).
:::

**Open with.** "You can only call someone whose phone number you have. A `public` number you never saved is no use." Visibility asks how A got B's number, and for how long.

**Board example.** The four-kinds table and Figure 4.12 in `EnterItem`: `catalog` field (attribute); `desc` from the catalog (local); `MakeLineItem(desc, …)` (parameter for `Sale`); the line stores `desc` (parameter becomes attribute); `Store.Instance` (global). Program 4.6 prints subtotal NPR 245.00. Then "Checking visibility for MakePayment in Program 4.1".

**Ask the class.**

1. ConcepTest 3: "`desc = catalog.GetProductDescription(itemID)` in `Register`: visibility to `desc`?" → **local**. "Attribute" confuses the field `catalog` with what it returns; "global" mixes visibility with `public`.
2. "Why is attribute visibility the most common?" → **objects have long-lived relationships and talk many times**.
3. "How did `Register` get the catalog?" → **constructor parameter stored in a field: parameter → attribute**. "It just has it" means they skip where references come from.

::: misconception
"Visibility means public or private." Here it means having a reference at run time. "Make everything global" hides dependencies and hurts testing; prefer attribute visibility set through constructors. The visibility check also finds design bugs early: if `Register` kept a new `Payment` in a local variable and never passed it on, `Sale` could not compute the balance.
:::

**Check before moving on.** "Name the four kinds of visibility." (attribute, parameter, local, global)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** `Sale` sends a message to `ProductCatalog` with no field, parameter or local of that type. Give two fixes and pick one. *Rubric: attribute fix (1), parameter fix (1), justified choice (1).*
- **Stretch:** Try box "Visibility in the Observer program", items 2–3.

**Use.** Notes 4.3, Figure 4.12, Program 4.6, MakePayment visibility example · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4 CRC cards

*55 min · Sessions 7–8 · Easy*

::: keyidea
A CRC card holds one class: **Class** name, **Responsibilities** (left), **Collaborators** (right). Role-playing scenarios with cards is a fast team way to find and test a design before drawing it.
:::

**Open with.** Interaction diagrams are slow and one person holds the pen. Index cards and role-play let four people try a design in the first hour and throw away bad ideas cheaply (Beck and Cunningham, 1989).

**Board example.** The `Sale` card (six responsibilities with collaborators). Then read the CRC session for Process Sale as a short play by four students (Asha, Bikash, Chandani, Dipesh): nobody holds tax, so they add `ITaxCalculatorAdapter`; creating the Payment moves from Register to Sale (Low Coupling). Six cards became seven.

**Ask the class.**

1. "One card has eleven responsibilities and nine collaborators. What does that tell you?" → **low cohesion, high coupling: split it, move jobs to experts**.
2. "Why no space for attributes and method signatures?" → **cards work at the level of responsibilities; keeps the session fast**.
3. "Are CRC cards a UML diagram?" → **No**; results are recorded in UML afterwards.

::: misconception
"Each responsibility is one method." A responsibility may need several methods, and one method may serve several responsibilities. Keep the cards at the level of *knows* and *does*.
:::

**In-class activity (30 min, groups of 4, cards).** Handle Returns: write cards for Register, Sale, ProductCatalog, ProductDescription, ReturnLineItem, Refund (5); role-play returning 2 damaged toothpastes, lifting the active card (12); rerun with a refund above NPR 5,000 (5); two groups show ReturnLineItem and Refund: "Who created the ReturnLineItem, by which Creator rule?" (8).

**Check before moving on.** "Name the two columns of a CRC card." (responsibilities, collaborators)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Try box "CRC cards for Handle Returns": ReturnLineItem and Refund cards, and who creates a ReturnLineItem. *Rubric: two responsibilities each with collaborators (2), creator with Creator rule (1).*
- **Stretch:** One advantage of CRC cards over sequence diagrams, and one the other way round.

**Use.** Notes 4.4, Figure 4.13, CRC vs interaction diagrams table · Exam: Q4.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.5 State diagrams

*100 min · Sessions 9–10 · Hard*

::: keyidea
A state diagram shows one **state-dependent** object: its states, the events it accepts in each, and transitions labelled `event [guard] / action`. It turns directly into an enum, a state field and checks in each method.
:::

**Open with.** A cashier presses *Pay* before scanning; another adds an item to a paid sale. Rules about *order*: a class diagram cannot show them.

**Board example.** Figure 4.14 and its state-transition table. `EnterItem` is a self-transition; `EndSale [items > 0]`; `MakePayment(amount) [amount >= total] / record payment`. Program 4.7: class predicts each "rejected" line first (152.55 total; `MakePayment(100)` guard false). Then composite state Figure 4.15: one `SupervisorLock` arrow leaves the whole *Open* box.

**Ask the class.**

1. ConcepTest 4: "*AwaitingPayment*, total 152.55, `MakePayment(100)`?" → **stays in *AwaitingPayment***: guard false. "*Paid*" reads the event and ignores the guard; "*Cancelled*" invents a rule.
2. "`EndSale` with no items: which part of the label stops it?" → **the guard `[items > 0]`**.
3. "Self-transition vs event with no arrow?" → **self-transition is accepted and its action runs; no arrow means not accepted**.

::: misconception
"A guard is an event." The event triggers; the guard is only checked then. And states named as actions ("Calculate total"): ask "Can the sale *be* in it for a while?" If not, it is an action.
:::

**In-class activity (12 min, projected interactive).** Predict the final state and rejected count for EnterItem(1003, 3), EndSale, MakePayment(100), EnterItem(1001, 1), MakePayment(200), Cancel; then "Run sequence". Reset, `EndSale()` with no items.

**Check before moving on.** "Why does `ProductDescription` need no state diagram?" (state-independent: same answer whatever happened before)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Try box "State diagram for a return" (two `RequestRefund` arrows). *Rubric: initial and final states (1), guards at NPR 5,000 (2), Approve/Reject (1), self-transition for `AddItem` (1).*
- **Stretch:** Practice Q13 part (b): BookCopy state diagram.

**Use.** Notes 4.5, Figures 4.14–4.16, Program 4.7 · Interactive: Sale state machine · Exam: Q5, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.6 Sequence and communication diagrams

*95 min · Sessions 10–12 · Hard*

::: keyidea
Both show the same messages. **Sequence:** time runs down; frames (`alt`, `opt`, `loop`, `break`, `par`) show logic. **Communication:** objects anywhere, links, **decimal numbers** (1, 1.1) for order and nesting.
:::

**Open with.** Drawing `MakeLineItem` from `Register` to `Sale` *is* the design decision. A sequence diagram is a cricket scorecard; a communication diagram is a map of who passes to whom.

**Board example.** Figure 4.17 (`alt [item found]`, `loop` over `lineItems[i]`). Operator table (`ref` is an interaction use, not an operator). Figure 4.17a: `opt` loyalty, `break` declined, `par` print and stock. Then "Reading code into fragments": a `foreach` becomes `loop`, a `throw` that ends the operation becomes `break`, an `if` with no else becomes `opt`. Finally Figure 4.6 turned into Figure 4.19: `1 *[each line]: GetSubtotal()`, `1.1: Price`.

**Ask the class.**

1. "Frame for 'if the customer has a loyalty card, add points'?" → **`opt`**; "for each line item" → **`loop`**. `alt` means "every `if` needs an `alt`".
2. "In Figure 4.17a the card is declined. Which later messages are sent?" → **None; `break` skips the rest, so no receipt**.
3. "Message 2.1.3: nested in? Previous in the same call?" → **2.1; 2.1.2**.

::: misconception
"In a communication diagram the layout shows the order." Cover the layout with paper: only the numbers must still tell the order. And an SSD is not a design sequence diagram: one shows *what* reaches the system, the other *how* objects handle it.
:::

**Check before moving on.** "Which operator for 'at most three PIN tries', and how written?" (`loop(1, 3) [PIN wrong]`)

**Assign.**

- **Easy:** Try box "Communication diagram for EnterItem" (message 2.1).
- **Core:** Practice Q11. *Rubric: lifelines (1), `break` (1), `loop` (1), `opt` (1), explanation (1).*
- **Stretch:** Practice Q12: MakePayment as sequence and communication diagrams.

**Use.** Notes 4.6, Figures 4.17–4.19, operator table, sequence vs communication table · Exam: Q11, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.7 Component and deployment diagrams

*60 min · Sessions 11–12 · Medium*

::: keyidea
**Component diagram:** replaceable software parts joined by provided (lollipop) and required (socket) interfaces. **Deployment diagram:** nodes (devices, execution environments), artifacts on them, and communication paths.
:::

**Open with.** The third branch opens. The IT manager asks: "Can we replace the tax module alone, without rebuilding everything?" and "What runs on the counter PCs, what on the store server, and what talks to the Payment Authorization Service over the internet?" Class and interaction diagrams answer neither.

**Board example.** Figure 4.20: `Sales` requires `ITaxCalculatorAdapter`, `TaxAdapters` provides it: the Adapter idea at component scale. Figure 4.21: `.exe`/`.dll` in the .NET runtime on each counter PC; database and `InventoryService.dll` on the store server; «USB» printer and card terminal; «HTTPS» to the Payment Authorization Service. Then the new-branch example; ask step 5 first.

**Ask the class.**

1. "Store server fails. Can counters still take wallet payments?" → **Yes: direct HTTPS path; sales cannot be saved until it is back**.
2. "Is the .NET runtime a device, execution environment or artifact?" → **execution environment**. "Device" means software vs hardware is unclear.
3. "Printer by USB: which diagram? Swappable tax module?" → **deployment; component**.

::: misconception
Component vs artifact vs node, one line: component = logical part, artifact = file, node = machine or runtime. `TaxAdapters.dll` manifests `TaxAdapters` and runs in the .NET runtime on a counter PC. Also, a component is not just a class: it is a larger, replaceable unit reached only through its interfaces.
:::

**Check before moving on.** "Provided vs required interface, from Figure 4.20?" (`TaxAdapters` provides `ITaxCalculatorAdapter`; `Sales` requires it)

**Assign.**

- **Easy:** List the components, nodes and paths for Q14 (outline only).
- **Core:** Practice Q14. *Rubric: component diagram (3), deployment diagram (3), elements explained (2), questions each answers (2).*
- **Stretch:** Practice Q13 part (d): SMS adapters, factory and singleton.

**Use.** Notes 4.7, Figures 4.20–4.21, component vs deployment table · Exam: Q14.
