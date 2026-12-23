# I moved

**Tell your AI agent "I moved". It updates your address at the companies you choose and asks before every change.**

> Early version. One recipe has been tested on a real account, but only by saving the address that was already there. Start with a dry run.

## How it works

1. You say "I moved" and give your new address.
2. You choose the companies.
3. Your agent opens each site and you log in yourself.
4. It fills in the new address, shows you old and new, and waits for your yes.
5. You get a list of what changed and what is left for you to do.

You need an AI agent that supports skills and can control a browser window you can see, such as Claude Code with the Claude in Chrome extension ([setup](#connect-chrome-to-claude-code)).

## Try it

### Install the skill

macOS or Linux:

```sh
git clone https://github.com/Flipper-Black/i-moved
mkdir -p ~/.claude/skills
cp -R i-moved/skills/i-moved ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/Flipper-Black/i-moved
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force i-moved\skills\i-moved "$HOME\.claude\skills\"
```

To update later, delete the old `i-moved` folder inside `.claude/skills` first, then copy again. Otherwise recipes that were removed from the project stay on your computer.

### Connect Chrome to Claude Code

You need Chrome, Edge or another Chromium-based browser and a paid Claude plan. An API key is not enough, and WSL is not supported, so on Windows run Claude Code in PowerShell.

1. Install the [Claude extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) and sign in with the same Claude account and organization you use in Claude Code.
2. Start Claude Code with `claude --chrome`. The first time, a dialog appears: press Enter to continue.
3. Type `/chrome` and check that the status is **Enabled**.
4. If the extension is not detected, restart the browser and check again. If it still is not connected, choose **Reconnect extension** in the `/chrome` menu.

If it still does not connect, see the [official guide](https://code.claude.com/docs/en/chrome).

### Start with a dry run

Tell your agent: `I moved. Do a dry run for Deutsche Bahn.`

A dry run fills in the form and stops before saving.

## Companies

All recipes are for Germany so far.

| Company | Source | Tested on a real account |
|---|---|---|
| [ADAC](skills/i-moved/recipes/adac.md) | summary | not yet |
| [Amazon](skills/i-moved/recipes/amazon.md) | summary | no: Claude in Chrome blocks the site, so do it by hand |
| [Decathlon](skills/i-moved/recipes/decathlon.md) | summary | not yet |
| [Deutsche Bahn](skills/i-moved/recipes/deutsche-bahn.md) | read | dry run and unchanged save, 2026-12-22 |
| [DHL](skills/i-moved/recipes/dhl.md) | read | not yet |
| [eBay](skills/i-moved/recipes/ebay.md) | read | not yet |
| [H&M](skills/i-moved/recipes/hm.md) | summary | not yet |
| [IKEA](skills/i-moved/recipes/ikea.md) | summary | not yet |
| [ING](skills/i-moved/recipes/ing.md) | read | not yet |
| [OTTO](skills/i-moved/recipes/otto.md) | read | not yet |
| [PayPal](skills/i-moved/recipes/paypal.md) | summary | not yet |
| [Rundfunkbeitrag](skills/i-moved/recipes/rundfunkbeitrag.md) | read | not yet |
| [Techniker Krankenkasse](skills/i-moved/recipes/tk.md) | read | not yet |
| [Telekom mobile](skills/i-moved/recipes/telekom.md) | summary | not yet |
| [Thalia](skills/i-moved/recipes/thalia.md) | summary | not yet |
| [Vinted](skills/i-moved/recipes/vinted.md) | read | not yet |
| [Zalando](skills/i-moved/recipes/zalando.md) | summary | not yet |

**Read** means the steps come from the company's own help page. **Summary** means we could not open that page and used search results, so expect more mistakes.

This project is not connected to any of these companies.

## Your data

- The skill tells the agent never to ask for or type a password or code. You log in yourself.
- It tells the agent not to write your address to a file.
- The project has no server and collects nothing. Your agent's provider still sees the conversation and the pages the agent opens, under its own privacy terms.
- These are instructions to an AI, not a technical lock. Watch the window and read each change before you say yes.

## Add a company

1. Copy a file in [`skills/i-moved/recipes`](skills/i-moved/recipes) and change it. Take the steps from the company's own help page.
2. Add it to the table above.
3. Run `python3 check.py` and `python3 -m unittest`.

Set `last_tested` only to a day on which you changed or dry-ran a real account with the recipe. Never include your own address, customer number or screenshots of your account.

## License

[MIT](LICENSE)
