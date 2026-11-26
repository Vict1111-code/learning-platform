## Time to Pay 💸

### `||` (the OR operator)

The other way to group condtions:

```js
if (user.role === 'admin' || user.role === 'moderator') {
  console.log(user.name, 'has access to moderation pages.')
}
```

Here, the code will only show the message if **any** conditions are true.

### Instructions

You are selling planes tickets, they all cost `9.99$` you must confirm that the
`customer` has the means to buy this ticket. The `customer` may have enough
`cash` or a `voucher`

Check if the provided variable `customer` can afford the ticket:

- whether he has enough cash (`customer.cash` property)
- or, if he has a voucher (`customer.hasVoucher` property is `true`)

If so, you must increment the provided variable `ticketSold` value by `1`.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`special-promo`](../special-promo/README.md).

## Skills, Tech Stack & Concepts

JavaScript. **Focus:** Combining conditions with `||`.

### Implementation milestones

1. Increment `ticketSold` if cash ≥ 9.99 or a voucher exists.

### Independent test matrix

- [ ] Exactly 9.99 cash qualifies.

### Original audit and source boundaries

The official subject has no public peer-audit file. Use the exact variable, function, file, `id` and class names from the statement.

## Learning Resources

- [MDN — Logical OR](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/time-to-pay); original Git blob `574db505dedef8fce75ea4271480d98f185c2a2c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Legacy Beginner Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
