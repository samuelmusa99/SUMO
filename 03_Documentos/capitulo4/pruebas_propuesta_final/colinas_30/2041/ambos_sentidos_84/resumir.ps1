param([int[]]$Seeds = @(1,2,3,4,5))
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $result = foreach ($seed in $Seeds) {
        $raw = @(Import-Csv "comparacion_semilla_$seed.csv")
        if ($raw.Count -ne 2 -or $raw[0].viajes_programados -ne $raw[1].viajes_programados) {
            throw "Los escenarios de la semilla $seed no tienen la misma demanda."
        }
        $cases = @{}
        foreach ($row in $raw) {
            $dir = "$($row.escenario)/semilla_$seed"
            [xml]$edgeReport = Get-Content -Raw "$dir/tramos.xml"
            $access = $edgeReport.SelectSingleNode("//edge[@id='semaforo_caminoreal_costanera']")
            $perrokero = $edgeReport.SelectSingleNode("//edge[@id='FA_3_antes']")
            $group = @{}
            foreach ($trip in (Import-Csv "$dir/grupo_30.csv")) {
                $group[$trip.id] = if ($trip.tiempo_s) { [double]::Parse($trip.tiempo_s.Replace(',','.'),[cultureinfo]::InvariantCulture) } else { $null }
            }
            $row | Add-Member NoteProperty tiempo_acceso_costanera_s ([double]$access.traveltime)
            $row | Add-Member NoteProperty espera_previa_perrokero_veh_s ([double]$perrokero.waitingTime)
            $cases[$row.escenario] = $group
        }
        $control = $cases['sin_avenida']
        $project = $cases['con_avenida']
        if (@(Compare-Object @($control.Keys) @($project.Keys)).Count) {
            throw "Los grupos seleccionados para la semilla $seed son diferentes."
        }
        $paired = @($control.Keys | Where-Object { $null -ne $control[$_] -and $null -ne $project[$_] })
        foreach ($row in $raw) {
            $group = $cases[$row.escenario]
            $average = ($paired | ForEach-Object { $group[$_] } | Measure-Object -Average).Average
            $row | Add-Member NoteProperty viajes_emparejados $paired.Count
            $row | Add-Member NoteProperty tiempo_grupo_emparejado_s ([Math]::Round($average,2))
            $row
        }
    }
    $result | Export-Csv comparacion_2041.csv -UseCulture
    $columns = @('elegibles_entrada','grupo_30_entrada','grupo_30_entrada_completados','avenida_entrada_hmd','viajes_programados','elegibles','grupo_30','grupo_30_completados','viajes_completados',
        'en_red','pendientes','perdida_media_s','colisiones','teletransportes','hacia_perrokero_hmd',
        'avenida_hmd','perdida_accesos_hmd_veh_s','tiempo_acceso_costanera_s','espera_previa_perrokero_veh_s',
        'viajes_emparejados','tiempo_grupo_emparejado_s')
    foreach ($column in $columns) {
        $means = foreach ($case in 'sin_avenida','con_avenida') {
            ($result | Where-Object escenario -eq $case | ForEach-Object {
                if ($_.($column)) { [double]::Parse(([string]$_.($column)).Replace(',','.'),[cultureinfo]::InvariantCulture) } else { 0 }
            } | Measure-Object -Average).Average
        }
        [pscustomobject]@{indicador=$column;sin_avenida=[Math]::Round($means[0],2);con_avenida=[Math]::Round($means[1],2)}
    }
}
finally { Pop-Location }




