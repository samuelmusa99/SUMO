param([int[]]$Seeds = @(1,2,3,4,5), [switch]$SoloRed, [switch]$OmitirRed, [switch]$ReusarControl)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$source = (Resolve-Path '../../../../../01_Red_Y_Demanda').Path
$control = Join-Path $source 'propuesta_final/costanera.net.xml'
 $project = '../../avenida_proyeccion/2041/costanera.net.xml'
$sourceDemand = Join-Path $source 'propuesta_final/demanda_perozo_2041.rou.xml'
[xml]$demand = Get-Content -Raw $sourceDemand
if (-not $OmitirRed) { foreach ($case in 'sin_avenida','con_avenida') {
    New-Item -ItemType Directory -Force $case | Out-Null
    $hasLink = $case -eq 'con_avenida'
    $baseNet = if($hasLink){$project}else{$control}
    '<nodes><node id="colinas_destino" x="1580" y="2240" type="dead_end"/></nodes>' | Set-Content "$case/colinas.nod.xml"
    $edges = '<edge id="colinas_actual" from="1835291683" to="colinas_destino" numLanes="2" speed="11.11" length="2200"/>'
    $links = '<connection from="fuerzas_armadas_entrada" to="colinas_actual" fromLane="0" toLane="0"/><connection from="fuerzas_armadas_entrada" to="colinas_actual" fromLane="1" toLane="1"/>'
    if($hasLink){
        $edges += '<edge id="colinas_proyectada" from="av_proyeccion_extremo" to="colinas_destino" numLanes="2" speed="13.89" length="650"/>'
        $links += '<connection from="av_proyeccion_entrada" to="colinas_proyectada" fromLane="0" toLane="0"/><connection from="av_proyeccion_entrada" to="colinas_proyectada" fromLane="1" toLane="1"/>'
    }
    "<edges>$edges</edges>" | Set-Content "$case/colinas.edg.xml"
    "<connections>$links</connections>" | Set-Content "$case/colinas.con.xml"
    & netconvert -s $baseNet -n "$case/colinas.nod.xml" -e "$case/colinas.edg.xml" -x "$case/colinas.con.xml" -o "$case/red.net.xml" --offset.disable-normalization true --geometry.avoid-overlap false --no-turnarounds true --junctions.corner-detail 5 --junctions.limit-turn-speed 5.5 --internal-junctions.vehicle-width 3 --rectangular-lane-cut false *> "$case/netconvert.log"
    if($LASTEXITCODE){throw (Get-Content -Raw "$case/netconvert.log")}
    if($hasLink){
        $netPath = (Resolve-Path "$case/red.net.xml").Path
        [xml]$net = Get-Content -Raw $netPath
        $controller = $net.SelectSingleNode("//connection[@from='av_proyeccion_salida'][@tl]").GetAttribute('tl')
        $program = $net.SelectSingleNode("//tlLogic[@id='$controller']")
        $phases = @($program.SelectNodes('phase'))
        if ($phases.Count -ne 12) { throw 'Se esperaban cuatro fases vehiculares de tres intervalos.' }
        foreach ($phase in $phases[9..11]) { [void]$program.RemoveChild($phase) }
        $net.Save($netPath)
    }
}
}
if ($SoloRed) { return }
$routes = @{}
foreach($route in $demand.SelectNodes('/routes/route')){$routes[$route.id]=$route.edges}
$transport = Join-Path $source 'propuesta_final/costanera.rou.xml'
$paradas = Join-Path $source 'propuesta_final/paradas.add.xml'
$detector = '<additional><edgeData id="tramos" begin="900" end="4500" period="3600" file="tramos.xml" edges="semaforo_caminoreal_FA semaforo_caminoreal_elejercito semaforo_caminoreal_costanera semaforocaminorea_haciaperrokero FA_3_antes puente_hacia_sur" excludeEmpty="true"/></additional>'
$results = foreach($seed in $Seeds) {
    $random = [Random]::new($seed)
    $assignment = [Random]::new(20000+$seed)
    $cars = foreach($flow in $demand.SelectNodes('/routes/flow')) {
        $from = [double]$flow.begin; $end = [double]$flow.end
        $rate = [double]($flow.period -replace '^exp\(([^)]+)\)$','$1')
        $edges = $routes[$flow.route]
        $eligible = $flow.type -like 'liviano*' -and $edges -match ' semaforocaminorea_haciaperrokero .* fuerzas_armadas_entrada$'
        $i=0
        for($time=$from; $time -lt $end;) {
            $time += -[Math]::Log(1-$random.NextDouble())/$rate
            if($time -lt $end){
                [pscustomobject]@{Id="$($flow.id).$i";Time=$time;Type=$flow.type;Lane=$flow.departLane;Speed=$flow.departSpeed;Edges=$edges;Eligible=$eligible;Divert=$false}
                $i++
            }
        }
    }
    $eligibleCars=@($cars | Where-Object Eligible)
    $chosen=@($eligibleCars | Sort-Object { $assignment.NextDouble() } | Select-Object -First ([int][Math]::Round(.30*$eligibleCars.Count)))
    foreach($car in $chosen){$car.Divert=$true}
    $sorted=@($cars | Sort-Object Time,Id)
    $rows = foreach($case in 'sin_avenida','con_avenida'){
        $run="$case/semilla_$seed"
        New-Item -ItemType Directory -Force $run | Out-Null
        $(if($case -eq 'con_avenida'){$detector.Replace('puente_hacia_sur"','puente_hacia_sur av_proyeccion_entrada"')}else{$detector}) | Set-Content "$run/medicion.add.xml" -Encoding utf8
        if (-not ($ReusarControl -and $case -eq 'sin_avenida' -and (Test-Path "$run/grupo_30.csv"))) {
        $writer=[IO.StreamWriter]::new((Join-Path $PWD "$run/demanda.rou.xml"))
        try {
            $writer.WriteLine('<routes>')
            foreach($car in $sorted){
                $edges=$car.Edges
                if($car.Eligible){
                    if($case -eq 'con_avenida' -and $car.Divert){
                        $edges=($edges -split ' semaforocaminorea_haciaperrokero ')[0] + ' av_proyeccion_entrada colinas_proyectada'
                    }else{$edges+=' colinas_actual'}
                }
                $departure=$car.Time.ToString('F2',[Globalization.CultureInfo]::InvariantCulture)
                $writer.WriteLine("<vehicle id='$($car.Id)' type='$($car.Type)' depart='$departure' departLane='$($car.Lane)' departSpeed='$($car.Speed)'><route edges='$edges'/></vehicle>")
            }
            $writer.WriteLine('</routes>')
        } finally {$writer.Dispose()}
        & sumo -n "$case/red.net.xml" -r "$transport,$run/demanda.rou.xml" -a "$paradas,$run/medicion.add.xml" --end 5400 --seed $seed --time-to-teleport -1 --tripinfo-output "$run/viajes.xml" --tripinfo-output.write-unfinished true --statistic-output "$run/estadisticas.xml" --no-step-log true --log "$run/sumo.log" 2> "$run/avisos.log"
        if($LASTEXITCODE){throw (Get-Content -Raw "$run/avisos.log")}
        }
        [xml]$stats=Get-Content -Raw "$run/estadisticas.xml"
        $finished = @{}
        $times = @{}
        [xml]$trips = Get-Content -Raw "$run/viajes.xml"
        foreach($trip in $trips.SelectNodes('/tripinfos/tripinfo')){
            if([double]$trip.arrival -ge 0){
                $finished[$trip.id]=$true
                $times[$trip.id]=[double]$trip.duration+[double]$trip.departDelay
            }
        }
        $arrivals=0
        foreach($car in $chosen){if($finished.ContainsKey($car.Id)){$arrivals++}}
        [xml]$edgeReport=Get-Content -Raw "$run/tramos.xml"
        $approaches=@('semaforo_caminoreal_FA','semaforo_caminoreal_elejercito','semaforo_caminoreal_costanera')
        $fa=$edgeReport.SelectSingleNode("//edge[@id='semaforocaminorea_haciaperrokero']")
        $approachStats=@($edgeReport.SelectNodes('//edge') | Where-Object { $_.id -in $approaches })
        $weight=0.; $loss=0.
        foreach($edge in $approachStats){$weight += [double]$edge.sampledSeconds; $loss += [double]$edge.timeLoss}
        [pscustomobject]@{semilla=$seed;escenario=$case;viajes_programados=$cars.Count;elegibles=$eligibleCars.Count;grupo_30=$chosen.Count;grupo_30_completados=$arrivals;demanda_grupo_30_hmd=@($chosen | Where-Object { $_.Time -ge 900 }).Count;viajes_completados=$finished.Count;en_red=$stats.statistics.vehicles.running;pendientes=$stats.statistics.vehicles.waiting;perdida_media_s=$stats.statistics.vehicleTripStatistics.timeLoss;colisiones=$stats.statistics.safety.collisions;teletransportes=$stats.statistics.teleports.total;hacia_perrokero_hmd=$fa.entered;avenida_hmd=$edgeReport.SelectSingleNode("//edge[@id='av_proyeccion_entrada']").entered;perdida_accesos_hmd_veh_s=[Math]::Round($loss,2);presencia_accesos_hmd_veh_s=[Math]::Round($weight,2)}
        $chosen | ForEach-Object { [pscustomobject]@{id=$_.Id;tiempo_s=$times[$_.Id]} } | Export-Csv "$run/grupo_30.csv" -NoTypeInformation
        Write-Host "Simulacion terminada: $case semilla $seed"
    }
    $rows | Export-Csv "comparacion_semilla_$seed.csv" -NoTypeInformation
    $rows
}
$results | Export-Csv ("comparacion_2041_" + ($Seeds -join "_") + ".csv") -NoTypeInformation









