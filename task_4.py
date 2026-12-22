import time
import subprocess


if __name__ == "__main__":
    while True:
        subprocess.run([
            "osascript",
            "-e",
            'display notification "Take a break!" with title "JT"'
        ])

        time.sleep(3)