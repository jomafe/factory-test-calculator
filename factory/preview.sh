#!/usr/bin/env bash
# Factory preview (trusted, read from main): serve the checked-out branch's web/ on 127.0.0.1:$PORT
# until the runner stops it. The runner captures it in headless Chromium for the UX/UI reviewers.
exec python3 -m http.server "$PORT" --bind 127.0.0.1 --directory web
