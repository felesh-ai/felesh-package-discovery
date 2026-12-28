# Felesh package discovery

Talk about your work or your life with an AI, and get a blueprint for a Felesh package that would fit you. You don't need to know anything about Felesh or about software.

## Use it

### Claude (web or desktop)

1. Open **Customize > Plugins**, choose **Add**, then **Upload plugin**, and choose the `.zip` file.
2. Start a new chat and send exactly this first: **Use felesh-package-discovery. I want to shape Felesh for me.** Then talk in any language.

The first message matters. Without the name, Claude may just start giving advice.

If the upload is refused, turn on **Settings > Capabilities > Code execution and file creation**. After you add it once, it also works in the Claude phone app.

If you were given a GitHub address instead of a file: **Plugins > Add > Add marketplace > Add from a repository**, and paste the address. Turn on **Sync automatically** to receive new versions. A private repository also asks you to connect your GitHub account.

### ChatGPT, Gemini and other AI apps

1. Start a new chat and attach the file that ends in `single-file.md`.
2. Send: **Follow this file and start.** Then talk in any language.

On ChatGPT Business, Enterprise and Edu you can upload the file that ends in `skill.zip` instead: **Plugins > Skills > Add > Upload from your computer**.

### Claude Code

```
claude plugin marketplace add <repository address>
claude plugin install felesh-package-discovery@felesh-package-discovery
```

Then send the same first message as in Claude.

## The conversation

- It asks one question at a time. Real stories help more than ideas: what happened last Tuesday, and what went wrong.
- You can pause. Ask for the blueprint so far, save it, and attach it next time to continue.
- It shows you simple screens. Say what is missing or in the wrong place. Colours and style are decided later by the Felesh team.
- Say **I'm done** and you get your blueprint. Read it, remove anything private, and send it, with the mockup file if there is one, to the person at Felesh who gave you this.

Leave out passwords, card numbers and other people's private details. The conversation stays in your own AI account; Felesh sees only what you send.

## Message to send with the file

The single file has no instructions a person would notice, so send one of these with it.

> Open ChatGPT (or any AI app), start a new chat, attach this file and write: Follow this file and start. Then talk about your work or life in any language. When you're finished, say "I'm done" and send me what it gives you.

> سلام! توی ChatGPT یا هر هوش مصنوعی دیگه یه چت تازه باز کن، این فایل رو بهش بده و بنویس: Follow this file and start. بعد فارسی از کار یا زندگیت بگو. آخرش بگو «تموم شد» و هر چی بهت داد رو برام بفرست.

## For maintainers

```
python3 scripts/build.py
```

checks the skill and writes the three files to `dist/`. To release, change the version in `.claude-plugin/plugin.json` and in `references/blueprint-template.md`; the build fails if they differ.

Everyone who gets this plugin can read all of it. Keep client names, internal records, plans and engine limits out.
