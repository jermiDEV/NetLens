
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
