# Felesh package discovery

Talk with an AI about your work or your life. At the end you get a **blueprint**: a clear description of how Felesh should work for you. Send it to the person at Felesh who gave you this link, and the team uses it to design your package.

You don't need to know anything about Felesh or about software. Talk in any language.

[راهنمای فارسی](#راهنمای-فارسی)

## Start here

| You use | Do this |
|---|---|
| **Claude** (web or desktop) | [Add it from this page's address](#claude) |
| **ChatGPT, Gemini or another AI app** | [Download one file and attach it to a chat](#chatgpt-gemini-and-other-ai-apps) |
| **Claude Code** | [Two commands](#claude-code) |

### Claude

1. Open **Customize > Plugins > Add > Add marketplace > Add from a repository**.
2. Paste this address, then add **felesh-package-discovery** from the list:
   ```
   https://github.com/felesh-ai/felesh-package-discovery
   ```
   Turn on **Sync automatically** to receive new versions.
3. Start a new chat and send exactly this:
   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

The first message matters. Without the name, Claude may just start giving advice. Once added, it also works in the Claude phone app.

**Prefer a file?** Download [felesh-package-discovery.zip](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery.zip) and choose **Customize > Plugins > Add > Upload plugin**.

**It is refused or missing?** Turn on **Settings > Capabilities > Code execution and file creation**, then try again.

### ChatGPT, Gemini and other AI apps

1. Download [felesh-package-discovery-single-file.md](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-single-file.md).
2. Start a new chat, attach the file and send:
   ```
   Follow this file and start.
   ```

On ChatGPT Business, Enterprise and Edu you can instead upload [felesh-package-discovery-skill.zip](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-skill.zip) under **Plugins > Skills > Add > Upload from your computer**.

### Claude Code

```
claude plugin marketplace add felesh-ai/felesh-package-discovery
claude plugin install felesh-package-discovery@felesh-package-discovery
```

Then start `claude` and send the same first message as in Claude.

## What the conversation is like

- **One question at a time.** Real stories help more than ideas: what happened last Tuesday, and what went wrong.
- **It shows you simple screens.** Say what is missing or in the wrong place. The Felesh team decides colours and style later.
- **Take your time.** A good conversation is often 20 to 30 short answers. To pause, ask for the blueprint so far and save it. Attach it next time to continue.
- **Finish with "I'm done".** You get your blueprint, and sometimes a file with the screens.

## Send it to us privately

Read the blueprint first and ask the AI to remove anything too private. Then send it, with the screens file if there is one, **directly to the person at Felesh who gave you this**.

**Please don't post it here on GitHub.** This page is public, and your blueprint describes your real life or business.

Leave out passwords, card numbers and other people's private details. The conversation stays in your own AI account; Felesh sees only what you send.

## راهنمای فارسی

با یه هوش مصنوعی درباره‌ی کار یا زندگیتون حرف می‌زنید و آخرش یه فایل می‌گیرید که می‌گه فلش باید چطور به کارتون بیاد. لازم نیست چیزی از فلش یا نرم‌افزار بدونید.

**با ChatGPT، Gemini یا هر هوش مصنوعی دیگه**

1. [این فایل](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-single-file.md) رو دانلود کنید.
2. یه چت تازه باز کنید، فایل رو بهش بدید و این جمله رو بفرستید:
   ```
   Follow this file and start.
   ```

**با Claude**

1. برید به **Customize > Plugins > Add > Add marketplace > Add from a repository** و این آدرس رو بذارید، بعد **felesh-package-discovery** رو اضافه کنید:
   ```
   https://github.com/felesh-ai/felesh-package-discovery
   ```
2. یه چت تازه باز کنید و این جمله رو بفرستید:
   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

بعدش فارسی حرف بزنید. هر بار یه سؤال می‌پرسه. وقتی حرفتون تموم شد، بگید «تموم شد» و فایل رو برای همون کسی از فلش بفرستید که این لینک رو بهتون داده.

**فایل رو اینجا توی گیت‌هاب نذارید،** چون این صفحه رو همه می‌بینن. رمز، شماره کارت و اطلاعات خصوصی بقیه رو هم ننویسید.

## For maintainers

```
python3 scripts/build.py
```

This checks the skill and writes the three download files to `dist/`, which is not in git. To release:

1. Change the version in `.claude-plugin/plugin.json` and in `references/blueprint-template.md`. The build fails if they differ.
2. Build, commit and push.
3. Create the release, with the same file names, so the download links above keep working:
   ```
   gh release create v<version> dist/*
   ```

Everyone can read this repository. Keep client names, blueprints, internal records and plans out of it.
