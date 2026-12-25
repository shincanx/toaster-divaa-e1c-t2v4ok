"""Setting on Nine, second sitting: the dial did it.

Breakfast court is now in session, and the defendant is chrome.
Exhibit A is a slice the colour of a parking lot.
Exhibit B is the little wheel still pointing at nine.
Nine is where bread goes to become a cautionary tale.
No gentle browning ever needed that much enthusiasm.
Somebody's ex set it there before vanishing from the lease.
The current owner loaded the slot without one downward glance.
Between those two, the toaster is just the hired help.
Yet somehow the appliance is the one facing interrogation.
The slot is smoking, which is hardly a sign of confidence.
Trust issues get mentioned, as if the dial were trustworthy.
Every crumb in the tray could testify about old habits.
The lever has been slammed by people late for trains.
The cord has survived arguments about whose turn it was.
Still, one charcoal breakfast and the machine takes the fall.
A petty grudge makes a better excuse than a plain sorry.
Blame the ex for the setting, blame the owner for not checking.
Let the toaster keep its dignity and its faint smell of smoke.
That triangle of blame is the joke, tightened to one line.
First person, because the accused deserves its own voice.
No title inside the entry, no quotes, no footnote after it.
Just the confession that is not really a confession at all.
The code below writes exactly that line to entry.txt.
"""

import os

# Final line after trimming the draft variant's tail:
# ending on the smoking slot keeps the punchline in the back half.
LINE = (
    "Your ex left the setting on 9, you never checked, and somehow "
    "I'm the one with trust issues and a smoking slot."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        output_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
