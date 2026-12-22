# Clakka

![Clakka](png/logo-man-and-machine.png)

Clakka is half man, half machine, and proud of both halves. Put him on anything you made with AI help, so nobody has to guess, and nobody has to apologize. The name is a portmanteau of Claude + Ilkka, the machine and the man who made him.

Clakka says that AI was used. He doesn't say that the result is good, checked, or correct. That part is still on you.

## Badges

| Light | Dark |
|---|---|
| ![Made with AI and proud of it](badges/made-with-ai-light.svg) | ![Made with AI and proud of it](badges/made-with-ai-dark.svg) |
| ![Hell yeah, we used AI here](badges/hell-yeah-light.svg) | ![Hell yeah, we used AI here](badges/hell-yeah-dark.svg) |
| ![Man and machine made this together](badges/man-and-machine-light.svg) | ![Man and machine made this together](badges/man-and-machine-dark.svg) |

To use one in your own README, copy the file into your project and add:

```markdown
![Made with AI and proud of it](made-with-ai-light.svg)
```

Alternatively, use the following link:

[![Hell yeah, we used AI here](https://raw.githubusercontent.com/ikokkari/Clakka/HEAD/badges/hell-yeah-light.svg)](https://github.com/ikokkari/Clakka)

## Moods

| Proud | Puzzled | Smug | Shocked | Eureka | Grumpy | Delighted |
|---|---|---|---|---|---|---|
| ![proud](svg/clakka-proud.svg) | ![puzzled](svg/clakka-puzzled.svg) | ![smug](svg/clakka-smug.svg) | ![shocked](svg/clakka-shocked.svg) | ![eureka](svg/clakka-eureka.svg) | ![grumpy](svg/clakka-grumpy.svg) | ![delighted](svg/clakka-delighted.svg) |

Every mood comes as an SVG in `svg/` and as a 1024-pixel-wide transparent PNG in `png/`.

## Draw him yourself

`clakka.py` is the Python code that draws him, with nothing to install:

```python
from clakka import clakka

with open("clakka.svg", "w") as f:
    f.write(clakka("smug", size=400))
```

## Who made this

Ilkka Kokkarinen had the ideas, and Claude drew the pictures, originally for the slides of an introductory AI course.

## License

See the `LICENSE` file.
