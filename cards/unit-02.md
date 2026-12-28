# Unit 2: Unified Modeling Language (UML) — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 2.1 What UML is, and its history | 60 min | Easy | "UML is a method" | Q8: history of UML |
| 2.2a Building blocks and class notation | 60 min | Medium | reading multiplicity and visibility | Q2, Q4 and Check Q3 |
| 2.2b The six class relationships | 120 min | Hard | a diamond for every "has" | Try box "Read the notation" with C# |
| 2.3 UML diagrams | 60 min | Medium | activity vs sequence diagram | Q9: classify the 14 diagrams |
| 2.4a Include, extend, use case generalization | 65 min | Hard | «extend» read as inheritance | Q13 bus ticket case |
| 2.4b Generalization and specialization of classes | 40 min | Medium | subclass for every adjective | Q10 payments diagram |
| 2.5 Iterative development and the UP | 75 min | Hard | phases mapped onto waterfall | Q12: four UP phases |

**Needs from before:** Unit 1 (is-a and part-of, Figures 1.6 and 1.7, Programs 1.3 and 1.4); waterfall from Software Engineering. **Sets up:** Unit 3 (use cases, domain model, activity and system sequence diagrams), Unit 4 (design diagrams), Unit 5 (UML to C# and back).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.1 What UML is, and its history

*60 min · Session 1 · Easy*

::: keyidea
UML is the standard *language* of OO modeling, made by merging Booch, OMT and OOSE, and owned since UML 1.1 (1997) by the OMG. It says how to draw a design, not how to find a good one.
:::

**Open with.** Five students draw "the design" in five notations: clouds, boxes, arrows meaning "calls" or "inherits". Ask "What would fix this?" An electrician in Pokhara reads a plan drawn in Biratnagar because the symbols are standard.

**Board example.** The four jobs (visualizing, specifying, constructing, documenting) with one POS example each. Then draw the Figure 2.2 timeline as you talk: method wars; Booch (design), OMT (analysis), OOSE (use cases); Rumbaugh joins Booch 1994; Jacobson joins 1995; OMG adopts UML 1.1 in 1997; UML 2.x, 2.5.1 latest [verify].

**Ask the class.**

1. "We use UML, so we don't need a process." What is wrong? → **UML is a language, not a process**; the team still needs the UP or Scrum. Agreeing means they mix up UML and UP.
2. "Which method gave UML the use case?" → **OOSE, Ivar Jacobson**. "Booch" means they know only the most famous name.
3. "Can you run a class diagram?" → **No; UML is not a programming language**. Tools generate only skeletons.

::: misconception
"UML means drawing every diagram in full before coding." That is the blueprint style, not a rule. Larman's three uses: sketch (most common), blueprint, programming language (rare). For exams the date anchors are 1994–95 at Rational and UML 1.1 in 1997; do not test the other years.
:::

**Check before moving on.** "Name the three methods merged into UML and their authors." (Booch: Booch; OMT: Rumbaugh; OOSE: Jacobson)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** Practice Q8, 250 words. *Rubric: method wars (1), three methods with strengths (1.5), unification (1), OMG and UML 1.1 (1), UML 2.x (0.5).*
- **Stretch:** In 150 words, say why one standard owned by the OMG beat three notations owned by their authors.

**Use.** Notes 2.1, Figure 2.2, the three-methods table · Exam: Q1, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.2a Building blocks and class notation

*60 min · Session 2 · Medium*

::: keyidea
Things are UML's *nouns*, relationships its *verbs*, diagrams its *sentences*. A class box has name, attributes and operations; visibility and multiplicity add the exact detail.
:::

**Open with.** "sale the line contains item": English words, no rules, no meaning. UML also needs words *and* rules.

**Board example.** Figure 2.3: four kinds of thing (structural, behavioral, grouping = package, annotational = note). Then Figure 2.4. Students read each line aloud in one sentence: "One `Sale` contains one or more `SalesLineItem`s and owns them; each line item is described by exactly one `ProductDescription`." Visibility `+ - # ~`; static underlined; abstract in italics.

**Ask the class.**

1. "What does `0..1` between `Sale` and `Payment` say?" → **a sale has zero or one payment (none until paid)**. "Exactly one" means they ignore the lower bound.
2. "`{quantity >= 1}`: which extensibility mechanism?" → **a constraint**. "Tagged value" mixes up the two brace forms; tagged values are `{name = value}`.
3. "Is a package a structural thing?" → **No, a grouping thing** (the only one).

::: misconception
"Constraints are new rules." `{quantity >= 1}` is the same invariant Program 1.3 checked in code, now written in UML. Put the two side by side on the board.
:::

**Check before moving on.** "Name the four kinds of thing." (structural, behavioral, grouping, annotational)

**Assign.**

- **Easy:** Practice Q2, Q4.
- **Core:** Write one stereotype, one tagged value and one constraint for the POS, and draw `Payment` as a full class box with visibility. *Rubric: stereotype in «» (1), tagged value `{name = value}` (1), constraint as a rule (1), class box correct (2).*
- **Stretch:** Draw `Register` with three compartments, one static member and correct operation syntax.

**Use.** Notes 2.2 Things, Class notation, Rules and common mechanisms, Figures 2.3 and 2.4 · Exam: Q2, Q4.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.2b The six class relationships

*120 min · Sessions 3–4 · Hard*

::: keyidea
Association, aggregation, composition, generalization, realization, dependency. **The symbol at the end of the line carries the meaning.** When unsure, a plain association is safer than a wrong diamond.
:::

**Open with.** "Biscuits exist whether or not they are in the Dashain offer, and can be in two offers. A line item dies with its sale." Same "has", two diamonds.

**Board example.** Figure 2.5 beside Program 2.1. Hand-check first: 4 × 25 + 2 × 45 = 190, VAT 24.70, total NPR 214.70, change NPR 285.30. Point at `Promotion.Add` (shared: aggregation), `MakeLineItem` (owned: composition), `GetTotal(tax)` (parameter only: dependency).

**Ask the class.**

1. ConcepTest 1: "`Sale.GetTotal(ITaxCalculator tax)`, no field. The line is?" → **dependency (dashed arrow)**. "Association" thinks any use is a lasting link; "realization" confuses using with implementing.
2. "`Printer.Print(Sale s)`, no fields?" → **dependency**.
3. "Draw the end symbols for composition and generalization." → **filled diamond at the whole; hollow triangle at the parent**.

::: misconception
The triangle drawn at the child. Read each arrow as a sentence from its tail: "CashPayment *is a kind of* Payment"; the triangle sits where the sentence ends. For diamonds ask: "Does the whole create and own it?" (filled) "Does it live alone and get shared?" (hollow) Neither: association. Only a parameter: dependency.
:::

**In-class activity (13 min, projected interactive).** Class votes on each of the twelve items before you click; stop at item 2 (Dashain offer): hollow or filled, which end? For each miss the class says the "is part of" / "is a kind of" sentence aloud.

**Check before moving on.** "Why is `Promotion`'s diamond hollow but `Sale`'s filled?" (products shared and live alone; line items owned by one sale)

**Assign.**

- **Easy:** Practice Q3, Q7.
- **Core:** Try box "Read the notation", items 2 and 3, with C# for each line. *Rubric: composition read correctly (1), deletion effect (1), generalization + C# (1), dependency + C# (1).*
- **Stretch:** Draw three links from your major project and justify each in one sentence.

**Use.** Notes 2.2 Relationships and From notation to code, Figure 2.5, Program 2.1 · Interactive: UML relationship drill · Exam: Q3, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.3 UML diagrams

*60 min · Session 5 · Medium*

::: keyidea
Each diagram is one view of one model. UML 2.5 has 14 types: seven **structure** (what exists) and seven **behavior** (what happens), four of them interaction diagrams.
:::

**Open with.** A house in Bhaktapur has a floor plan, an elevation, an electrical plan and a plumbing plan: one house, many views. `Sale` exists once in the model but can appear on ten diagrams.

**Board example.** Students sort the 14 names into two columns before you reveal Figure 2.6. Then the tour: use case (Figure 2.7), object (Figure 2.8, the same sale as Program 2.1), state machine (Figure 2.9: EnteringItems → AwaitingPayment → Paid, or Cancelled), activity (Figure 2.10). Say what the real UML symbol looks like for each.

**Ask the class.**

1. ConcepTest 2: "After a refund is paid, can it still be cancelled? Which diagram?" → **state machine of `Refund`**. "Class diagram" thinks a `status` attribute shows allowed changes; "sequence" reads "events in time" as messages.
2. "Which diagram shows hardware nodes?" → **deployment**.
3. "Which interaction diagram shows time order most clearly?" → **sequence** (time runs down).

::: misconception
"A sequence diagram is an activity diagram turned sideways." Activity shows *what steps*, no owner needed; sequence shows *who asks whom*. Hold up Figure 2.10 and Figure 1.7 side by side. Old exam questions about "the nine UML diagrams" mean the UML 1.x list.
:::

**Check before moving on.** "Name two structure and two behavior diagrams." (e.g. class, deployment; use case, activity)

**Assign.**

- **Easy:** Practice Q9, the classification part only.
- **Core:** Practice Q9 in full. *Rubric: 7 + 7 split (1), interaction diagrams as a sub-group (1), purpose of five diagrams (3).*
- **Stretch:** For your major project, write five team questions and the diagram that answers each, as in the worked example.

**Use.** Notes 2.3, Figures 2.6–2.10, diagram purpose table · Exam: Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.4a Include, extend, use case generalization

*65 min · Sessions 6 and 8 · Hard*

::: keyidea
**Include**: always performed, shared, arrow from the base. **Extend**: optional, at an extension point, arrow *to* the base, which does not know about it. The arrow starts at the use case that knows about the other.
:::

**Open with.** Process Sale and Handle Returns both look up the product: write it twice, fix it twice. A loyalty discount happens only if the customer shows a card.

**Board example.** Process Sale «include» Look Up Product; Apply Loyalty Discount «extend» Process Sale at "before payment", condition *[customer shows a membership card]*. The include/extend table (function call vs plug-in). Read Figure 2.11 aloud: Supervisor is a kind of Cashier; Pay by Cash is a kind of Make Payment.

**Ask the class.**

1. ConcepTest 3: "A customer *may* ask for gift-wrap." → **Gift Wrap «extend» Process Sale, arrow from Gift Wrap**. «include» confuses optional with always; "Process Sale «extend» Gift Wrap" has the arrow backwards.
2. "ATM: Withdraw Cash always runs Validate PIN?" → **include, from Withdraw Cash to Validate PIN**.

::: misconception
"«extend» means `extends` in Java." Write `class CashPayment extends Payment` next to Apply Loyalty Discount «extend» Process Sale and cross out the link. "Is a kind of" between use cases is generalization (hollow triangle). Also: include only real shared steps, not every step.
:::

**In-class activity (30 min, groups of 3-4).** Bus ticket case (Q13): underline actors and use cases alone (5); draw (a) with one «include», one «extend» and the agent's generalization, arrows checked by "who knows about whom" (10); (b) five classes (10); (c) phases and first use case in three lines (5).

**Check before moving on.** "Which way does the «include» arrow point?" (from the base to the included use case)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q13. *Rubric: use case diagram (3.5), class diagram (3.5), UP plan (3).*
- **Stretch:** Try box "Model returns", item 2: supervisor approval above NPR 5,000.

**Use.** Notes 2.4 Include, Extend, Generalization of actors and use cases, Figure 2.11 · Exam: Q5, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.4b Generalization and specialization of classes

*40 min · Session 6 · Medium*

::: keyidea
Same relationship, two directions of thinking: **generalization** is bottom-up (common features into a superclass), **specialization** is top-down (a subclass adds or changes). A subclass must pass the **100% rule** and the **is-a rule**, and differ in a way that matters.
:::

**Open with.** Cash, card and wallet all have an amount and can be authorized: generalize to `Payment`. Milk and bread get 20% off on the expiry day: specialize `ProductDescription`.

**Board example.** Figure 2.12, then Program 2.2. Ask "What price does the milk print?" before the output: 80% of 110 = **NPR 88.00**; bread keeps 60.00; biscuits 45.00. The loop never asks "is this perishable?": polymorphism.

**Ask the class.**

1. "Should `LargeCashPayment` (over NPR 10,000) be a subclass?" → **No**: passes both rules but has no new attributes, associations or behavior. "Yes" means they subclass for every adjective.
2. "`PaymentReceipt` a subclass of `Payment`?" → **No; it fails the is-a rule**, use an association.
3. "`GiftVoucherPayment`?" → **Yes**: voucher code, authorized differently.

::: misconception
"Generalization and specialization are drawn differently." Both are a hollow triangle at the superclass; only the order of thinking differs. An abstract superclass (italics) has no objects: no "plain payment" at the counter. Several subclasses sharing one triangle form a generalization set, which may carry `{complete, disjoint}`.
:::

**Check before moving on.** "State the 100% rule." (all of the superclass's attributes and associations apply to the subclass)

**Assign.**

- **Easy:** Try box "Model returns", item 3 (`CashRefund`, `LargeRefund`).
- **Core:** Practice Q10. *Rubric: generalization (1), specialization (1), diagram with abstract superclass (1.5), when to subclass (1.5).*
- **Stretch:** Add a `GiftVoucherPayment` to Figure 2.12 and justify it with all three tests.

**Use.** Notes 2.4 Generalization and specialization of classes, When is a subclass justified?, Figure 2.12, Program 2.2 · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.5 Iterative development and the UP

*75 min · Sessions 7–8 · Hard*

::: keyidea
The UP builds software in short **timeboxed iterations**, each ending in a working increment, risk and core architecture first. Four phases end in milestones that are decision points, **not waterfall stages**.
:::

**Open with.** In waterfall the owner first sees the POS after eight months; by then the wallet API and VAT rules have changed. Could they see a working piece in month one?

**Board example.** Figure 2.13 (one iteration), then Figure 2.14 and the phase table. Plan: 1 week inception, 3-week iterations, 2 E + 3 C + 1 T. Class predicts milestone weeks: **1, 7, 16, 19**. Owner sees a cash sale at week 4. Then the disciplines table: phases are time, disciplines are kinds of work.

**Ask the class.**

1. ConcepTest 4: "Which work is done in elaboration?" → **requirements, design, coding and testing, with the core architecture and wallet payment in real code**. "Only diagrams" maps it onto a waterfall design phase; "beta testing" confuses it with transition.
2. "Why does wallet payment go in elaboration?" → **risk: it depends on an outside API**.
3. "13 weeks instead of 19 with 2-week iterations: same project?" → **No; each timebox holds less work**.

::: misconception
"Inception = requirements, elaboration = design, construction = coding, transition = testing." Show the disciplines table: Implementation is Medium in elaboration. If elaboration has no code, it is not elaboration.
:::

**In-class activity (15 min, projected interactive).** At 2 weeks, class predicts Lifecycle Architecture (week 5) and Product Release (week 13), then steps with "Next →". Tick "Compare with waterfall": when does the owner first see a working sale?

**Check before moving on.** "Name the four phases and the milestone after elaboration." (Inception, Elaboration, Construction, Transition; Lifecycle Architecture)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Practice Q12. *Rubric: four phases with goals, outputs, milestones (6), use-case driven (1), architecture-centric (1), iterative and incremental with timeboxing (2).*
- **Stretch:** Practice Q11: compare with waterfall and explain "risk-driven".

**Use.** Notes 2.5, Figures 2.13 and 2.14, phase and discipline tables · Interactive: UP iterations of the Sagarmatha Mart POS · Exam: Q6, Q11, Q12.
