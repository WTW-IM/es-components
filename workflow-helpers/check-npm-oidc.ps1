param(
  [string[]]$Tags = @('latest', 'pre-prod', 'canary'),
  [string]$PublishedPackagesFile,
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
    pwsh workflow-helpers/check-npm-oidc.ps1 -Tags latest -PublishedPackagesFile <lerna-summary.json> -FailOnUntrusted

  Output per row: publisher=GitHub Actions, trusted=yes and provenance=yes mean
  the version was published via trusted publishing. A person's name with
  trusted=no means the token fallback was used, so that workflow's Trusted
  Publisher entry on npmjs.com is missing or wrong.
#>

# Keep in sync with the packages that Lerna publishes (packages/*).
$packages = 'es-components', 'es-components-via-theme', 'es-components-wtw-theme', 'es-components-wtw-legacy-theme'
$versionsToCheck = @()

if ($PublishedPackagesFile) {
  if (-not (Test-Path -LiteralPath $PublishedPackagesFile -PathType Leaf)) {
    Write-Output 'Lerna produced no publish summary; no packages were published in this run. Skipping verification.'
    exit 0
  }

  try {
    $publishedPackages = @(Get-Content -LiteralPath $PublishedPackagesFile -Raw | ConvertFrom-Json -ErrorAction Stop)
  } catch {
    Write-Error "Unable to read Lerna publish summary '$PublishedPackagesFile': $($_.Exception.Message)"
    exit 1
  }

  if ($publishedPackages.Count -eq 0) {
    Write-Output 'Lerna publish summary is empty; no packages were published in this run. Skipping verification.'
    exit 0
  }

  foreach ($publishedPackage in $publishedPackages) {
    $packageName = [string]$publishedPackage.packageName
    $version = [string]$publishedPackage.version
    if ($packageName -notin $packages -or [string]::IsNullOrWhiteSpace($version)) {
      Write-Error "Invalid package entry in Lerna publish summary: $($publishedPackage | ConvertTo-Json -Compress)"
      exit 1
    }

    $versionsToCheck += [pscustomobject]@{
      Package = $packageName
      Tag     = $Tags -join ','
      Version = $version
    }
  }
} else {
  foreach ($packageName in $packages) {
    $distTags = $null
    try {
      # no-cache avoids stale results right after a publish
      $distTags = Invoke-RestMethod "https://registry.npmjs.org/-/package/$packageName/dist-tags" `
        -Headers @{ 'Cache-Control' = 'no-cache' } -ErrorAction Stop
    } catch {
      Write-Warning "Unable to query npm dist-tags for $packageName`: $($_.Exception.Message)"
    }

    foreach ($tag in $Tags) {
      $versionsToCheck += [pscustomobject]@{
        Package = $packageName
        Tag     = $tag
        Version = if ($distTags) { [string]$distTags.$tag } else { $null }
      }
    }
  }
}

$rows = foreach ($target in $versionsToCheck) {
  $packageName = $target.Package
  $version = $target.Version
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
    Tag        = $target.Tag
    Version    = $version
    Publisher  = if ($document) { $document._npmUser.name } else { 'n/a' }
    Trusted    = if ($document -and $document._npmUser.trustedPublisher) { 'yes' } else { 'no' }
    Provenance = if ($document -and $document.dist.attestations) { 'yes' } else { 'no' }
  }
}

$rows | ForEach-Object {
  '{0} [{1}] {2} | publisher={3} | trusted={4} | provenance={5}' -f $_.Package, $_.Tag, $_.Version, $_.Publisher, $_.Trusted, $_.Provenance
}

if ($FailOnUntrusted -and @($rows | Where-Object { $_.Version -and $_.Trusted -eq 'no' }).Count -gt 0) {
  Write-Error 'At least one published package was not published through npm trusted publishing.'
  exit 1
}
