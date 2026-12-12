# Export only after the corresponding CVAT round has actually been completed.
# The script never overwrites existing snapshots.
$ErrorActionPreference = 'Stop'

$hostUrl = 'http://localhost:8080'
$user = 'thhuyen'

Write-Host 'Known project mappings:'
Write-Host '  L3 round-1 author/preflight task=50 job=60'
Write-Host '  L2 round-1 K1 backup task=51 job=61'
Write-Host '  L1 round-1 K2 backup task=52 job=62'
Write-Host ''
Write-Host 'Do not export these as r2 snapshots unless the round-2 work was actually completed in CVAT.'
Write-Host 'This helper is intentionally manual to prevent mislabeling historical snapshots.'

$confirm = Read-Host 'Enter EXPORT if you have completed the selected CVAT round'
if ($confirm -ne 'EXPORT') {
    Write-Host 'No export performed.'
    exit 0
}

$task = Read-Host 'Enter the verified CVAT task ID'
$out = Read-Host 'Enter a new output path under ket-qua/snapshots'
python scripts/export_snapshot.py --host $hostUrl --user $user --task ([int]$task) --out $out
