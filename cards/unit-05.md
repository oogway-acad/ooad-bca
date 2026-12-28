# Unit 5: Object Oriented Implementation — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 5.1 Structured vs OO implementation | 60 min | Easy | "classes in the code = OO" | Q7: one change, two programs |
| 5.2a Class diagram to class definitions | 85 min | Medium | missing reference attributes | Q8: `SalesLineItem` from its box |
| 5.2b Interaction diagram to method bodies | 110 min | Hard | which message goes in which method | Q11: `Register` and `Sale` methods |
| 5.3a Reverse engineering a class diagram | 60 min | Medium | "the recovered diagram is the design" | Q9: what is lost |
| 5.3b Legacy code and recovered sequence diagrams | 65 min | Medium | static vs dynamic analysis | Recover `Sale.GetTotal` |
| 5.4a try, catch, finally and propagation | 90 min | Hard | statements after a failed call are skipped | Q10: propagation in C# |
| 5.4b throw vs throw ex, checked exceptions, using | 55 min | Medium | `throw ex;` looks harmless | Try box "Log and re-throw" |
| 5.4c Exceptions in layers and in UML | 135 min | Hard | "catch everything to be safe" | Q12, Q13 Handle Returns |

**Needs from before:** Unit 1 (encapsulation, polymorphism, `decimal` for money), Unit 4 (DCD, interaction diagrams, Creator, Expert, visibility, Adapter, `break` fragment, Sale state machine); Java exceptions. **Sets up:** students' major projects; the end of the course.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.1 Structured vs OO implementation

*60 min · Session 1 · Easy*

::: keyidea
Structured code is organized around *steps acting on shared data*; OO code around *objects that own their data*. So changes stay local and the code mirrors the design.
:::

**Open with.** Two students write the same billing program. Six months later: a second counter, wallets, a member discount. One changes a few classes in an afternoon; the other rewrites half. Same language.

**Board example.** Program 5.1: parallel arrays, one global sale, `FindProduct` returns `-1`; total NPR 418.10. Program 5.2 beside it: two registers sell at once; Register 2's oil is 290 + 37.70 = **NPR 327.70**. Draw Figure 5.2 and ask "Where does the sale's data live in each?" Then pairs list every place the 5% member discount for biscuits touches in each program before you show the four steps.

**Ask the class.**

1. "Where does the sale's data live in Program 5.1, and in 5.2?" → **global arrays; private fields of each `Sale`**.
2. "`FindProduct` returns `-1` and a caller forgets to check. What happens?" → **`prices[-1]` throws `IndexOutOfRangeException`** (in C, a wrong price silently); the error shows far from its cause.
3. "Is structured code wrong?" → **No; it fits small, stable scripts**. The case for OO is change and size.

::: misconception
"Using a language with classes makes the program OO." One huge `static class` with public arrays is structured code in OO clothing. OO means data hidden in objects and work shared by messages.
:::

**Check before moving on.** "One change that is local in the OO version but spread out in the structured one?" (member discount; a second counter)

**Assign.**

- **Easy:** 5.1 Check question 3: one program you would still write structured, with a reason.
- **Core:** Practice Q7. *Rubric: structured defined (1), OO defined (1), change spread out (1), same change local (1), three criteria compared (1).*
- **Stretch:** List the changes Program 5.1 needs to run two counters, and explain why Program 5.2 needs none.

**Use.** Notes 5.1, Programs 5.1 and 5.2, Figure 5.2, comparison table · Exam: Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.2a Class diagram to class definitions

*85 min · Sessions 2 and 4 · Medium*

::: keyidea
Every DCD part has a fixed C# translation (Table 5.1). **Reference attributes come from association lines**, not the class box: the role name becomes the field name; multiplicity picks its type.
:::

**Open with.** Project Figure 5.4; name each mark: `-`, `+`, arrowhead (who holds the reference), role name. Forward engineering = diagrams to code (Figure 5.3).

