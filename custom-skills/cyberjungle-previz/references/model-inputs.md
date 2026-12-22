# Feeding the previz to Seedance 2.5 and MAGI-2

Both models on Higgsfield take the block render as a reference video, not as a start frame. The render fixes camera, motion, timing and layout; reference images and the prompt fix how everything looks. Limits and prices below were checked on Higgsfield on 2 December 2026; re-check with `models_explore` and a cost estimate, since they change.

| | Seedance 2.5 (`seedance_2_5`) | MAGI-2 (`magi_2`) |
| --- | --- | --- |
| Mode | omni_reference (video_edit only to restyle one clip) | Reference mode (video_references) |
| Reference videos | Up to 10, combined 30 s max | Up to 5, 2-30 s each, 30 s total |
| Reference images | Up to 30 | Up to 10 |
| Start frame with the previz | Allowed in omni_reference | Not allowed with references |
| Output | 4-30 s; 480p draft, 720p, 1080p, 4K | 4-30 s, 1080p only |
| Audio | Native, plus audio references | Native, plus audio references |
| Cheap test pass | 480p draft, finalise to 1080p within 7 days with draft_job_id | No draft tier |
| Quote for 8 s, no references | 128 credits at 1080p; 24 as a draft | 20 credits at 1080p |

## Which to use

Seedance 2.5 for the main pass: cheap drafts, more reference images, and a start frame can sit beside the previz. MAGI-2 as the second take for complex action, where its physics or audio may hold up better; compare side by side and keep whichever follows the blocks more closely. The open-source MAGI-2 preview takes text or one start image only, so the previz route needs the hosted version.

## Credits

The previz saves rerolls, not seconds. Seedance 2.5 also bills the reference footage attached, so a 5 s clip from a 5 s render bills as about 10 s. The saving comes from locking the shot on free block renders and 480p drafts and finalising one take, instead of rerolling 1080p clips until the camera behaves. Always get an estimate with the real references attached before each batch, and state it.

## What the models follow and ignore

- Follow: camera path, framing, lens feel, speed, where each block is and when it moves.
- Ignore: block colours, flat shading, block proportions beyond rough size. Faces, wardrobe and materials come from the reference images.
- If the camera move is ignored: write "following @Video1 exactly" in the camera line, cut extra reference images, and check the prompt does not open with "edit", "change" or "remake".

## Getting the block MP4 into Higgsfield

Upload the MP4 with `media_upload` (PUT, then `media_confirm`), then pass its media id with the video reference role. The Higgsfield CDN and upload hosts can be blocked from a cloud container; if so, run the upload or download from the Mac through a short Remote Control session.
