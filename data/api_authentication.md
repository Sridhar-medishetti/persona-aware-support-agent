# API Authentication Guide

The platform uses Bearer Token authentication for API requests.

Correct header format:
Authorization: Bearer <access_token>

Common causes of 401 Unauthorized errors:
- Missing Authorization header
- Expired access token
- Invalid API key
- Wrong environment key used in production
- Token not prefixed with Bearer

Troubleshooting steps:
1. Verify the Authorization header.
2. Check whether the token has expired.
3. Regenerate the API key.
4. Confirm that the correct environment credentials are being used.
5. Review API permissions.