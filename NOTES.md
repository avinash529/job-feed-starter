# Implementation Notes

1. Fixed city normalization to handle case differences and city aliases.
2. Fixed experience parsing to select the lowest number in a range.
3. Updated deduplication to compare company, title and city case-insensitively.
4. Added URL normalization to ignore tracking parameters such as utm_source, fbclid and gclid.
5. Added the search function with city, role and fresher filters.
6. Implemented newest-first sorting using posted_on.
7. Added a GET /jobs HTTP endpoint using Python's built-in HTTP server.
8. Tested the API endpoints and search filters locally.
9. All 3 provided pytest tests pass.
10. Replaced the original field-only deduplication approach with URL-aware deduplication; no original tests were modified.