**Board example.** "Writing SalesLineItem from its class box", students first: `-quantity : Integer` → `private readonly int quantity;`; arrow to `ProductDescription` (`1`, role `description`) → field set in the constructor; `create(desc, quantity)` → constructor; Program 5.3 prints **NPR 100.00**. Multiplicity: `1` → field; `0..1` → `Payment?`; `*`/`1..*` → `List<T>`; lookup by key → `Dictionary`.

**Ask the class.**

1. ConcepTest 1: "`Sale --> "1..*" SalesLineItem : lineItems`. Which code?" → **`private readonly List<SalesLineItem> lineItems = new();`**. Single field: ignores multiplicity; field in `SalesLineItem`: arrow read backwards; public settable list: breaks encapsulation.
2. "`SalesLineItem`'s box shows only `quantity`. Why a `description` field?" → **from the association line**.
3. "Can `List<T>` enforce the `1..*` lower bound?" → **No**; code must check, e.g. refuse `EndSale()` on an empty sale.

::: misconception
Missing reference attributes. Students finger-trace each Figure 5.4 line: every navigable line = one field in the class at the tail.
:::

**In-class activity (15 min, projected interactive).** `Sale → SalesLineItem`: predict field and constructor for `1..*`, `0..1`, `1`, then **navigable both ways**: which class gains a field? End with "Reset to the design".

**Check before moving on.** "Field for `Store --> "1" ProductCatalog : catalog`?" (`private readonly ProductCatalog catalog;`)

**Assign.**

- **Easy:** Practice Q3, Q4.
- **Core:** Practice Q8. *Rubric: box to class, types (1), visibility (1), associations and multiplicity (1.5), operations and constructor (1), example (0.5).*
- **Stretch:** `Sale` from Figure 5.4, fields only.

**Use.** Notes 5.2, Table 5.1, Figure 5.4, Program 5.3, collections table · Interactive: Class diagram to C# mapper · Exam: Q3, Q4, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.2b Interaction diagram to method bodies

*110 min · Sessions 3–4 · Hard*

::: keyidea
**Each message an object receives is a method; the messages it sends during that activation are its statements, in order.** `create` becomes `new`; `loop` becomes `foreach`. Implement least-coupled classes first and test each as you go.
:::

**Open with.** Cover all lifelines but one in Figure 5.5 with paper; students write only the visible object's method. Then move the paper.

**Board example.** Figure 5.5 from `Register`'s view: `catalog.GetProductDescription`, then `currentSale!.MakeLineItem`. From `Sale`'s view: `lineItems.Add(new SalesLineItem(...))`. Pairs write `MakeNewSale`, `EndSale`, `MakePayment` (Figure 5.6) and `GetTotal` (Figure 5.7), then compare with Program 5.4: **total 418.10, change 81.90**. Then the "Uses / Level" table and Figure 5.8 (Payment, ProductDescription first; Store last).

**Ask the class.**

1. ConcepTest 2: "In which method does `new SalesLineItem(description, quantity)` belong?" → **`Sale.MakeLineItem`**. "`Register.EnterItem`" thinks the first object does everything; "the constructor" confuses receiver with sender.
2. "Why `payment?.Amount ?? 0m` in `GetBalance`?" → **`0..1`: no payment yet means amount 0**.
3. "Why can `SalesLineItem` be tested before `Sale`, but not `Register`?" → **`SalesLineItem` uses only `ProductDescription`; `Register` needs `Sale`**.

::: misconception
"Forward engineering means a tool generates all the code." A DCD has no method bodies; generated skeletons are empty. The logic comes from Figures 5.5–5.7. And when coding reveals details, update the diagram too.
:::

**Check before moving on.** "State the rule that turns an interaction diagram into a method body." (message received = method; messages sent = statements, in order)

**Assign.**

