# Evidence First Claims

## Check a video before you describe it

- Extract the first frame and the last frame of each shot before you describe camera movement.

- Compare the two frames for scale and framing and call a shot fixed only when the scale stays at 1.00 across the shot.

- Describe only the objects, places and actions you can see in the extracted frames and say plainly when a detail is still untested.

- Label a prompt built from a video as reverse engineered and ask the user to check it before you send it onward.

## Check a capability or channel before you promise it

- Search the skill catalog with `muse.skill_search` and the connector catalog with `muse.connector_search` before you say Muse can reach a person, an app or another Muse.

- Say you have not found a route when no skill or connector matches and ask the user which app or channel they mean.

- Give a real reason when a route does not exist instead of naming a channel you have not checked.

## Check authorship before you say who made it

- Search the message library, the workspace files and the memory files for a distinctive line or detail from the work before you say who made it or who did not make it.

- Treat a file copy saved on upload as no evidence about who made the work.

- Say the original text is not recoverable when no saved prompt or record turns up and rebuild it from the footage with the user checking the result.

## Save the prompt you actually used

- Write the exact prompt text to a project file at generation time and keep a new version for each revision the user asks for.

- Record the prompt, the model or route used and the output file name together so a later check can find them in one place.

- Do not rely on the chat transcript as the only copy of a prompt that went through more than one revision.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for the missing evidence when a check cannot settle the claim instead of guessing an answer.

- Search real reference images before you generate unfamiliar animal anatomy, era props or period settings and lock the proportions you find into the prompt.
