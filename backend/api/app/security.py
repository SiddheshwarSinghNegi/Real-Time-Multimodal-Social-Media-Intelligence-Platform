import os, json, time, jwt, requests
from fastapi import HTTPException, Header

ALLOW_ANON = os.getenv("ALLOW_ANON","false").lower() == "true"
JWT_AUDIENCE = os.getenv("JWT_AUDIENCE","rtmmsmi-api")
JWT_ISSUER = os.getenv("JWT_ISSUER","")
JWT_JWKS_URL = os.getenv("JWT_JWKS_URL","")

_cached_keys = None
_cached_at = 0

def _jwks():
    global _cached_keys, _cached_at
    if time.time() - _cached_at > 300 or not _cached_keys:
        resp = requests.get(JWT_JWKS_URL, timeout=3)
        resp.raise_for_status()
        _cached_keys = resp.json()
        _cached_at = time.time()
    return _cached_keys

def get_current_user(authorization: str | None = Header(default=None)):
    if ALLOW_ANON and not authorization:
        return {"sub":"anonymous","roles":["ROLE_ADMIN"]}
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing Bearer token")
    token = authorization.split(" ",1)[1]
    unverified = jwt.get_unverified_header(token)
    jwks = _jwks()
    key = next((k for k in jwks.get("keys",[]) if k.get("kid")==unverified.get("kid")), None)
    if not key:
        raise HTTPException(401, "Unknown key")
    public_key = jwt.algorithms.RSAAlgorithm.from_jwk(json.dumps(key))
    try:
        payload = jwt.decode(token, public_key, algorithms=[unverified.get("alg","RS256")], audience=JWT_AUDIENCE, issuer=JWT_ISSUER)
        return payload
    except Exception as e:
        raise HTTPException(401, f"Invalid token: {e}")
