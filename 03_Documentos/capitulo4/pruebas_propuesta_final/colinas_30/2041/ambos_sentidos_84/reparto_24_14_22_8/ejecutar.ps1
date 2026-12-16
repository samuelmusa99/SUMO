param([Parameter(Mandatory)][int]$Semilla)
$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
 $source='C:/Users/samue_yffy/Desktop/TRABAJO DE GRADO/SUMO-final-aforo-2026/01_Red_Y_Demanda/propuesta_final'
 $original="../con_avenida/semilla_$Semilla"
 $run="semilla_$Semilla"
 New-Item -ItemType Directory -Force $run | Out-Null
 Copy-Item "$original/medicion.add.xml" "$run/medicion.add.xml"
 & sumo -n red.net.xml -r "$source/costanera.rou.xml,$original/demanda.rou.xml" -a "$source/paradas.add.xml,$run/medicion.add.xml" --end 5400 --seed $Semilla --time-to-teleport -1 --tripinfo-output "$run/viajes.xml" --tripinfo-output.write-unfinished true --statistic-output "$run/estadisticas.xml" --no-step-log true 2> "$run/avisos.log"
 if($LASTEXITCODE){throw (Get-Content -Raw "$run/avisos.log")}
 Write-Host "Terminó la semilla $Semilla"
}
finally {Pop-Location}
