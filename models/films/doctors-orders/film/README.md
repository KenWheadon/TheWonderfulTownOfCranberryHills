# Notes from the build

Built with the general `film.py` and `acting.py` of Say It Out Loud, the doctor from Second Opinion, Cheeto Clown from Rug Pull and the goat from Hold the Pastrami. New here: `orders.py` (the examination room and its props) and `triangle.py` (the clown in the shape of a triangle).

- **Order.** `voices.py KOKORO`, `heard.py`, `mix.py ../out/mix.wav`, `hearmix.py`, `film.py draft --shot S01 --res 640x360 --spp 3` for every shot (with `MB=2 GB=1` it is twice as fast), `join.py ../out/doctors-orders-preview.mp4`, `story.py`, `docs.py`.
- **Red-Handed came first and was thrown away.** Five places, six people, and a rule of the law that nobody had told the audience before the joke that needed it. This film is one room, one want, and nothing is used that was not on screen before.
- **The triangle.** His own head, hands and shoes stick out of a prism in the same suit; a mask modifier hides the rest of him, and he crouches so that the head ends up in the middle. `h.TIP` is the piece the goat bites off. Under it he is Cheeto all the way through. `KNOW YOUR SHAPES` has a triangle and a trapezoid on it, and hangs next to him in the last shot.
- **Heads stay upright.** `actor.py` used to turn a head by the shortest way, so a clown who looked sideways also leaned over and showed the camera only wig. Now the crown stays up (`level=0` for the old way).
- **Eyes turn.** `place.eyes` adds the shape keys `gx`, `gz` and `cross` to anybody. Cross-eyed is how you watch a carrot.
- **Page turns.** `orders.chart(states, ticks)` throws the page over the top and shows the next one. Hands point at the edge of the page, not at its first letter.
- **Silence.** Every time an order is obeyed the music stops first. After "That's a triangle" there is nothing for a moment. Keep it.
