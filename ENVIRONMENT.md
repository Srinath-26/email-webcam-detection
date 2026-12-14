# Email configuration

The application reads `EMAIL_PASSWORD`, `EMAIL_SENDER`, and `EMAIL_RECEIVER`
from environment variables. `EMAIL_PASSWORD` should be your Gmail app password.

For a new checkout, copy `.env.example` to `.env` and replace the example values.
Keep `.env` private; it is excluded by `.gitignore`. The current local `.env`
already contains your existing settings.

From the project directory, load the settings into your terminal before running:

```sh
set -a
source .env
set +a
python main.py
```

Use your project's Python virtual environment. The application does not
automatically load `.env`. When running through PyCharm, set these three variables
in the run configuration's Environment variables field instead.

Missing variables raise an error naming the required setting. Never commit `.env`
or replace the environment lookups with real credentials in the Python files.
