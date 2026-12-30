param(
  [string[]]$Tags = @('latest', 'pre-prod', 'canary'),
  [switch]$FailOnUntrusted
)

<#
  Reports who published the selected version of each package.

  npm falls back to a stored token if OIDC trusted publishing fails, so a
  green publish run does not prove OIDC was used. The registry records the
  real publisher, which makes this the reliable way to verify a release.

  Read-only: it only queries the public npm registry. Usage:
    pwsh workflow-helpers/check-npm-oidc.ps1
    pwsh workflow-helpers/check-npm-oidc.ps1 -Tags latest -FailOnUntrusted

  Output per row: publisher=GitHub Actions, trusted=yes and provenance=yes mean
  the version was published via trusted publishing. A person's name with
  trusted=no means the token fallback was used, so that workflow's Trusted
  Publisher entry on npmjs.com is missing or wrong.
#>

# Keep in sync with the packages that Lerna publishes (packages/*).
$packages = 'es-components', 'es-components-via-theme', 'es-components-wtw-theme', 'es-components-wtw-legacy-theme'
$rows = foreach ($packageName in $packages) {
  $distTags = $null
  try {
    # no-cache avoids stale results right after a publish
    $distTags = Invoke-RestMethod "https://registry.npmjs.org/-/package/$packageName/dist-tags" `
      -Headers @{ 'Cache-Control' = 'no-cache' } -ErrorAction Stop
  } catch {
    Write-Warning "Unable to query npm dist-tags for $packageName`: $($_.Exception.Message)"
  }

  foreach ($tag in $Tags) {
    $version = if ($distTags) { $distTags.$tag } else { $null }
    $document = $null
    if ($version) {
      try {
        $document = Invoke-RestMethod "https://registry.npmjs.org/$packageName/$version" `
          -Headers @{ 'Cache-Control' = 'no-cache' } -ErrorAction Stop
      } catch {
        Write-Warning "Unable to query npm metadata for $packageName@$version`: $($_.Exception.Message)"
      }
    }

    [pscustomobject]@{
      Package    = $packageName
      Tag        = $tag
      Version    = $version
      Publisher  = if ($document) { $document._npmUser.name } else { 'n/a' }
      Trusted    = if ($document -and $document._npmUser.trustedPublisher) { 'yes' } else { 'no' }
      Provenance = if ($document -and $document.dist.attestations) { 'yes' } else { 'no' }
    }
  }
}

$rows | ForEach-Object {
  '{0} [{1}] {2} | publisher={3} | trusted={4} | provenance={5}' -f $_.Package, $_.Tag, $_.Version, $_.Publisher, $_.Trusted, $_.Provenance
}

if ($FailOnUntrusted -and @($rows | Where-Object { $_.Version -and $_.Trusted -eq 'no' }).Count -gt 0) {
  Write-Error 'At least one published package was not published through npm trusted publishing.'
  exit 1
}
