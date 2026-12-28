# Felesh package discovery

Talk with an AI about your work or your life. At the end you get a **blueprint**: a clear description of how Felesh should work for you. Send it to the person at Felesh who gave you this link, and the team uses it to design your package.

You don't need to know anything about Felesh or about software. Talk in any language.

[راهنمای فارسی](#راهنمای-فارسی)

## Start here

| You use | Do this |
|---|---|
| **Claude** (web or desktop) | [Add it as a plugin](#claude) |
| **Gemini** (personal account, 18+) | [Add it as a skill](#gemini) |
| **ChatGPT** Free, Go, Plus or Pro | [Add it as a plugin, if your account has the option](#chatgpt-personal-account) |
| **ChatGPT** Business, Enterprise, Healthcare or Edu | [Add it as a skill](#chatgpt-at-work-or-school) |
| **Microsoft Copilot** Premium | [Add it as a skill](#microsoft-copilot-premium) |
| **Claude Code** or **Codex** | [Two commands](#claude-code-and-codex) |
| **Anything else** (Grok, DeepSeek, Copilot Basic, ...) | [Attach one file to a chat](#any-other-ai-app) |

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

### Gemini

Do this once on a computer. Afterwards the skill also works in the phone app.

1. Download [felesh-package-discovery-skill.zip](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-skill.zip). Don't unzip it.
2. Open [gemini.google.com](https://gemini.google.com). In the sidebar choose **Customize** (under **More** if you don't see it), then **Skills**.
3. Choose **Create > Upload**, pick the ZIP file, then **Open**, **Upload** and **Create**.
4. Start a new chat, type `/`, choose **felesh-package-discovery** and send:
   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

### ChatGPT, personal account

For Free, Go, Plus and Pro. OpenAI doesn't show this option on every account.

1. Download [felesh-package-discovery-chatgpt-plugin.zip](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-chatgpt-plugin.zip). Don't unzip it.
2. Open ChatGPT in a web browser, go to **Plugins** and choose **Add ZIP file**. Pick the ZIP file.
3. Start a new chat and send:
   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

**No "Add ZIP file", or an error?** [Attach one file to a chat](#any-other-ai-app) instead. You get the same conversation.

### ChatGPT at work or school

For Business, Enterprise, Healthcare and Edu. Your admin may have turned uploads off.

1. Download [felesh-package-discovery-skill.zip](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-skill.zip). Don't unzip it.
2. In the sidebar open **Plugins**, then the **Skills** tab, then **Add > Upload from your computer**.
3. Start a new chat, type `@`, choose **felesh-package-discovery** and send:
   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

### Microsoft Copilot Premium

1. Download [felesh-package-discovery-skill.zip](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-skill.zip). Don't unzip it.
2. In Copilot open **Home**, right-click **Agents** and choose **More agents**. Then choose **Add > Upload skill**, pick the ZIP file and save.
3. Start a new chat and send:
   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

### Any other AI app

Nothing to install. This also works if one of the ways above doesn't.

1. Download [felesh-package-discovery-single-file.md](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-single-file.md).
2. Start a new chat, attach the file and send:
   ```
   Follow this file and start.
   ```

### Claude Code and Codex

```
claude plugin marketplace add felesh-ai/felesh-package-discovery
claude plugin install felesh-package-discovery@felesh-package-discovery
```

```
codex plugin marketplace add felesh-ai/felesh-package-discovery
codex plugin add felesh-package-discovery@felesh-package-discovery
```

Then start `claude` or `codex` and send the same first message as in Claude.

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

اول ببینید با کدوم برنامه کار می‌کنید:

<div dir="rtl">

| برنامه | کاری که می‌کنید |
|---|---|
| **Claude** | [نصب پلاگین](#نصب-توی-claude) |
| **Gemini** (حساب شخصی، بالای ۱۸ سال) | [نصب مهارت (Skill)](#نصب-توی-gemini) |
| **ChatGPT** رایگان، Go، Plus یا Pro | [نصب پلاگین، اگه حسابتون این گزینه رو داره](#نصب-توی-chatgpt-شخصی) |
| **ChatGPT** سازمانی یا دانشگاهی | [نصب مهارت (Skill)](#نصب-توی-chatgpt-سازمانی) |
| **Microsoft Copilot** نسخه‌ی Premium | [نصب مهارت (Skill)](#نصب-توی-microsoft-copilot) |
| **Claude Code** یا **Codex** | [دو تا دستور](#نصب-توی-claude-code-و-codex) |
| **بقیه** (Grok، DeepSeek و ...) | [فقط یه فایل بهش بدید](#بقیه‌ی-برنامه‌ها) |

</div>

### نصب توی Claude

یه بار روی کامپیوتر نصبش کنید، بعدش روی گوشی هم کار می‌کنه.

1. از منوی Claude برید به **Customize** و بعد **Plugins**.
2. **Add** رو بزنید، بعد **Add marketplace** و بعد **Add from a repository**.
3. این آدرس رو بذارید و تأیید کنید:
   <div dir="ltr">

   ```
   https://github.com/felesh-ai/felesh-package-discovery
   ```

   </div>
4. گزینه‌ی **Sync automatically** رو روشن کنید تا نسخه‌های تازه خودشون بیان.
5. توی فهرست، **felesh-package-discovery** رو پیدا کنید و اضافه‌اش کنید.
6. یه چت تازه باز کنید و دقیقاً این جمله رو بفرستید:
   <div dir="ltr">

   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

   </div>

**با آدرس نشد؟** [این فایل ZIP](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery.zip) رو دانلود کنید و بازش نکنید. بعد از **Customize > Plugins > Add > Upload plugin** انتخابش کنید.

**باز هم نشد؟** توی **Settings > Capabilities** گزینه‌ی **Code execution and file creation** رو روشن کنید و دوباره امتحان کنید.

### نصب توی Gemini

یه بار روی کامپیوتر نصبش کنید، بعدش روی گوشی هم کار می‌کنه.

1. [این فایل ZIP](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-skill.zip) رو دانلود کنید و بازش نکنید.
2. برید به [gemini.google.com](https://gemini.google.com). از منوی کنار **Customize** و بعد **Skills** رو بزنید. اگه **Customize** رو نمی‌بینید، اول **More** رو بزنید.
3. **Create** و بعد **Upload** رو بزنید و فایل ZIP رو انتخاب کنید. بعد به ترتیب **Open**، **Upload** و **Create**.
4. یه چت تازه باز کنید، علامت `/` رو بنویسید، **felesh-package-discovery** رو انتخاب کنید و این جمله رو بفرستید:
   <div dir="ltr">

   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

   </div>

### نصب توی ChatGPT شخصی

برای نسخه‌های رایگان، Go، Plus و Pro. این گزینه توی همه‌ی حساب‌ها نیست.

1. [این فایل ZIP](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-chatgpt-plugin.zip) رو دانلود کنید و بازش نکنید.
2. سایت ChatGPT رو توی مرورگر باز کنید، برید به **Plugins** و **Add ZIP file** رو بزنید. بعد فایل رو انتخاب کنید.
3. یه چت تازه باز کنید و این جمله رو بفرستید:
   <div dir="ltr">

   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

   </div>

**گزینه‌ی Add ZIP file رو ندارید یا خطا داد؟** [فقط یه فایل بهش بدید](#بقیه‌ی-برنامه‌ها). همون گفت‌وگو رو دارید.

### نصب توی ChatGPT سازمانی

برای نسخه‌های Business، Enterprise، Healthcare و Edu. ممکنه مدیر سازمانتون این امکان رو بسته باشه.

1. [این فایل ZIP](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-skill.zip) رو دانلود کنید و بازش نکنید.
2. از منوی کنار **Plugins** و بعد برگه‌ی **Skills** رو باز کنید. **Add** و بعد **Upload from your computer** رو بزنید و فایل رو انتخاب کنید.
3. یه چت تازه باز کنید، علامت `@` رو بنویسید، **felesh-package-discovery** رو انتخاب کنید و این جمله رو بفرستید:
   <div dir="ltr">

   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

   </div>

### نصب توی Microsoft Copilot

فقط برای نسخه‌ی Premium.

1. [این فایل ZIP](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-skill.zip) رو دانلود کنید و بازش نکنید.
2. توی **Home** روی **Agents** راست‌کلیک کنید و **More agents** رو بزنید. بعد از **Add** گزینه‌ی **Upload skill** رو بزنید، فایل رو انتخاب کنید و ذخیره کنید.
3. یه چت تازه باز کنید و این جمله رو بفرستید:
   <div dir="ltr">

   ```
   Use felesh-package-discovery. I want to shape Felesh for me.
   ```

   </div>

### بقیه‌ی برنامه‌ها

اینجا نصب لازم نیست. اگه یکی از راه‌های بالا هم جواب نداد، همین کار رو بکنید.

1. [این فایل](https://github.com/felesh-ai/felesh-package-discovery/releases/latest/download/felesh-package-discovery-single-file.md) رو دانلود کنید.
2. یه چت تازه باز کنید، فایل رو بهش بدید و این جمله رو بفرستید:
   <div dir="ltr">

   ```
   Follow this file and start.
   ```

   </div>

### نصب توی Claude Code و Codex

برای Claude Code این دو تا دستور رو توی ترمینال بزنید:

```
claude plugin marketplace add felesh-ai/felesh-package-discovery
claude plugin install felesh-package-discovery@felesh-package-discovery
```

برای Codex این دو تا:

```
codex plugin marketplace add felesh-ai/felesh-package-discovery
codex plugin add felesh-package-discovery@felesh-package-discovery
```

بعد `claude` یا `codex` رو اجرا کنید و همون جمله‌ی مرحله‌ی ۶ بخش Claude رو بفرستید.

### موقع حرف زدن و بعدش

- پیام اول رو همون‌طور انگلیسی بفرستید. از پیام بعدی فارسی حرف بزنید.
- هر بار یه سؤال می‌پرسه. از اتفاق‌های واقعی بگید: آخرین بار کی بود و چی شد.
- هر وقت خسته شدید، بگید فایل رو تا همین‌جا بهتون بده و نگهش دارید. دفعه‌ی بعد همون فایل رو بهش بدید تا ادامه بده.
- وقتی حرفتون تموم شد، بگید «تموم شد». فایل رو بخونید و اگه چیزی زیادی خصوصیه، بگید برش داره. بعد مستقیم برای همون کسی از فلش بفرستید که این لینک رو بهتون داده. اگه فایل صفحه‌ها رو هم بهتون داد، اون رو هم بفرستید.

**فایل رو اینجا توی گیت‌هاب نذارید،** چون این صفحه رو همه می‌بینن. رمز، شماره کارت و اطلاعات خصوصی بقیه رو هم ننویسید. حرف‌هاتون توی حساب خودتون می‌مونه و فلش فقط چیزی رو می‌بینه که خودتون بفرستید.

## For maintainers

```
python3 scripts/build.py
```

This checks the skill and writes the four download files to `dist/`, which is not in git. To release:

1. Change the version in `.claude-plugin/plugin.json` and in `references/blueprint-template.md`. The build fails if they differ.
2. Build, commit and push.
3. Create the release, with the same file names, so the download links above keep working:
   ```
   gh release create v<version> dist/*
   ```

To spare Gemini users the upload, add the skill to your own Gemini account and share it with them by email from the Gemini web app, as **Viewer**.

Everyone can read this repository. Keep client names, blueprints, internal records and plans out of it.
