# CTF Challenge Documentation: ZIP Over the Wire

## Challenge Overview

-   **Category:** Digital Forensics / Network Analysis
-   **Difficulty:** Easy--Medium
-   **Artifact:** `zip_download_forensics_flooded.pcap`
-   **Recommended Tool:** Wireshark
-   **Flag Format:** `flagfall{...}`

## Scenario

A routine network capture was collected from a lab environment. The
capture contains a large amount of ordinary web traffic, several HTTP
transactions, and multiple file transfers. Somewhere in the traffic, a
client downloads an archive that contains evidence relevant to the
investigation.

Your task is to inspect the capture, identify the relevant download,
recover the archive, and examine its contents to find the flag.

## Objectives

1.  Open the PCAP in Wireshark and identify the HTTP traffic.
2.  Locate the request and response associated with the suspicious ZIP
    download.
3.  Reconstruct or export the downloaded archive from the capture.
4.  Inspect the archive and retrieve the flag.

## Challenge Details

-   The capture contains approximately 1,900 packets and many HTTP
    transactions.
-   The target download is requested from `/downloads/backup.zip`.
-   The lab server is `192.168.56.20`.
-   The client is `192.168.56.101`.
-   The HTTP host is `intranet.lab.local`.
-   The downloaded ZIP archive contains a single file named `flag.txt`.

These details may be provided to participants as hints, or removed to
make the challenge less guided.

## Suggested Workflow

1.  Open `zip_download_forensics_flooded.pcap` in Wireshark.
2.  Apply the display filter `http` to narrow the view to HTTP traffic.
3.  Search the packet list or use **Find Packet** to look for
    `backup.zip`.
4.  Select the matching HTTP request and inspect the corresponding
    server response.
5.  Use **File → Export Objects → HTTP** to review downloadable HTTP
    objects, if Wireshark identifies the response as an exportable
    object.
6.  Save the relevant ZIP object to disk.
7.  Open the ZIP archive and read `flag.txt`.

If the object is not available through HTTP Export Objects, inspect the
TCP stream for the relevant request and response, or follow the stream
and recover the response body.

## Hints

### Hint 1

The capture is noisy by design. Start by filtering for HTTP rather than
inspecting every packet manually.

### Hint 2

Look for a request whose URI ends with `backup.zip`.

### Hint 3

The flag is not directly embedded in the HTTP request. Recover the ZIP
file from the server's response and inspect its contents.

## Organizer Answer Key

**Target request:** `GET /downloads/backup.zip`

**Expected result:** Recover a ZIP archive containing `flag.txt`.

**Flag:** `flagfall{z1p_ov3r_n3tw0rk_c@ptur3}`

## Validation Notes

The intended solve path is to identify the HTTP download in the PCAP,
extract the archive from the response, and read `flag.txt`. The ZIP
archive inside the capture contains only `flag.txt`.

## Deployment Notes

-   Distribute the PCAP artifact as the challenge attachment.
-   Keep the Organizer Answer Key section private if participants should
    solve the challenge without seeing the flag.
-   Ensure the flag format and spelling match the value configured on
    the CTF platform.
