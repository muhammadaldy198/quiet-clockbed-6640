"""Write the worst alarm clock image to the entry file.

Rebuild after the bells candidate tied the counting
entry on the no-text scenario: a tied gate is a
failed gate, so this is a different mechanism. The
sleepy orange cat sleeps inside the alarm clock
itself while its bells shake frantically around it.
No text or numerals anywhere in the image.
"""

import os
import shutil


def main() -> None:
    """Copy the 1024x1024 JPEG beside this file to /output."""
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"),
                    "/output/entry.png")


if __name__ == "__main__":
    main()
