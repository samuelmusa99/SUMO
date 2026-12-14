$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $precision = [cultureinfo]::InvariantCulture
    $metrics = foreach ($seed in 1..5) {
        $base = Import-Csv "../comparacion_semilla_$seed.csv" | Where-Object escenario -eq 'con_avenida'
        $base.escenario = 'verde_22'
        $cases = @($base) + @(foreach ($green in 26,28) { Import-Csv "verde_$green/semilla_$seed/indicadores.csv" })
        $track = foreach ($row in $cases) {
            if ($row.viajes_programados -ne $base.viajes_programados -or $row.grupo_30 -ne $base.grupo_30) {
                throw "Cambió la demanda de la semilla $seed."
            }
            $folder = if ($row.escenario -eq 'verde_22') { "../con_avenida/semilla_$seed" } else { "$($row.escenario)/semilla_$seed" }
            [xml]$tramos = Get-Content -Raw "$folder/tramos.xml"
            $edges=@{}
            foreach($edge in $tramos.SelectNodes('//edge')) { $edges[$edge.id]=$edge }
            $group = @{}
            foreach ($trip in (Import-Csv "$folder/grupo_30.csv")) {
                if ($trip.tiempo_s) { $group[$trip.id] = [double]::Parse($trip.tiempo_s.Replace(',','.'),$precision) }
            }
            [pscustomobject]@{row=$row; edges=$edges; group=$group}
        }
        $paired = @($track[0].group.Keys | Where-Object { $track[1].group.ContainsKey($_) -and $track[2].group.ContainsKey($_) })
        foreach ($case in $track) {
            $row = $case.row
            foreach ($entry in @{costanera='semaforo_caminoreal_costanera';ejercito='semaforo_caminoreal_elejercito';fuerzas_armadas='semaforo_caminoreal_FA'}.GetEnumerator() | Sort-Object Name) {
                $edge = $case.edges[$entry.Value]
                $row | Add-Member NoteProperty "tiempo_$($entry.Name)_s" ([double]$edge.traveltime)
                $row | Add-Member NoteProperty "ingresos_$($entry.Name)_veh_h" ([int]$edge.entered)
                $row | Add-Member NoteProperty "espera_$($entry.Name)_veh_s" ([double]$edge.waitingTime)
            }
            $row | Add-Member NoteProperty espera_antes_perrokero_veh_s ([double]$case.edges['FA_3_antes'].waitingTime)
            $row | Add-Member NoteProperty grupo_comun_n $paired.Count
            $row | Add-Member NoteProperty tiempo_grupo_comun_s ([Math]::Round(($paired | ForEach-Object {$case.group[$_]} | Measure-Object -Average).Average,2))
            $row
        }
    }
    $metrics | Export-Csv comparacion_2041.csv -UseCulture
    $summary = foreach ($name in $metrics[0].PSObject.Properties.Name | Where-Object { $_ -notin 'semilla','escenario' }) {
        $means = foreach ($case in 'verde_22','verde_26','verde_28') {
            ($metrics | Where-Object escenario -eq $case | ForEach-Object {
                [double]::Parse(([string]$_.$name).Replace(',','.'),$precision)
            } | Measure-Object -Average).Average
        }
        [pscustomobject]@{indicador=$name; verde_22=[Math]::Round($means[0],2); verde_26=[Math]::Round($means[1],2); verde_28=[Math]::Round($means[2],2)}
    }
    $summary | Export-Csv promedios_2041.csv -UseCulture
    $summary
}
finally { Pop-Location }
