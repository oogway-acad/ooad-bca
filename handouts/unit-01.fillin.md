# Unit 1: Introduction

## Session 1: OOA, OOD and OOP; structured vs OO (1.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Complete the table of the three OO activities.

| Activity | It asks | Main output |
|-------------|-------------------------------------|-----------------------------------|
| OOA (analysis) | What is the {{problem}}? | {{use cases}}, {{domain model}} |
| OOD (design) | How will {{software objects}} solve it? | class and {{interaction}} diagrams |
| OOP (programming) | How do we build it in code? | {{C# classes}} |

**2.** Analysis is "doing the {{right thing}}"; design is "doing the {{thing right}}". The {{problem domain}} is the real-world area the software serves. OOAD is OOA and {{OOD}} together.

**3.** Design rule from the worked example: give each job to the object that has the {{information}}. So `SalesLineItem` works out its own {{subtotal}}, and `Sale` works out the subtotal, the VAT and the {{total}}.

**4.** Hand check: 4 noodles @ NPR 25 and 1 cooking oil @ NPR 290.
Subtotal = {{390.00}}. VAT 13% = {{50.70}}. Total = {{440.70}}. Money in C# uses the type {{decimal}}.

**5.** Structured development decomposes a system by {{functions}} (steps) acting on shared data; OO development decomposes it by {{objects}} that hold their own data and operations. In OO, a change usually stays inside {{one class}}.

**6.** Exit ticket: give one reason an OO POS is easier to change than a structured one.

::: answer 3
A new payment method is one new class behind a common `Payment` type, and the code that uses payments does not change. In a structured POS, every function with an `if`/`else` on the payment type must be found and edited.
:::

## Session 2: Object, class, abstraction, encapsulation (1.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Every object has {{state}} (the data it holds now), {{behavior}} (what it can do) and {{identity}} (what makes it *this* object, even if the data is the same).

**2.** A class is a {{description}} of a set of objects; each object is an {{instance}} of it. An object is created at run time with {{new}}.

**3.** Complete the output of Program 1.2.

```csharp
var a = new ProductDescription(1003, "Biscuits", 45m);
var b = new ProductDescription(1003, "Biscuits", 45m);
var c = a;
Console.WriteLine(a == b);    // {{False}}
Console.WriteLine(a == c);    // {{True}}
c.Price = 50m;
Console.WriteLine(a.Price);   // {{50}}
Console.WriteLine(b.Price);   // {{45}}
```

**4.** {{Abstraction}} shows only the characteristics that matter *for a given purpose*. The POS view of a toothpaste tube keeps item ID, description and {{price}}; the inventory view keeps quantity on hand and {{reorder level}}.

**5.** {{Encapsulation}} keeps data and operations together and hides the inner details. A rule that must always hold for an object is an {{invariant}}. In Program 1.3 the line-item list is {{private}}, so the only way in is `AddLineItem`.

**6.** Interactive page: 1001 × 4, 1002 × 3, 1003 × 2. Total = NPR {{418.10}}; change from NPR 500 = NPR {{81.90}}.

**7.** Exit ticket: name the two rules (invariants) that `Sale` guards in Program 1.3.

::: answer 2
A quantity is at least 1, and nothing is added after the sale is complete.
:::

## Session 3: Modularity, hierarchy, polymorphism, interaction (1.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A good module is {{cohesive}} (one job) and {{loosely coupled}} (depends on few other modules). In C#, a module is a namespace or an {{assembly}}.

**2.** Hierarchy is a ranking of abstractions. "Is-a" is {{generalization}} (built with inheritance; hollow triangle). "Part-of" is {{aggregation}} (filled diamond = {{composition}}). Sentence test: "X is a {{kind}} of Y" → is-a; "X is a {{part}} of Y" → part-of.

**3.** Polymorphism: the same {{message}} makes objects of different classes respond in their own way. The real class is chosen at {{run time}} (dynamic binding).

**4.** Users depend on the {{interface}} (what, outside view), not the {{implementation}} (how, inside view). If VAT changes to 15%, only {{VatCalculator}} changes.

**5.** Complete the trace of Program 1.6 (4 noodles, 3 soaps, 2 biscuits; NPR 500 cash).

| Step | Message | Result (NPR) |
|----|----------------------------|-------------------------|
| 1 | `MakeNewSale()` | current sale set |
| 2 | `EnterItem(1001, 4)` | 4 × 25 = 100.00 |
| 3 | `EnterItem(1002, 3)`, `(1003, 2)` | {{180.00}}, {{90.00}} |
| 4 | `EndSale()` | subtotal {{370.00}}, VAT {{48.10}}, total {{418.10}} |
| 5 | `MakePayment(500m)` | change {{81.90}} |

In step 2 the register first sends {{GetProductDescription(1001)}} to the catalog, then {{MakeLineItem}} to the sale.

**6.** Exit ticket: Sagarmatha Mart adds a QR payment. Which line(s) of Program 1.4 change?

::: answer 3
Only the list gets a new `QrPayment` entry, plus the new class `QrPayment : Payment` with its own `Authorize()`. The `foreach` loop and `Payment` do not change (polymorphism).
:::

## Session 4: Tutorial: practice and exam technique (1.1, 1.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Cash Try box: `CashPayment` works out the change and asks the {{Sale}} for its total. Change from NPR 500 on the NPR 440.70 sale = NPR {{59.30}}.

```csharp
public decimal ChangeFor(Sale sale) => {{AmountTendered - sale.GetTotal()}};
```

**2.** Voucher Try box: a voucher payment *is a* {{Payment}}, so `GiftVoucherPayment` inherits from it. To pay with a voucher, only the {{list}} in Program 1.4 changes; the {{foreach}} loop does not.

**3.** Q7 (Program 1.2 plus `b = a;`) prints {{True}}, {{True}}, {{50}}, {{50}}, because all three names refer to the {{same object}}.

**4.** Q6: a public field `balance` weakens {{encapsulation}}. Fix: make it {{private}} and add checking methods.

**5.** Canteen case (Q14). My five classes: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Is-a: `CashPayment` and {{WalletPayment}} are kinds of {{Payment}}. Part-of: `OrderLine` is part of {{Order}}.

**6.** In the canteen, where does encapsulation protect the order? (one or two sentences)

::: answer 3
`Order` keeps its list of lines private and offers only `AddLine(item, quantity)` and a read-only `Total`, so no other code can add a line with quantity 0 or change the bill after payment.
:::