- **Easy:** Try box "Add Sale.LineCount from the design" (`lineItems.Count`, Expert).
- **Core:** Practice Q11. *Rubric: mapping rule (2), `EnterItem` with visibility (2), `MakeLineItem` (1), both `MakePayment`s (2), order with reasons (2), testing (1).*
- **Stretch:** Program 5.5 style: write two test-first checks for a sale of 2 toothpastes, with hand-worked expected values.

**Use.** Notes 5.2 Interaction diagram to method bodies, order of implementation, test-first, Figures 5.5–5.8, Programs 5.4–5.5 · Exam: Q1, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.3a Reverse engineering a class diagram

*60 min · Session 5 · Medium*

::: keyidea
Reverse engineering applies Table 5.1 backwards. The result pictures the **code**, not the **design**: lower bounds, ownership and reasons for decisions are lost.
:::

**Open with.** Sagarmatha Mart buys a second shop: 40,000 lines of C#, no diagrams, programmers gone. Four reasons: understand legacy code, check code against design, update documents, plan a redesign.

**Board example.** Code-to-diagram rules ("Table 5.1 backwards"). Figure 5.9 and Program 5.6 (reflection), four steps only, then Figure 5.10 beside Figure 5.4; students spot differences: `1..*` became `*`; composition a plain association; `Store`'s properties attributes; `VatRate` and `Add` missing; `Money` became `Decimal`.

**Ask the class.**

1. ConcepTest 3: "A tool reads `private readonly List<SalesLineItem> lineItems = new();`. What can it show correctly?" → **association `Sale --> "*" SalesLineItem` named `lineItems`**. "`1..*`": the type records no lower bound; "composition": code does not say who owns whom; "Expert": reasons do not live in code.
2. "Where must the `1..*` rule live instead?" → **in enforcing code, a test, or design documents**.

::: misconception
"Reverse engineering gives back the design." A building photo shows walls, not why they are there. It is raw material a designer cleans up with domain knowledge and people.
:::

**In-class activity (7 min, alone then compare).** "Recovering a class diagram by hand": draw `Refund` from its code: `-reason : String`, `Refund --> "1" Sale : originalSale` (multiplicity added by a person), `Refund --> "*" SalesLineItem : returnedLines`, `+GetAmount() : Money`; drop the two pass-through properties.

**Check before moving on.** "Two things lost recovering a class diagram from code?" (lower bound of `1..*`; composition; reasons)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** Practice Q9. *Rubric: picture of code, not design (1), four losses with examples (3), how gaps are filled (1).*
- **Stretch:** Reverse-engineer `Register` (Program 5.4) by hand; list what you added beyond the code.

**Use.** Notes 5.3 (why, rules table, tools, what is lost), Figures 5.9–5.10, Program 5.6 · Exam: Q2, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.3b Legacy code and recovered sequence diagrams

*65 min · Session 6 · Medium*

::: keyidea
Understand legacy code **big structure first**, then one area at a time. Recover behavior by **static analysis** (calls become messages, `foreach` a `loop`, `new` a `create`) or **dynamic analysis** (record a real run).
:::

**Open with.** "40,000 lines, one week. Where do you start?" Then the five steps: collect what exists; package or component diagram first; class diagrams per area; sequence diagrams for key use cases; compare with business needs, then forward-engineer.

**Board example.** "Recovering the sequence diagram for Register.EndSale and MakePayment": students draw it from three code lines (`BecomeComplete()`, `MakePayment(amount)`, `create(amount)`): exactly Figure 5.6. Pairs recover `Sale.GetTotal` and compare with Figure 5.11: the extra detail is VAT rounding.

**Ask the class.**

1. "Static or dynamic analysis to find which `Authorize()` runs for a wallet payment?" → **dynamic**: polymorphism decides at run time. "Static" thinks the code names the subclass.
2. "Recovered diagram shows `Register --> SalesLineItem`; Figure 5.4 has none. Meaning?" → **`Register` uses line items directly: design broken** (Creator gave that to `Sale`); refactor.
3. "Dynamic analysis's limit?" → **only the path for the inputs tried**.

