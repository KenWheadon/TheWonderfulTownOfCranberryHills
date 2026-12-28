# Spaghetti Hands

A man with spaghetti for hands drives with his teeth. A police officer asks for his licence and registration.

Episode 7 in the [wiki](../../../wiki/README.md): [7. Speg hands](https://www.youtube.com/watch?v=mZz1JAjhctg&list=PLNmQumVO6xuE). Length 0:54.

## Set it up

```
python models/tools/setup_avatar_film.py spaghetti-hands
```

The tool prints the commands for one test picture. How these films work is in the [avatar film guide](../../AVATAR-FILMS.md).

- Code: [`film/`](film/). The shots are the functions at the end of [`shots.py`](film/shots.py)
- Storyboard, from the finished film: [storyboard.jpg](storyboard.jpg)
- Voices ([Kokoro](../../VOICES.md#voices-made-with-kokoro)): The man `am_michael`, the cop `am_onyx`
- Voice recordings: [`vo/`](vo/), one file per line, with words and lengths in [`lines.json`](vo/lines.json)
- Look tests and reference pictures: [`stills/`](stills/)

The whole film, from `workspace/spaghetti-hands`:

```
bash render_all.sh
v/bin/python audio.py
v/bin/python edit.py            # joins pictures, title and sound into final.mp4
```

## Script

*A quiet suburban street, low sun. A MAN in a grey polo shirt stands at his red car. His hands are spaghetti in sauce. He tries the door handle. The noodles slide off it. He looks at his hands.*

*He goes in through the back window, legs in the air, and wriggles forward between the seats.*

*He tries to turn the key. The noodles only drape over it. A bare foot rises into frame, and his toes turn the key. The engine starts.*

*Driving. The noodles flop uselessly on the steering wheel.*

**MAN:** I'm gonna bite it.

*He steers with his teeth. A police car pulls in behind him. A moustached COP leans down to the window.*

**COP:** License and registration.

*The man looks at the glove box. He looks at his noodle hands.*

**MAN:** Aaaaaaah!

*The cop stares. The spaghetti falls off. Underneath are real fingers. He wiggles them.*

**MAN:** Yes!

*Title: SPAGHETTI HANDS*
