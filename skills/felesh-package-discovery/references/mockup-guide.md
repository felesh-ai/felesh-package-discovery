# Mockup guide

Screens are a way to ask better questions. They show what is on a screen, in what order, and what a tap does.

## Which form

| If you can | Do this |
|---|---|
| Make an HTML file or a live preview | Copy `assets/mockup-kit.html`, keep its styles and script as they are, replace the sample screens |
| Only write text, or the person can't open a file right now | Draw the screen in a code block, as below, and offer it for reaction the same way |

```
┌──────────────────────────────┐
│ <the moment>                 │
│ <what is true now>           │
│                              │
│ ! <what needs them, and why> │
│   <the suggested step>     > │
│                              │
│ <next thing, with its time> >│
│ <next thing>                >│
│                              │
│ [ <the one main action> ]    │
└──────────────────────────────┘
```

Ask first whether they can open a file where they are. When you give an HTML file, also draw its main screen in the chat: many people on a phone or at work see only code.

## Build it

1. Start with **one** screen: the one they open most, at a real moment from their day. Use the device they told you they have at that moment.
2. Fill it with believable content from their own story, using roles for the people around them ("the chef", "my brother") and invented names for customers and students, never a real person's name. The kit's music teacher is only a sample: keep none of its content or wording. No "Lorem ipsum" and no "Item 1".
3. Before any side route, draw the two ends of the main problem: where the news enters, and what the last person sees. If you don't know how it enters, ask that instead of drawing it as done. Then add the screens needed to walk through one whole journey. Show each person's screen at the moment it first reaches them. Every screen can be reached by a tap inside the product. The main button always opens a real next screen. Every other button and row opens a screen or gives a short answer. After an action, the next screen shows the new situation, never the old one again.
4. **Replay their last bad day on the screens.** Take the real failure from C7 and walk it through: would this have caught it? If the mistake was the wrong knee, the screen says which knee. If it was a time zone, it shows both times. If it wouldn't have caught it, change the screen before you show it.
5. **Tap through it yourself before you show it.** After each action, every screen and count tells the new truth: a "yes" from one person never shows another person's name. Nothing is sent, changed or approved on a screen without the yes they asked for in section 8.
6. Add the quiet day once the busy one is right.
7. Stay under about eight screens. The aim is to agree on the experience, not to draw the whole product.

Use the language they speak. For Persian or Arabic, set `lang` and `dir="rtl"` on the `<html>` tag. The kit follows by itself.

In the kit:
- each screen is a `<section class="screen" id="..." data-title="...">`, inside `.phone` for the app or `.panel` for the computer
- in a phone screen, put the content in `<div class="scroll">` and the main button after it
- in a computer screen, put the menu in `<nav class="side">` and the content in `<div class="page">`; `.cols` makes two columns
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

If a screen is crowded or hard to read, show less or split it into two screens. Don't edit the styles.

## Ask after showing

One at a time:
- "It's <a real moment>. You open this. What do you do first?"
- "What is missing that you'd go and look for somewhere else?"
- "What here would you never look at?"
- "You tapped that. What did you expect to happen?"

If they say something is wrong, ask what it should show instead and where they find that today. Then draw it again. If a screen fails in some situation, keep that situation and show what happens instead of removing it. Reread every line on every screen against what they last agreed.

Record what they said in the blueprint's section 11, then change the screen. If a reaction changes a need, change the moment or journey too.
