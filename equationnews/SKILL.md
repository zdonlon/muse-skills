# EquationNews

## Choose the route

- Use the public REST API for on demand news checks in research. It needs no API key.

- Do not use the WebSocket push or set up scheduled polling unless the user asks for it. The user does not want background monitoring set up without being asked.

- Do not use the MCP endpoint for the same work. It returns the same fields as REST and needs a separate MCP client, while REST was verified directly.

## Check the latest news

- Call the helper by its full path with `muse.exec` before saying the API works.

- List channels first when the channel is unclear, then list news with the closest channel, coin or keyword.

- Prefer `binance` for exchange announcements, `tier2` and `tier3` for new listings, `alpha` for Binance Alpha, `main` for general crypto news and `major` for big moves.

- Keep the limit small, usually 5 to 10, and page with `before` only when the user needs older items.

## Read the AI field carefully

- Read `ai.summary.points` for a short Chinese and English summary of an exchange announcement.

- Read `ai.overview` when it is present for a broader information overview.

- Treat both as AI generated hints only. Verify any number, date, amount or eligibility rule against the original announcement or the full item before telling the user it is true.

- Say the item has no AI summary when `ai` is null, instead of inventing one.

## Present the result

- Give the conclusion first in Chinese, then the items that matter with their `no`, UTC time converted to the user's timezone when needed, source and link.

- Link each item with its returned `url`, such as `https://eqn.news/monitor/16052`.

- Do not repost a full long list in chat. Give the count, the top items and what changed, and keep the full JSON in a file when the user needs it.

## Available connectors

- [EquationNews](~/workspace/custom-connectors/custom.equationnews/CONNECTOR.md) for the public REST API, channels, latest news and one item by number.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