::: misconception
"Reverse engineering means decompiling others' software to copy it." That is the security meaning. In OOAD it recovers a model of code you may maintain, usually your organization's.
:::

**Check before moving on.** "Why `*`, not `1..*`, in the recovered `Sale` diagram?" (a `List<T>` can be empty; the lower bound is a domain rule)

**Assign.**

- **Easy:** Recover `Register.EnterItem`'s sequence diagram from Program 5.4; compare with Figure 5.5.
- **Core:** Recover `Refund.GetAmount`'s sequence diagram from the Refund code, statically. *Rubric: lifelines (1), `loop` over `returnedLines` (1), `GetSubtotal()` messages (1).*
- **Stretch:** Five steps to understand the second shop's POS before adding wallet payments.

**Use.** Notes 5.3 (legacy process, code to sequence diagram), Figure 5.11 · Exam: Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.4a try, catch, finally and propagation

*90 min · Sessions 7–8 · Hard*

::: keyidea
An exception is an **object** thrown where a problem is detected. It **propagates** up the call stack to a matching `catch`; methods between end at once, after their `finally` (which also runs normally).
:::

**Open with.** The cashier types 9999; the wallet server does not reply. Return codes are easily ignored, mixed with results, hard to pass up; exceptions fix that.

**Board example.** Program 5.7, predict first: "Added … 100.00"; "Bad quantity"; "Unknown item"; "scanner ready" every time. Catch rules: specific types, specific before general, never empty. Figure 5.12: `PosException` → `ItemNotFoundException` (carries `ItemId`). Program 5.8, call stack drawn for 9999.

**Ask the class.**

1. "`EnterItem` throws for 9999. Is 'Main: item 9999 added' printed?" → **No: the rest of the `try` is skipped**. "Yes" sees an `if` that returns.
2. "Remove the top-level `try`/`catch`. At 9999?" → **unhandled: message, stack trace, program ends; 1003 never scanned**. Whether `finally` runs then is not promised [verify].
3. "`finally` is for?" → **clean-up that must always run**.

::: misconception
Exceptions as "an `if` that jumps". Act it out: three students are `Main`, `Register`, `ProductCatalog`; the catalog throws a paper ball down; without a matching `catch`, pass it on and stop, but still say your `finally` line.
:::

**In-class activity (17 min, projected interactive).** Items `1001, 9999, 1003`, Register **no catch**, Main catch, `finally` on: predict, **Step**. Register **catch and handle**: "Which line is now false?" (item 9999 added). **catch, log and throw;**: order of log, `finally`, Main lines?

**Check before moving on.** "Program 5.8 without `finally`: which line goes?" ("Register: display refreshed", every item; program still finishes)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q10. *Rubric: propagation and call stack (1.5), C# example (1.5), methods between end, `finally` runs (1), unhandled case (1).*
- **Stretch:** `PaymentDeclinedException : PosException`, constructor taking message and inner exception.

**Use.** Notes 5.4 (return codes, try/catch/finally, custom exceptions), Figure 5.12, Programs 5.7–5.8 · Interactive: Exception propagation stepper · Exam: Q5, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.4b throw vs throw ex, checked exceptions, using

*55 min · Sessions 8–9 · Medium*

::: keyidea
`throw;` re-throws the **same** exception with its original stack trace; `throw ex;` restarts the trace where you are. C# has **no checked exceptions**: list them in XML comments and the design. `using` calls `Dispose()` even after an exception.
:::

**Open with.** "The shop wants every unknown item logged at the register, but the cashier must still be told to scan again. How does the register log *and* pass it on?"

**Board example.** Program 5.9 output: `throw;` trace `GetProductDescription <- EnterItem <- <Main>$`; `throw ex;` trace `EnterItem <- <Main>$`: the log now points at the wrong method (rule CA2200). Then Java vs C#: no `throws` in headers; use `/// <exception cref="ItemNotFoundException">`. Then the `ReceiptPrinter` with `using var receipt = new StreamWriter(path);`: the compiler turns it into `try`/`finally`.

