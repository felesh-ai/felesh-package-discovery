# Mockup guide

Screens are a way to ask better questions. They show what is on a screen, in what order, and what a tap does.

## Which form

| If you can | Do this |
|---|---|
| Make an HTML file or a live preview | Copy `assets/mockup-kit.html`, keep its styles and script as they are, replace the sample screens |
| Only write text | Draw the screen in a code block, as below, and offer it for reaction the same way |

```
┌──────────────────────────────┐
│ Tuesday                      │
│ 4 lessons, 1 needs you       │
│                              │
│ ! Sara cancelled 16:00       │
│   Offer the hour to Omid?  > │
│                              │
│ 15:00  Nika, book 2        > │
│ 17:00  Parsa, first lesson > │
│                              │
│ [ Tell Felesh ]              │
└──────────────────────────────┘
```

## Build it

1. Start with **one** screen: the one they open most, at a real moment from their day. Phone first, unless they said they sit at a computer.
2. Fill it with believable content from their own story, using invented names. No "Lorem ipsum" and no "Item 1".
3. Add the screens needed to walk through one whole journey. Every button and row must do something: open a screen or give a short answer.
4. Add the quiet day once the busy one is right.
5. Stay under about eight screens. The aim is to agree on the experience, not to draw the whole product.

Use the language they speak. For Persian or Arabic, set `lang` and `dir="rtl"` on the `<html>` tag. The kit follows by itself.

In the kit:
- each screen is a `<section class="screen" id="..." data-title="...">`, inside `.phone` for the app or `.panel` for the computer
- `data-go="id"` on a button or row opens that screen
- `data-say="text"` shows a short confirmation at the bottom
- the black bar on top lists the screens by itself. It is not part of the product

## What makes a screen right

- The first thing on it is what this person needs at that moment.
- One main action.
- Rows are normal sentences that say what is true and why it matters.
- Red only when someone or some money is being hurt now, amber when it waits. Always with words, never colour alone.
- Nothing on it fails the "so what" test.
- What Felesh did by itself is said once, with a way to undo it.

## The look is fixed

Use the kit's look for everyone. It is finished enough to feel real, and it isn't the final design. Do not change its colours, fonts, corners or shadows, and don't offer to. If they ask, say the Felesh team will design the look, note the wish in section 14, and ask about the content or the order.

If something is hard to read, too small, or too crowded, that is not style. Fix it.

## Ask after showing

One at a time:
- "It's <a real moment>. You open this. What do you do first?"
- "What is missing that you'd go and look for somewhere else?"
- "What here would you never look at?"
- "You tapped that. What did you expect to happen?"

Record what they said in the blueprint's section 11, then change the screen. If a reaction changes a need, change the moment or journey too.
