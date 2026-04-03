# Auto Clicker

A simple auto clicker with a small GUI window.

## Usage

1. Open the exe file
2. Click **Enable** in the window
3. Click **Mouse Button X1** (toggle) to start clicking
4. Release X1 button to stop

## Controls

| Enable / Disable button --> Turns the auto clicker on or off |
| Toggle mouse button X1 --> Starts auto clicking |
| Toggle (press 2nd time) X1 --> Stops auto clicking |

## Click speed

By default the clicker fires between 42 and 52 milliseconds per click.
To change this, edit the `DelayClicking` value in the source code (src/main.py):

DelayClicking = [42, 52]  # 1 = 0.001 second


## Requirements

In Command prompt / Powershell / IDE terminal:
pip install pynput

Note: Windows Defender may flag the executable because it simulates mouse clicks. This is a false positive.