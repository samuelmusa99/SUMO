param([Parameter(Mandatory)][int]$Semilla, [Parameter(Mandatory)][ValidateSet(26,28)][int]$Verde)
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $source = (Resolve-Path '../../../../../../../01_Red_Y_Demanda/propuesta_final').Path
    $original = "../../con_avenida/semilla_$Semilla"
    $run = "verde_$Verde/semilla_$Semilla"
    New-Item -ItemType Directory -Force $run | Out-Null
    Copy-Item "$original/medicion.add.xml" "$run/medicion.add.xml"
    & sumo -n "verde_$Verde/costanera.net.xml" -r "$source/costanera.rou.xml,$original/demanda.rou.xml" -a "$source/paradas.add.xml,$run/medicion.add.xml" --end 5400 --seed $Semilla --time-to-teleport -1 --tripinfo-output "$run/viajes.xml" --tripinfo-output.write-unfinished true --statistic-output "$run/estadisticas.xml" --no-step-log true -v true 2> "$run/avisos.log"
    if ($LASTEXITCODE) { throw (Get-Content -Raw "$run/avisos.log") }
    [xml]$stats = Get-Content -Raw "$run/estadisticas.xml"
    [xml]$trips = Get-Content -Raw "$run/viajes.xml"
    [xml]$measurements = Get-Content -Raw "$run/tramos.xml"
    $times = @{}
    foreach ($trip in $trips.SelectNodes('/tripinfos/tripinfo')) {
        if ([double]$trip.arrival -ge 0) {
            $times[$trip.id] = [double]$trip.duration + [double]$trip.departDelay
        }
    }
    $raw = @(Import-Csv "../comparacion_semilla_$Semilla.csv")
    $project = $raw | Where-Object escenario -eq 'con_avenida'
    $group = Import-Csv "$original/grupo_30.csv"
    $completed = @($group | Where-Object { $times.ContainsKey($_.id) })
    $accesses = 'semaforo_caminoreal_FA','semaforo_caminoreal_elejercito','semaforo_caminoreal_costanera'
    $edges = @{}
    foreach ($edge in $measurements.SelectNodes('//edge')) { $edges[$edge.id] = $edge }
    $loss = ($accesses | ForEach-Object { [double]$edges[$_].timeLoss } | Measure-Object -Sum).Sum
    $presence = ($accesses | ForEach-Object { [double]$edges[$_].sampledSeconds } | Measure-Object -Sum).Sum
    $project.grupo_30_completados = $completed.Count
    $project.viajes_completados = $times.Count
    $project.en_red = $stats.statistics.vehicles.running
    $project.pendientes = $stats.statistics.vehicles.waiting
    $project.perdida_media_s = $stats.statistics.vehicleTripStatistics.timeLoss
    $project.colisiones = $stats.statistics.safety.collisions
    $project.teletransportes = $stats.statistics.teleports.total
    $project.hacia_perrokero_hmd = $edges['semaforocaminorea_haciaperrokero'].entered
    $project.avenida_hmd = $edges['av_proyeccion_entrada'].entered
    $project.perdida_accesos_hmd_veh_s = [Math]::Round($loss,2)
    $project.presencia_accesos_hmd_veh_s = [Math]::Round($presence,2)
    $group | ForEach-Object { [pscustomobject]@{id=$_.id;tiempo_s=$times[$_.id]} } | Export-Csv "$run/grupo_30.csv"
    $project.escenario = "verde_$Verde"
    $project | Export-Csv "$run/indicadores.csv"
    Write-Host "Completada semilla $Semilla"
}
finally { Pop-Location }

