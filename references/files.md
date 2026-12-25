# File uploads and storage

- Keep files in object storage (or disk for a small single-server app); keep their metadata in the database.
- Generate the stored name yourself. Never use the client's name as a path.
- Limit size and allowed types, and check the content, not only the extension.
- Keep private files private. Check permission, then issue a short-lived signed URL.
- For large files, let the client upload straight to storage with a signed URL, then verify the result before using it.
- Scan files when other users will open them.
- Delete orphaned files, and include files in retention and backups.
