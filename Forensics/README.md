# Forensics Challenge 01 : Hidden in the Access Logs

## Overview

- Category: Digital Forensics
- Difficulty: Easy
- Artifact: `apache_access_ctf.log`

## Description

A suspicious pattern was discovered in an Apache HTTP server access log during a routine investigation. At first glance, the log appears to contain ordinary web traffic, including page requests, API calls, and failed HTTP requests.

However, some requests may contain more than meets the eye.

Analyze the provided access log, identify the suspicious HTTP requests, and reconstruct the hidden URL.

## Objectives

1. Analyze the Apache access log and identify anomalous HTTP requests.
2. Determine which requests contain encoded data.
3. Extract and arrange the hexadecimal fragments in the correct order.
4. Decode the reconstructed hexadecimal string to recover the hidden URL.

## Files

| File | Description |
|---|---|
| `apache_access_ctf.log` | Apache HTTP server access log containing normal traffic and hidden hexadecimal fragments |

## Hints

<details>
<summary>Hint 1</summary>

Look for requests that appear unusual compared to ordinary website routes.
</details>

<details>
<summary>Hint 2</summary>

Some URL paths contain hexadecimal characters. Pay attention to their timestamps and request order.
</details>

<details>
<summary>Hint 3</summary>

Combine the hexadecimal fragments in chronological order and decode the resulting bytes as ASCII.
</details>

## Flag / Solution

<details>
<summary>Click to reveal the solution</summary>

The suspicious requests contain fragments of a hexadecimal-encoded URL.

**Solution approach:**

1. Filter the access log for suspicious HTTP request paths.
2. Extract the hexadecimal fragments from those paths.
3. Sort the fragments by timestamp.
4. Concatenate the fragments without adding spaces.
5. Decode the resulting hexadecimal string into ASCII.

The recovered URL is:

`https://pastebin.com/raw/8QmWxjSP`

</details>

## Learning Outcomes

- Apache access log analysis
- Identification of anomalous HTTP requests
- Hexadecimal encoding and ASCII decoding
- Timeline-based artifact reconstruction

## Disclaimer

This challenge is intended for educational use in a controlled CTF environment. All log entries and activity are simulated for forensic analysis.
