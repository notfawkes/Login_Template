from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])

# Your teammate: add /signup and /login (email + password + JWT) routes here.
# You: add /google, /github, /magic-link, /verify routes here.
#
# Keep it in this one file for now since it's a hackathon - split into
# auth_password.py / auth_oauth.py later only if it gets messy.
