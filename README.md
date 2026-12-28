# Felesh package discovery

Talk about your work or your life with an AI, and get a blueprint for a Felesh package that would fit you. You don't need to know anything about Felesh or about software.

## Use it

You received one of two files. Pick your app.

### Claude (web or desktop)

1. Open **Plugins**, choose **Add**, then **Upload plugin**, and choose the `.zip` file.
2. Start a new chat and write: **I want to shape Felesh for me.** Any language works.

If the upload is refused, turn on **Settings > Capabilities > Code execution and file creation**. After you add it once, it also works in the Claude phone app.

If you were given a GitHub address instead of a file: **Plugins > Add > Add marketplace > Add from a repository**, and paste the address. Turn on **Sync automatically** to receive new versions. A private repository also asks you to connect your GitHub account.

### ChatGPT, Gemini and other AI apps

1. Start a new chat and attach the file that ends in `single-file.md`.
2. Write: **Follow this file and start.** Any language works.

On ChatGPT Business, Enterprise and Edu you can upload the `.zip` as a skill instead: **Plugins > Skills > Add > Upload from your computer**.

### Claude Code

```
claude plugin marketplace add <repository address>
claude plugin install felesh-package-discovery@felesh-package-discovery
```

## The conversation

- It asks one question at a time. Real stories help more than ideas: what happened last Tuesday, and what went wrong.
- You can pause. Save the blueprint file it gives you, and attach it next time to continue.
- It shows you simple screens. Say what is missing or in the wrong place. Colours and style are decided later by the Felesh team.
- Say **I'm done** and you get your blueprint. Read it, remove anything private, and send it, with the mockup file if there is one, to the person at Felesh who gave you this.

Leave out passwords, card numbers and other people's private details. The conversation stays in your own AI account; Felesh sees only what you send.

## For maintainers

```
python3 scripts/build.py
```

checks the skill and writes both files to `dist/`. To release, change the version in `.claude-plugin/plugin.json` and in `references/blueprint-template.md`; the build fails if they differ.

Everyone who gets this plugin can read all of it. Keep client names, internal records, plans and engine limits out.
