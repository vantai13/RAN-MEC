"""Run the four-scenario E3 pilot. The main E3 runner owns checkpointing."""

import sys

from runs import e3


if __name__ == "__main__":
    sys.argv.insert(1, "pilot")
    e3.main()
