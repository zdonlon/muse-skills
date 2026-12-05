# Blocked Video Generation Fallback

## Recognise a blocked generation

- Treat a 403 response from `media.generate_video` that mentions region or country availability as a region block rather than a prompt fault.

- Stop after the first 403 for one request and do not retry the same prompt in the same session.

- Tell the user in plain language that generation is blocked in this region and that retrying the same request will not change the result.

- Keep the approved prompt and any storyboard frames ready so a later probe or a fallback can reuse them without rewriting.

## Verify a claimed unlock with one probe

- Run one probe generation only when the user says the restriction has been lifted.

- Resume normal generation only when that single probe succeeds.

- Stop after a failed probe and tell the user the unlock has not taken effect on this side.

- Do not run a second probe for the same claim in the same session.

## Fall back to code based video

- Offer a code based fallback after the first 403 instead of retrying generation.

- Build the fallback from existing still images or storyboard frames with the code route in `motion-toolkit`.

- Label the result as still image motion rather than real generated video before you deliver it.

- Check the finished file for duration and resolution and confirm it plays before you deliver it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to try generation from a device or network where it is available when a real generated clip is essential.

- Split a long request into short segments and keep each segment ready so a single successful probe can resume the work without a fresh design.

- Use the code based fallback for timing and layout checks even after generation becomes available again.
