<#
  Reports who published the latest, pre-prod and canary version of each package.

  Why: npm falls back to a stored token if OIDC trusted publishing fails, so a
  green publish run does not prove OIDC was used. The registry records the real
  publisher, so this check is the reliable way to verify a release.

  Read-only: it only queries the public npm registry. Usage:
    pwsh workflow-helpers/check-npm-oidc.ps1

  Output per row: publisher=GitHub Actions, trusted=yes and provenance=yes mean
  the version was published via trusted publishing. A person's name with
  trusted=no means the token fallback was used, so that workflow's Trusted
  Publisher entry on npmjs.com is missing or wrong (check the organization
  case, workflow filename and environment).
#>

# Keep in sync with the packages that Lerna publishes (packages/*).
$pkgs = 'es-components', 'es-components-via-theme', 'es-components-wtw-theme', 'es-components-wtw-legacy-theme'
$tags = 'latest', 'pre-prod', 'canary'

$rows = foreach ($p in $pkgs) {
  $distTags = $null
  # no-cache avoids stale results right after a publish
  try { $distTags = Invoke-RestMethod "https://registry.npmjs.org/-/package/$p/dist-tags" -Headers @{ 'Cache-Control' = 'no-cache' } -ErrorAction Stop } catch { }

  foreach ($t in $tags) {
    $version = if ($distTags) { $distTags.$t } else { $null }
    $doc = $null
    if ($version) {
      try { $doc = Invoke-RestMethod "https://registry.npmjs.org/$p/$version" -Headers @{ 'Cache-Control' = 'no-cache' } -ErrorAction Stop } catch { }
    }

    [pscustomobject]@{
      Package    = $p
      Tag        = $t
      Version    = $version
      Publisher  = if ($doc) { $doc._npmUser.name } else { 'n/a' }
      Trusted    = if ($doc -and $doc._npmUser.trustedPublisher) { 'yes' } else { 'no' }
      Provenance = if ($doc -and $doc.dist.attestations) { 'yes' } else { 'no' }
    }
  }
}

$rows | ForEach-Object {
  '{0} [{1}] {2} | publisher={3} | trusted={4} | provenance={5}' -f $_.Package, $_.Tag, $_.Version, $_.Publisher, $_.Trusted, $_.Provenance
}
