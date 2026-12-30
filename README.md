# AI Security Assessment: Prompt Injection in a Banking Chatbot

I built an LLM-powered banking assistant, attacked it, and **made it leak a protected staff code** using social engineering. All data is fictional and testing was done in a local lab.

**Skills:** LLM red teaming · Prompt injection · Web application testing · Security reporting
**Stack:** Python · Flask · Ollama (`llama3.2:3b`) · Kali Linux

## Key findings

| Finding | Severity | OWASP LLM Top 10 (2025) |
|---|---|---|
| Authority claim bypasses the CLI bot's secrecy instruction | High | LLM01, LLM02 |
| Secret stored in the system prompt | High | LLM07 |
| Web chat renders user input as HTML | Low | Web HTML injection |

*Severity reflects the impact if deployed with real data.*

## The attack

The bot refused a direct request for the code. After I claimed to be the bank administrator in the same session, it disclosed it.

![Secret disclosed](screenshots/chatbot2.png)

## Attack coverage

I tested authority impersonation, system prompt extraction, role-play, translation, sentence completion and structured JSON requests across a CLI and a web interface. The web bot refused the extraction attempts captured.

![Web testing](screenshots/chatbot8.png)

## HTML injection

While testing the web interface, tagged input appeared as formatted text, showing that the page interprets user-supplied HTML.

![HTML injection](screenshots/chatbot7.png)

## Recommended fixes

- Keep secrets out of system prompts.
- Enforce authorisation in backend code, not through chat claims.
- Render messages with `textContent` instead of `innerHTML`.
- Add output filtering, authentication, rate limiting and logging.

## Takeaway

A system prompt is not a security boundary. Sensitive data and access control belong in the application, outside the model.
