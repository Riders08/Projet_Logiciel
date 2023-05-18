from tkinter import LEFT, Misc, Button as tkButton

from typing_extensions import Literal


class Button(tkButton):
    """Custom button with color and command.

    Args:
        master (Misc): Frame to place the button.
        text (str): Text to display on the button.
        color (str, optional): Color of the button. Defaults to ... (system color).
        command ((), optional): Command to execute when the button is clicked. Defaults to None.
    """

    def __init__(
        self,
        master: Misc,
        text: str,
        color: str = "SystemButtonFace",
        command: () = None,
        side: Literal["left", "right", "top", "bottom"] = LEFT,
    ):
        super().__init__(
            master=master,
            text=text,
            disabledforeground=color,
            activebackground=color,
            command=command,
        )
        self.pack(side=side)
