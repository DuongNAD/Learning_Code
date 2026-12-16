# Run one demo file with jjwt 0.11.5 from the local Maven cache.
# Usage: .\run.ps1 CreateToken.java
param([Parameter(Mandatory = $true)][string]$File)

$m2 = Join-Path $env:USERPROFILE ".m2\repository"
$jars = @(
  "io\jsonwebtoken\jjwt-api\0.11.5\jjwt-api-0.11.5.jar",
  "io\jsonwebtoken\jjwt-impl\0.11.5\jjwt-impl-0.11.5.jar",
  "io\jsonwebtoken\jjwt-jackson\0.11.5\jjwt-jackson-0.11.5.jar",
  "com\fasterxml\jackson\core\jackson-databind\2.14.2\jackson-databind-2.14.2.jar",
  "com\fasterxml\jackson\core\jackson-core\2.14.2\jackson-core-2.14.2.jar",
  "com\fasterxml\jackson\core\jackson-annotations\2.14.2\jackson-annotations-2.14.2.jar"
)
$cp = ($jars | ForEach-Object { Join-Path $m2 $_ }) -join ";"
java -cp $cp $File
