# In-Scene Text Pasting

Put readable text on a physical surface inside a generated image, such as a shop plaque, a sign, a letter or a book page. Do not ask the image model to draw the letters. Generate the surface blank, then paste real text with measured perspective.

## Generate a blank surface

- Write the generation prompt so the target surface stays blank and clean, with no letters, no characters and no random symbols on it.

- Keep the surface large enough and flat enough to hold the text, and leave its material, grain and colour visible for the later paste.

- Generate the scene first and inspect the blank surface before you add any text.

## Measure the surface

- Open the generated image with `muse.read` and locate the four corners of the blank surface in the picture.

- Measure those four corners from the image itself and use them as the paste frame. Do not estimate the corners by eye.

- Check the surface direction before you choose the text layout, so horizontal text goes on a horizontal plaque and vertical text goes on a vertical one.

## Paste real text

- Render the exact text with a real installed font that fits the scene, then warp it to the four measured corners so it follows the surface perspective.

- Preserve the original surface material under the text, or match the material and colour of the surrounding scene when you must rebuild the surface.

- Add only the shadow the font itself carries. Do not add gradient patches, dark rectangles or whole region shadows behind the text.

- Save the result under a new filename and convert the format for real, so the user cannot receive a cached old file under a reused name.

## Check before sending

- Open the new file with `muse.read` and compare it side by side with the blank version to confirm the change is visible and the text sits inside the surface.

- Check each corner for alignment, check the material match against the scene, and read every character to confirm there are no wrong, missing or extra strokes.

- Fix any defect you find in this check before you send the image. Do not send a set of flawed versions and ask the user to pick which ones to fix.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- If the surface is too small, too curved or too cluttered to hold readable text, regenerate the scene with a larger and flatter blank surface instead of forcing a paste.

- If the text is a poster headline on a clean area rather than text on a physical surface, use the poster cover method instead of this in-scene method.
