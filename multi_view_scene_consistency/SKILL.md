# Multi View Scene Consistency

## Lock one master layout before you generate views

- Draw the room layout once in words before you generate any view and name each wall by a fixed label you reuse in every prompt.

- List every fixed item once with its wall and its neighbour and keep that list as the single source of truth for the whole set.

- Fix the window view once and name its contents in the same list so every later view shows the same outside scene.

- Agree the master layout with the user before you generate the remaining views and do not change a wall or a fixed item without updating the master list first.

## Generate each view from the master references

- Generate the aerial panorama first and treat it as the master reference for every later view.

- Generate the front view next and keep it beside the aerial panorama as a second reference.

- Pass both master references into every later view generation so the model works from the same room instead of inventing a new room from text alone.

- Name the camera position in each prompt in the same words you used in the master list and name the fixed items that must appear behind each seat or subject.

- Generate one view at a time and do not start the next view until you have checked the current view against the master layout.

## Check every view against the layout before you send it

- Open the new view beside the aerial panorama and the front view and compare them side by side before you send anything.

- Check each fixed item in turn and confirm its wall, its neighbour and what stands behind each seat matches the master list.

- Check the floor, the ceiling height, the window curtains and the outside view in the same pass and treat any mismatch as a failed view.

- Regenerate a failed view from the master references instead of patching it with a text only correction and recheck it from the start.

- Send a view only after every item on the master list matches and say plainly which items you checked when you deliver the set.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for a photo or a sketch of the room when words alone keep drifting and use that image as the master reference.

- Reduce the set to the front view and the aerial panorama first when the full set keeps failing and add the remaining views only after those two agree.

- Rebuild the master layout from scratch when two or more items have drifted in the same view instead of fixing items one by one.
