# Webcam Motion Detection with Email Alerts

A Python project that uses OpenCV to detect changes in a webcam feed, highlight
moving objects, and save snapshots. An email helper sends an image attachment
through Gmail's SMTP server.

## Features

- Live webcam preview with bounding boxes around detected motion.
- Motion detection using grayscale frames, Gaussian blur, and frame differences.
- Filters out small contours to reduce minor visual noise.
- Saves detected-motion snapshots in `images/`.
- Email helper with TLS and image attachments.
- Email credentials supplied through environment variables.

## Requirements

- Python 3.10–3.12. The email helper uses `imghdr`, which is unavailable in Python
  3.13 and later.
- OpenCV (`opencv-python`). The remaining imports are Python standard-library modules.
- A working webcam, camera permissions, and a desktop capable of displaying OpenCV windows.
- Internet access and a Gmail account with an app password for sending email.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Captures webcam frames, detects motion, and saves snapshots. |
| `emailing.py` | Sends an image by email; can also be run independently. |
| `.env.example` | Template for the three required environment variables. |
| `.env` | Your private local settings; excluded from Git. |
| `ENVIRONMENT.md` | Additional environment configuration instructions. |
| `.gitignore` | Excludes credentials, environments, caches, and captured images. |

There are currently **two executable Python files**, not three. The `.env` file
is configuration loaded into your shell, rather than a Python program.

## Setup

Run these commands from the project directory. These instructions use macOS/Linux
with Bash or Zsh.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install opencv-python
mkdir -p images
```

If you already have a compatible virtual environment, activate it instead of
creating it again. Use Python 3.10 or 3.11 in the first command if appropriate.

For a new checkout, create your local configuration:

```sh
cp .env.example .env
```

Do not overwrite an existing `.env` that already contains your settings. Edit it
with your own values:

```sh
EMAIL_PASSWORD='your-gmail-app-password'
EMAIL_SENDER='sender@gmail.com'
EMAIL_RECEIVER='receiver@example.com'
```

Use a Gmail app password for `EMAIL_PASSWORD`. Keep actual credentials out of
source files and commits; `.env.example` should contain placeholders only.

## Load `.env`

Before running either Python script, export the settings in the same terminal:

```sh
set -a
source .env
set +a
```

Repeat this step when opening a new terminal. Python does not automatically load
`.env`. In PyCharm, you can instead set `EMAIL_PASSWORD`, `EMAIL_SENDER`, and
`EMAIL_RECEIVER` in your run configuration's environment variables.

## Run `main.py`

With the environment activated and settings loaded:

```sh
python main.py
```

Allow camera access if prompted. The application uses camera index `0`, compares
frames against the first frame, and saves snapshots under `images/`. Press **q**
while the video window has focus to exit.

**Current limitation:** when detected motion ends, `main.py` calls `send_email()`
without its required `image_path` argument. This raises a `TypeError` instead of
sending the alert. To enable that path, change the call to
`send_email(image_with_object)`. The standalone email helper below already passes
an image path.

## Run `emailing.py`

The standalone script expects an existing image at `images/19.png`. Put a valid
PNG at that location, then run:

```sh
python emailing.py
```

This sends a real email to `EMAIL_RECEIVER` with that image attached. To send a
different image without editing the script:

```sh
python -c 'from emailing import send_email; send_email("images/example.png")'
```

Replace `images/example.png` with the path to an existing image.

## Troubleshooting

- **`KeyError: EMAIL_PASSWORD` (or another setting):** load all three environment
  variables before starting either script, including the webcam script.
- **`ModuleNotFoundError: cv2`:** activate your virtual environment and install
  `opencv-python` there.
- **`ModuleNotFoundError: imghdr`:** use Python 3.10–3.12.
- **Missing image:** create `images/` and provide the image expected by the email helper.
- **Camera/OpenCV error:** check camera permissions and availability. The current
  webcam script does not handle failed frame capture.
- **SMTP authentication failure:** verify the sender address and Gmail app password.

Captured images are not automatically deleted. The `images/` directory and `.env`
are ignored by Git and must be created locally after a fresh clone.
