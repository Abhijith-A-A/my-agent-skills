# Pitfalls

Most failures come from the model taking the blocks literally or from asking one clip to do too much. Keep one camera idea per shot and three or four beats per 15 seconds.

| Problem | Likely cause | Fix |
| --- | --- | --- |
| Boxes or grey surfaces survive in the output | No cast map, or a prompt that opens with "edit" or "remake" | Open with "Generate a new film...", map every block, add "nothing in the shot is a box" |
| Camera move ignored | Move described too loosely, or too many reference images pulling composition | "following @Video1 exactly" in the camera line; cut extra references |
| Character faces the wrong way | Body block lacks face colour coding | Re-render with red front, green sides, black back |
| Warped bodies in fast action | Blocks moving faster than real people | Re-key to real speeds; split the action into two shots |
| Held prop floats or swaps hands | Prop not parented to the body | Parent it at hand height; name the hand in the prompt |
| Effects land late | Hits keyed between seconds | Key impacts on whole seconds and repeat the time in the beat list |
| Identity drifts | Too few sheets, or a start frame fighting the references | Character sheet per hero; for MAGI-2 never mix a start frame with references |

## Checklist before each generation

- Previz MP4 reviewed at the delivery aspect ratio, 24 fps, exact length
- Body blocks face-coded; heads separate with cap colours; no arms
- Props parented; vehicles have head and tail lights
- Every block named in the cast map
- One camera line; beats on whole seconds
- Character, location and prop sheets attached
- Seedance 2.5 draft first; cost estimate checked and stated
