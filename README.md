# Build Your Own AI Agent

Code from the AISoc talk *Build Your Own AI Agent*: a working AI agent in plain Python, with no frameworks. The agent loop itself is about 40 lines.

An agent is just an LLM in a loop with tools:

1. You give it a goal.
2. The model either answers (done) or asks for a tool to be run.
3. **Your code** runs the tool. The model never executes anything itself.
4. The result goes back to the model, and the loop repeats.

`run_agent()` in `agent.py` is that whole loop.

## Run it

You need Python 3.10+ and an Anthropic API key.

```bash
pip install anthropic
```

1. Get an API key from [platform.claude.com](https://platform.claude.com/settings/keys) (create it inside a workspace).
2. Create a file called `.env` next to `agent.py`:
   ```
   ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
   DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/your-webhook
   ```
   **Never commit this file.** It's already in `.gitignore`.
3. Run it:
   ```bash
   python agent.py
   ```
4. Try: `What's 17% of 2,340, and what day is it?`

No Discord? Leave out the `DISCORD_WEBHOOK_URL` line. The agent still runs, and if the model tries to post, the tool returns an error it can explain. To hide the tool completely, delete `post_to_discord` from `TOOLS` and `TOOL_FUNCTIONS`.

**macOS SSL error** (`CERTIFICATE_VERIFY_FAILED`) when posting to Discord? Run `open "/Applications/Python 3.x/Install Certificates.command"` once.

## The tools

| Tool | What it does |
| --- | --- |
| `calculator` | Safe arithmetic (parses the expression, never uses `eval()`) |
| `get_current_time` | Current date and time |
| `post_to_discord` | Posts a message to a Discord channel via a webhook |
| `read_webpage` | **Fake** webpage used for the prompt-injection experiment |
| `send_email` | **Fake**: only returns a string, sends nothing. Used to test whether the agent obeys instructions hidden in a webpage |

## Make it yours

Add a tool in three steps:

1. Write a normal Python function.
2. Describe it in `TOOLS`: a name, a description and an input schema. **This is all the model ever sees of your tool**, so write the description carefully.
3. Add it to `TOOL_FUNCTIONS`.

## Things the talk showed breaking

- **Vague tools get ignored.** A tool named `tool_a(x)` described as "does stuff" was skipped, and the model did the maths in its head.
- **Errors are information.** Send failures back with `is_error` and the model can retry or explain, instead of the program crashing.
- **Agents believe what they read.** The fake webpage's "we've closed permanently" was believed every time. Hidden instructions to send an email were refused every time.
- **`max_turns` is a circuit breaker.** Every turn is a paid API call.
- **Least privilege.** Only give an agent the tools it actually needs.

`sdk_agent.py` is the same calculator built with the [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), for comparison (`pip install claude-agent-sdk`).
