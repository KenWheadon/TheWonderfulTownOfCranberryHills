# Credits and licences

This page lists what comes from other people. The rest, meaning the stories, characters, code, storyboards, voice scripts and music, is by Ken Wheadon. Characters, stories, pictures and music are under CC BY-NC 4.0, the code under the PolyForm Noncommercial 1.0.0 licence. See [LICENSE.md](../LICENSE.md) for the wording of the credit.

## Put this on the end card

A film that uses motion capture needs: *Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.*

Add a line for each of these that appears in your film:

- Animals, ox: *maxliebscher, animaJS (MIT)*
- Tortoise, bullfrog: *Henry Luo, PolyAnimal (MIT)*
- Unicorn, seal: *Mirada, "3 Dreams of Black" (Apache-2.0)*
- Red concept car: *"Car Concept", Khronos glTF Sample Assets (CC BY 4.0)*

## What is in this folder

| What | Where | From | Licence |
|---|---|---|---|
| Bodies, skins, hair, clothes, rig, shape data | `kit/human`, `kit/mpfb` | [MakeHuman](http://www.makehumancommunity.org) and its community packs | CC0, see `kit/human/LICENSE.txt` and `kit/mpfb/LICENSE.md` |
| Furniture, materials, skies | `kit/library`, `assets/ph` | [Poly Haven](https://polyhaven.com) | CC0, authors in `kit/library/LICENSES.md` |
| Pig, llama, goat, rooster, duck, goose, raccoon, dachshund, ox (`bull.npz`) | `assets/animals`, `assets/shared` | [animaJS](https://github.com/maxliebscher/animaJS) | MIT, `licenses/animaJS-MIT.txt` |
| Bear | `assets/animals/bear.npz` | animaJS, based on a mesh from Tripo Studio | MIT as far as its author's rights reach |
| Tortoise, frog | `assets/animals` | [PolyAnimal](https://github.com/henry-luo/polyanimal) | MIT, `licenses/polyanimal-MIT.txt` |
| Seal, and the horse under the unicorn | `assets/animals/seal.js`, `assets/shared/unicorn.npz` | [3 Dreams of Black](https://github.com/dataarts/3-dreams-of-black), changed for the unicorn | Apache-2.0, `licenses/Apache-2.0.txt` |
| Concept car | `assets/cars/car.glb` | [Khronos sample assets](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept) | CC BY 4.0, logos excluded |
| Manga fonts | `manga/source/fonts` | Google Fonts | SIL OFL 1.1; Luckiest Guy is Apache-2.0. Texts in `licenses/` |
| Pictures on the cinema wall | `films/one-seat/posters` | Our own films | CC BY-NC 4.0 |
| Voice recordings | `films/*/vo` | ElevenLabs speech in the older films, Kokoro in the [avatar films](AVATAR-FILMS.md) and the newest ones | [ElevenLabs terms](https://elevenlabs.io/terms-of-use); Kokoro is Apache-2.0 |

The animal meshes were converted: scaled, turned, joined into one mesh and saved with their colours.

## Downloaded by the setup tool

- [Poly Haven](https://polyhaven.com/license) models, textures and skies, CC0
- [CMU motion capture](http://mocap.cs.cmu.edu), from the copy at [una-dinosauria/cmu-mocap](https://github.com/una-dinosauria/cmu-mocap). Free to use, also in commercial work. The data itself may not be resold, even converted.

For the [avatar films](AVATAR-FILMS.md), `setup_avatar_film.py` downloads:

- [vrm-avatar-maker](https://github.com/ffunch/vrm-avatar-maker) by Flemming Funch. The bodies, skins, hair and clothes come from MakeHuman and its community and are CC0. The program is MIT; the films use only its data
- [Kokoro](https://pypi.org/project/kokoro-onnx/) speech. The model and voices are Apache-2.0, the `kokoro-onnx` program is MIT

## Take care

- **ElevenLabs.** Commercial use of the recordings depends on the plan they were made with. Sound effects may be used inside a film but not shared as files.
- **Brand names.** Some props and lines name real brands, such as Cheetos and Nintendo, as jokes. Those trademarks belong to their owners, and nobody has endorsed this. Use made-up brands if you plan to sell something.
