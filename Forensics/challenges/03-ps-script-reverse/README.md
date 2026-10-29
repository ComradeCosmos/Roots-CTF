# The Silent Script

**Category:** Digital Forensics / PowerShell Analysis  
**Difficulty:** Easy–Medium  
**Artifact:** `The_Silent_Script.ps1`  
**Flag format:** `flagfall{...}`

## Scenario

An analyst recovered a PowerShell diagnostic script. It runs and prints a routine status message, but the source contains suspicious strings and a value assembled from multiple variables.

Inspect the script and recover the hidden flag.

## Objectives

1. Identify which variables contribute to the decoded value.
2. Reassemble the encoded string.
3. Decode it and submit the flag.

## Notes

- The script is deterministic and intended to run locally.
- It does not access the network, collect credentials, establish persistence, or modify files.
- You can solve the challenge by reading the script; executing it is not required.
- Some flag-like strings are decoys.

## Hint

Look for a string assembled from multiple variables, then identify the PowerShell/.NET method used to convert it into readable text.