**Ask the class.**

1. "`throw;` or `throw ex;` after logging? Why?" → **`throw;`: keeps where the error really happened**. "Same thing" means they missed the stack trace.
2. "Where does a C# method declare which exceptions it throws?" → **nowhere in the signature; in XML comments and the design**. Looking for `throws` is a Java habit.
3. "What does `using` guarantee?" → **`Dispose()` runs when the block ends, normally or by an exception**.

::: misconception
"`throw ex;` and `throw;` are the same." Both re-throw, but `throw ex;` discards the origin. Say the Java difference once (checked vs unchecked) and move on.
:::

**In-class activity (10 min, pairs).** Try box "Log and re-throw": write the last statement of the `catch`, predict the full output for 1001, 9999, 1003, then confirm on the stepper page.

**Check before moving on.** "One `catch` order question: `catch (Exception)` first, then `catch (ItemNotFoundException)`. What happens?" (compile error: the second block is unreachable)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Try box "Log and re-throw", items 3–4. *Rubric: `throw;` (1), log line before `finally` (1), top-level message last (1).*
- **Stretch:** Rewrite `ReceiptPrinter.Save` with an explicit `try`/`finally` that does what `using` does.

**Use.** Notes 5.4 throw versus throw ex, Checked exceptions, Releasing resources, Program 5.9 · Exam: Q6, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.4c Exceptions in layers and in UML

*135 min · Sessions 9–11 · Hard*

::: keyidea
**Catch only where you can act. Translate at layer boundaries** (the adapter turns `TimeoutException` into `PaymentUnavailableException`). **One last handler at the top.** Validate expected problems; don't throw. In UML, an exception is a `break` frame.
:::

**Open with.** Stepper on **catch and handle**: the program says "item 9999 added". A silent wrong bill is worse than an error message.

**Board example.** Figure 5.13, then Program 5.10: who prints each line, and why `Register` has no `catch` (it cannot fix a network fault)? 418.10 × 100 = 41810 paisa in the log. Layer table. `int.TryParse`, `TryGetValue` for expected problems. Figure 5.14: `break` frame; `MakeLineItem` skipped.

**Ask the class.**

1. ConcepTest 4: "Where is `TimeoutException` caught and translated?" → **`WalletGatewayAdapter`**. "`Register`" couples domain to wallet library; "UI only" ties UI to a vendor type; "nowhere" confuses "don't catch what you can't fix" with "never catch".
2. "`catch (Exception) { }` around `MakePayment`. How could it lose money?" → **a refused payment is swallowed; the sale looks paid**.
3. "Cash below the total: exception?" → **No: a rule `Sale` enforces** (guard `[amount >= total]`).

::: misconception
"Catch everything everywhere, to be safe." A `catch` that cannot fix the problem hides it. Larman: Convert Exceptions; Name the Problem Not the Thrower [verify].
:::

**In-class activity (30 min, groups of 3-4).** Handle Returns (Q13): DCD for `ReturnsDesk`, `Refund`, `Sale`, `SalesLineItem`, code `Refund` (8); `ProcessReturn` (8); two exceptions, thrower, catching layer (8); two groups present: "Every arrow a field? Every catch useful?" (6).

**Check before moving on.** "Which layer translates a technical exception, which shows it to the cashier?" (technical services; UI)

**Assign.**

- **Easy:** "Designing the errors for Make Payment", steps 1–4, own words.
- **Core:** Practice Q12. *Rubric: error vs exception (1.5), try/catch/finally (2), custom classes (2), layers and `throw;` (2.5), UML (1.5), when not to throw (0.5).*
- **Stretch:** Practice Q13 in full.

**Use.** Notes 5.4 (where to catch, expected problems, UML), Figures 5.13–5.14, Program 5.10 · Exam: Q12, Q13.
