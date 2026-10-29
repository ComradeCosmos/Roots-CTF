$ErrorActionPreference = 'Stop'

# Legacy diagnostic markers
$oldMarker = 'flagfall{not_the_flag}'
$backupNote = 'flagfall{ignore_this_value}'

$partB = 'RlX3RoZV9zY3JpcHR9'
$partA = 'ZmxhZ2ZhbGx7ZGVjb2'

$combined = $partA + $partB
$decoded = [System.Text.Encoding]::ASCII.GetString(
    [System.Convert]::FromBase64String($combined)
)

if ($decoded.StartsWith('flagfall{') -and $decoded.EndsWith('}')) {
    Write-Output 'Diagnostic check: PASS'
}
else {
    Write-Output 'Diagnostic check: FAIL'
}
