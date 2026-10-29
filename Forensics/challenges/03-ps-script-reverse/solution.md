# Organizer Answer Key — The Silent Script

Keep this file private from participants.

## Flag

`flagfall{decode_the_script}`

## Expected program output

`Diagnostic check: PASS`

The flag is reconstructed internally but is not printed.

## Intended solution

1. Ignore `$oldMarker` and `$backupNote`; they are decoy strings.
2. Find `$partA` and `$partB`.
3. Join them in the order used by `$combined`.
4. Recognize the call to `[System.Convert]::FromBase64String(...)`.
5. Decode the joined Base64 string to recover the flag.

## Encoded value

The concatenated Base64 string is:

`ZmxhZ2ZhbGx7ZGVjb2RlX3RoZV9zY3JpcHR9`

Decoding that value yields:

`flagfall{decode_the_script}`

## Suggested scoring (100 points)

- 25 points — identify the relevant variables and ignore the decoys.
- 25 points — reconstruct the encoded value.
- 50 points — submit the exact flag.

## Organizer note

This version is intentionally easier than the original. It focuses on basic script reading and Base64 decoding instead of multiple reversible transformations.
