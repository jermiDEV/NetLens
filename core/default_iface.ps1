# Returns the IPv4 address of the *connected* interface that carries the
# default route. Output is an ASCII IP address so Python can read it back
# safely regardless of the console codepage.
#
# Interfaces in "Disconnected" state are skipped: Windows happily keeps a
# stale default route for a cable that is physically unplugged, and picking
# it would send every ARP scan into a dead adapter.

$best = $null

$routes = Get-NetRoute -DestinationPrefix '0.0.0.0/0' -AddressFamily IPv4 -ErrorAction SilentlyContinue

$rows = foreach ($r in $routes) {
    $api = Get-NetIPInterface -InterfaceIndex $r.InterfaceIndex -AddressFamily IPv4 |
        Select-Object -First 1
    if (-not $api -or $api.ConnectionState -ne 'Connected') { continue }

    [PSCustomObject]@{
        Idx = $r.InterfaceIndex
        M   = ($r.RouteMetric + $api.InterfaceMetric)
    }
}

$best = $rows | Sort-Object M | Select-Object -First 1

if (-not $best) { exit 0 }

$addr = Get-NetIPAddress -InterfaceIndex $best.Idx -AddressFamily IPv4 -ErrorAction SilentlyContinue |
    Where-Object { $_.IPAddress -notlike '169.254.*' } |
    Select-Object -First 1

if ($addr) { $addr.IPAddress }
